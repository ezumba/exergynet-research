#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <mma.h>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>

#ifdef USE_CUBLAS
#include <cublas_v2.h>
#endif

using namespace nvcuda;

#define CUDA_CHECK(call) do { \
    cudaError_t err = (call); \
    if (err != cudaSuccess) { \
        fprintf(stderr, "CUDA error at %s:%d: %s\n", __FILE__, __LINE__, cudaGetErrorString(err)); \
        exit(1); \
    } \
} while (0)

#ifdef USE_CUBLAS
#define CUBLAS_CHECK(call) do { \
    cublasStatus_t st = (call); \
    if (st != CUBLAS_STATUS_SUCCESS) { \
        fprintf(stderr, "cuBLAS error at %s:%d: status=%d\n", __FILE__, __LINE__, (int)st); \
        exit(1); \
    } \
} while (0)
#endif

// Deterministic CPU-verified FP32 GEMM kernel (256x256, dyadic values => exact match)
__global__ void det_gemm_f32_kernel(const float* __restrict__ A,
                                    const float* __restrict__ B,
                                    float* __restrict__ C,
                                    int N) {
    int row = blockIdx.y * blockDim.y + threadIdx.y;
    int col = blockIdx.x * blockDim.x + threadIdx.x;
    if (row < N && col < N) {
        float acc = 0.0f;
        for (int k = 0; k < N; ++k) {
            acc += A[row * N + k] * B[k * N + col];
        }
        C[row * N + col] = acc;
    }
}

// Pure CUDA tiled FP32 GEMM (32x32 tile)
template <int TILE>
__global__ void tiled_sgemm_kernel(const float* __restrict__ A,
                                   const float* __restrict__ B,
                                   float* __restrict__ C,
                                   int M, int N, int K) {
    __shared__ float As[TILE][TILE];
    __shared__ float Bs[TILE][TILE];
    int row = blockIdx.y * TILE + threadIdx.y;
    int col = blockIdx.x * TILE + threadIdx.x;
    float acc = 0.0f;
    for (int t = 0; t < (K + TILE - 1) / TILE; ++t) {
        int ak = t * TILE + threadIdx.x;
        int bk = t * TILE + threadIdx.y;
        As[threadIdx.y][threadIdx.x] = (row < M && ak < K) ? A[row * K + ak] : 0.0f;
        Bs[threadIdx.y][threadIdx.x] = (bk < K && col < N) ? B[bk * N + col] : 0.0f;
        __syncthreads();
        #pragma unroll
        for (int k = 0; k < TILE; ++k) {
            acc += As[threadIdx.y][k] * Bs[k][threadIdx.x];
        }
        __syncthreads();
    }
    if (row < M && col < N) {
        C[row * N + col] = acc;
    }
}

// Pure CUDA WMMA Tensor Core FP16 GEMM (16x16x16 per warp, 4 warps/block => 32x32 output tile)
__global__ void wmma_hgemm_kernel(const half* __restrict__ A,
                                  const half* __restrict__ B,
                                  half* __restrict__ C,
                                  int M, int N, int K) {
    // 1 warp per 16x16 output tile
    int warpM = (blockIdx.y * blockDim.y + threadIdx.y);
    int warpN = (blockIdx.x * blockDim.x + threadIdx.x) / 32;
    int aRow = warpM * 16;
    int bCol = warpN * 16;
    if (aRow >= M || bCol >= N) return;

    wmma::fragment<wmma::matrix_a, 16, 16, 16, half, wmma::row_major> a_frag;
    wmma::fragment<wmma::matrix_b, 16, 16, 16, half, wmma::row_major> b_frag;
    wmma::fragment<wmma::accumulator, 16, 16, 16, float> acc_frag;
    wmma::fill_fragment(acc_frag, 0.0f);

    for (int k = 0; k < K; k += 16) {
        wmma::load_matrix_sync(a_frag, A + aRow * K + k, K);
        wmma::load_matrix_sync(b_frag, B + k * N + bCol, N);
        wmma::mma_sync(acc_frag, a_frag, b_frag, acc_frag);
    }

    wmma::fragment<wmma::accumulator, 16, 16, 16, half> c_frag;
    for (int i = 0; i < c_frag.num_elements; ++i) {
        c_frag.x[i] = __float2half(acc_frag.x[i]);
    }
    wmma::store_matrix_sync(C + aRow * N + bCol, c_frag, N, wmma::mem_row_major);
}

// ReLU + Bias kernel for FP16 FFN layers
__global__ void add_bias_relu_f16(half* __restrict__ X,
                                  const half* __restrict__ bias,
                                  int rows, int cols, bool apply_relu) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int total = rows * cols;
    if (idx < total) {
        int c = idx % cols;
        float v = __half2float(X[idx]) + __half2float(bias[c]);
        if (apply_relu && v < 0.0f) v = 0.0f;
        X[idx] = __float2half(v);
    }
}

static void write_bin(const char* path, const void* data, size_t bytes) {
    FILE* f = fopen(path, "wb");
    if (!f) { fprintf(stderr, "Failed to open %s\n", path); exit(1); }
    fwrite(data, 1, bytes, f);
    fclose(f);
}

int main(int argc, char** argv) {
    bool sustained_load = false;
    double load_seconds = 3.5;
    for (int i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--sustained-load") == 0) {
            sustained_load = true;
            if (i + 1 < argc) load_seconds = atof(argv[++i]);
        }
    }

    int dev = 0;
    CUDA_CHECK(cudaSetDevice(dev));

    int driver_ver = 0, runtime_ver = 0;
    CUDA_CHECK(cudaDriverGetVersion(&driver_ver));
    CUDA_CHECK(cudaRuntimeGetVersion(&runtime_ver));

    cudaDeviceProp prop;
    CUDA_CHECK(cudaGetDeviceProperties(&prop, dev));

    if (sustained_load) {
        const int M = 2048, N = 2048, K = 2048;
        half *dA, *dB, *dC;
        CUDA_CHECK(cudaMalloc(&dA, (size_t)M * K * sizeof(half)));
        CUDA_CHECK(cudaMalloc(&dB, (size_t)K * N * sizeof(half)));
        CUDA_CHECK(cudaMalloc(&dC, (size_t)M * N * sizeof(half)));
        CUDA_CHECK(cudaMemset(dA, 0x3c, (size_t)M * K * sizeof(half)));
        CUDA_CHECK(cudaMemset(dB, 0x3c, (size_t)K * N * sizeof(half)));

        dim3 block(64, 2); // 4 warps total: 2 in x, 2 in y
        dim3 grid((N + 31) / 32, (M + 31) / 32);

        cudaEvent_t t0, t1;
        CUDA_CHECK(cudaEventCreate(&t0));
        CUDA_CHECK(cudaEventCreate(&t1));
        CUDA_CHECK(cudaEventRecord(t0));
        while (true) {
            for (int r = 0; r < 10; ++r) {
                wmma_hgemm_kernel<<<grid, block>>>(dA, dB, dC, M, N, K);
            }
            CUDA_CHECK(cudaEventRecord(t1));
            CUDA_CHECK(cudaEventSynchronize(t1));
            float ms = 0.0f;
            CUDA_CHECK(cudaEventElapsedTime(&ms, t0, t1));
            if (ms >= (float)(load_seconds * 1000.0)) break;
        }
        CUDA_CHECK(cudaFree(dA));
        CUDA_CHECK(cudaFree(dB));
        CUDA_CHECK(cudaFree(dC));
        return 0;
    }

    // 1. Deterministic CUDA Correctness (256x256 exact dyadic FP32 GEMM)
    const int DN = 256;
    std::vector<float> hA_det(DN * DN), hB_det(DN * DN), hC_det(DN * DN), hC_ref(DN * DN);
    for (int i = 0; i < DN * DN; ++i) {
        hA_det[i] = (float)((i % 17) - 8) * 0.125f;
        hB_det[i] = (float)(((i * 7) % 13) - 6) * 0.125f;
    }
    for (int r = 0; r < DN; ++r) {
        for (int c = 0; c < DN; ++c) {
            double acc = 0.0;
            for (int k = 0; k < DN; ++k) {
                acc += (double)hA_det[r * DN + k] * (double)hB_det[k * DN + c];
            }
            hC_ref[r * DN + c] = (float)acc;
        }
    }
    float *dA_det, *dB_det, *dC_det;
    CUDA_CHECK(cudaMalloc(&dA_det, DN * DN * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&dB_det, DN * DN * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&dC_det, DN * DN * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(dA_det, hA_det.data(), DN * DN * sizeof(float), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB_det, hB_det.data(), DN * DN * sizeof(float), cudaMemcpyHostToDevice));
    {
        dim3 blk(16, 16);
        dim3 grd((DN + 15) / 16, (DN + 15) / 16);
        det_gemm_f32_kernel<<<grd, blk>>>(dA_det, dB_det, dC_det, DN);
        CUDA_CHECK(cudaGetLastError());
        CUDA_CHECK(cudaDeviceSynchronize());
    }
    CUDA_CHECK(cudaMemcpy(hC_det.data(), dC_det, DN * DN * sizeof(float), cudaMemcpyDeviceToHost));
    double max_abs_err = 0.0;
    for (int i = 0; i < DN * DN; ++i) {
        double diff = fabs((double)hC_det[i] - (double)hC_ref[i]);
        if (diff > max_abs_err) max_abs_err = diff;
    }
    write_bin("./correctness_out.bin", hC_det.data(), DN * DN * sizeof(float));
    CUDA_CHECK(cudaFree(dA_det));
    CUDA_CHECK(cudaFree(dB_det));
    CUDA_CHECK(cudaFree(dC_det));

    // 2. Memory Transfer Bandwidth (64 MiB pinned H2D, D2H, D2D)
    const size_t XFER_BYTES = 64ULL * 1024ULL * 1024ULL;
    void *h_pinned = nullptr, *d_buf1 = nullptr, *d_buf2 = nullptr;
    CUDA_CHECK(cudaMallocHost(&h_pinned, XFER_BYTES));
    memset(h_pinned, 0x5A, XFER_BYTES);
    CUDA_CHECK(cudaMalloc(&d_buf1, XFER_BYTES));
    CUDA_CHECK(cudaMalloc(&d_buf2, XFER_BYTES));

    cudaEvent_t ev_start, ev_stop;
    CUDA_CHECK(cudaEventCreate(&ev_start));
    CUDA_CHECK(cudaEventCreate(&ev_stop));

    const int XFER_WARMUP = 3;
    const int XFER_ITERS = 20;

    for (int i = 0; i < XFER_WARMUP; ++i) CUDA_CHECK(cudaMemcpy(d_buf1, h_pinned, XFER_BYTES, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < XFER_ITERS; ++i) CUDA_CHECK(cudaMemcpy(d_buf1, h_pinned, XFER_BYTES, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float h2d_ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&h2d_ms, ev_start, ev_stop));
    double h2d_gbps = ((double)XFER_BYTES * XFER_ITERS) / ((h2d_ms / 1000.0) * 1e9);

    for (int i = 0; i < XFER_WARMUP; ++i) CUDA_CHECK(cudaMemcpy(h_pinned, d_buf1, XFER_BYTES, cudaMemcpyDeviceToHost));
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < XFER_ITERS; ++i) CUDA_CHECK(cudaMemcpy(h_pinned, d_buf1, XFER_BYTES, cudaMemcpyDeviceToHost));
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float d2h_ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&d2h_ms, ev_start, ev_stop));
    double d2h_gbps = ((double)XFER_BYTES * XFER_ITERS) / ((d2h_ms / 1000.0) * 1e9);

    for (int i = 0; i < XFER_WARMUP; ++i) CUDA_CHECK(cudaMemcpy(d_buf2, d_buf1, XFER_BYTES, cudaMemcpyDeviceToDevice));
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < XFER_ITERS; ++i) CUDA_CHECK(cudaMemcpy(d_buf2, d_buf1, XFER_BYTES, cudaMemcpyDeviceToDevice));
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float d2d_ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&d2d_ms, ev_start, ev_stop));
    double d2d_gbps = ((double)XFER_BYTES * XFER_ITERS) / ((d2d_ms / 1000.0) * 1e9);

    CUDA_CHECK(cudaFreeHost(h_pinned));
    CUDA_CHECK(cudaFree(d_buf1));
    CUDA_CHECK(cudaFree(d_buf2));

    // 3. FP32 and FP16 2048x2048 GEMM
    const int GM = 2048, GN = 2048, GK = 2048;
    const double gemm_flops = 2.0 * (double)GM * (double)GN * (double)GK;
    const int GEMM_WARMUP = 5;
    const int GEMM_ITERS = 20;

    std::vector<float> hA32(GM * GK), hB32(GK * GN);
    std::vector<half> hA16(GM * GK), hB16(GK * GN);
    for (int i = 0; i < GM * GK; ++i) {
        float v = (float)((i % 19) - 9) * 0.03125f;
        hA32[i] = v;
        hA16[i] = __float2half(v);
    }
    for (int i = 0; i < GK * GN; ++i) {
        float v = (float)(((i * 5) % 17) - 8) * 0.03125f;
        hB32[i] = v;
        hB16[i] = __float2half(v);
    }

    float *dA32, *dB32, *dC32;
    CUDA_CHECK(cudaMalloc(&dA32, (size_t)GM * GK * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&dB32, (size_t)GK * GN * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&dC32, (size_t)GM * GN * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(dA32, hA32.data(), (size_t)GM * GK * sizeof(float), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB32, hB32.data(), (size_t)GK * GN * sizeof(float), cudaMemcpyHostToDevice));

    half *dA16, *dB16, *dC16;
    CUDA_CHECK(cudaMalloc(&dA16, (size_t)GM * GK * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&dB16, (size_t)GK * GN * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&dC16, (size_t)GM * GN * sizeof(half)));
    CUDA_CHECK(cudaMemcpy(dA16, hA16.data(), (size_t)GM * GK * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB16, hB16.data(), (size_t)GK * GN * sizeof(half), cudaMemcpyHostToDevice));

    const char* gemm_backend = "pure_cuda_tiled_and_wmma";
    float fp32_total_ms = 0.0f, fp16_total_ms = 0.0f;

#ifdef USE_CUBLAS
    gemm_backend = "cublas";
    cublasHandle_t handle;
    CUBLAS_CHECK(cublasCreate(&handle));
    CUBLAS_CHECK(cublasSetMathMode(handle, CUBLAS_TENSOR_OP_MATH));
    float alpha32 = 1.0f, beta32 = 0.0f;

    for (int i = 0; i < GEMM_WARMUP; ++i) {
        CUBLAS_CHECK(cublasSgemm(handle, CUBLAS_OP_N, CUBLAS_OP_N, GN, GM, GK, &alpha32, dB32, GN, dA32, GK, &beta32, dC32, GN));
    }
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < GEMM_ITERS; ++i) {
        CUBLAS_CHECK(cublasSgemm(handle, CUBLAS_OP_N, CUBLAS_OP_N, GN, GM, GK, &alpha32, dB32, GN, dA32, GK, &beta32, dC32, GN));
    }
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    CUDA_CHECK(cudaEventElapsedTime(&fp32_total_ms, ev_start, ev_stop));

    for (int i = 0; i < GEMM_WARMUP; ++i) {
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, GN, GM, GK,
                                  &alpha32, dB16, CUDA_R_16F, GN, dA16, CUDA_R_16F, GK,
                                  &beta32, dC16, CUDA_R_16F, GN, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
    }
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < GEMM_ITERS; ++i) {
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, GN, GM, GK,
                                  &alpha32, dB16, CUDA_R_16F, GN, dA16, CUDA_R_16F, GK,
                                  &beta32, dC16, CUDA_R_16F, GN, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
    }
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    CUDA_CHECK(cudaEventElapsedTime(&fp16_total_ms, ev_start, ev_stop));
#else
    {
        dim3 blk32(32, 32);
        dim3 grd32((GN + 31) / 32, (GM + 31) / 32);
        for (int i = 0; i < GEMM_WARMUP; ++i) {
            tiled_sgemm_kernel<32><<<grd32, blk32>>>(dA32, dB32, dC32, GM, GN, GK);
        }
        CUDA_CHECK(cudaDeviceSynchronize());
        CUDA_CHECK(cudaEventRecord(ev_start));
        for (int i = 0; i < GEMM_ITERS; ++i) {
            tiled_sgemm_kernel<32><<<grd32, blk32>>>(dA32, dB32, dC32, GM, GN, GK);
        }
        CUDA_CHECK(cudaEventRecord(ev_stop));
        CUDA_CHECK(cudaEventSynchronize(ev_stop));
        CUDA_CHECK(cudaEventElapsedTime(&fp32_total_ms, ev_start, ev_stop));
    }
    {
        dim3 blk16(64, 2); // 4 warps/block -> 32x32 output tile
        dim3 grd16((GN + 31) / 32, (GM + 31) / 32);
        for (int i = 0; i < GEMM_WARMUP; ++i) {
            wmma_hgemm_kernel<<<grd16, blk16>>>(dA16, dB16, dC16, GM, GN, GK);
        }
        CUDA_CHECK(cudaDeviceSynchronize());
        CUDA_CHECK(cudaEventRecord(ev_start));
        for (int i = 0; i < GEMM_ITERS; ++i) {
            wmma_hgemm_kernel<<<grd16, blk16>>>(dA16, dB16, dC16, GM, GN, GK);
        }
        CUDA_CHECK(cudaEventRecord(ev_stop));
        CUDA_CHECK(cudaEventSynchronize(ev_stop));
        CUDA_CHECK(cudaEventElapsedTime(&fp16_total_ms, ev_start, ev_stop));
    }
#endif

    double fp32_ms_per_iter = (double)fp32_total_ms / GEMM_ITERS;
    double fp32_tflops = gemm_flops / ((fp32_ms_per_iter / 1000.0) * 1e12);
    double fp16_ms_per_iter = (double)fp16_total_ms / GEMM_ITERS;
    double fp16_tflops = gemm_flops / ((fp16_ms_per_iter / 1000.0) * 1e12);

    CUDA_CHECK(cudaFree(dA32));
    CUDA_CHECK(cudaFree(dB32));
    CUDA_CHECK(cudaFree(dC32));
    CUDA_CHECK(cudaFree(dA16));
    CUDA_CHECK(cudaFree(dB16));
    CUDA_CHECK(cudaFree(dC16));

    // 4. Bounded Native Inference: 3-layer FP16 MLP/FFN (batch=32, d=1024)
    const int BATCH = 32;
    const int D = 1024;
    const int FFN_WARMUP = 10;
    const int FFN_ITERS = 100;

    std::vector<half> h_x0(BATCH * D), h_w1(D * D), h_w2(D * D), h_w3(D * D);
    std::vector<half> h_b1(D), h_b2(D), h_b3(D), h_out(BATCH * D);
    for (int i = 0; i < BATCH * D; ++i) h_x0[i] = __float2half(((i % 13) - 6) * 0.0625f);
    for (int i = 0; i < D * D; ++i) {
        h_w1[i] = __float2half((((i * 3) % 11) - 5) * 0.0078125f);
        h_w2[i] = __float2half((((i * 7) % 13) - 6) * 0.0078125f);
        h_w3[i] = __float2half((((i * 11) % 17) - 8) * 0.0078125f);
    }
    for (int i = 0; i < D; ++i) {
        h_b1[i] = __float2half(((i % 7) - 3) * 0.03125f);
        h_b2[i] = __float2half(((i % 5) - 2) * 0.03125f);
        h_b3[i] = __float2half(((i % 9) - 4) * 0.03125f);
    }

    half *d_x0, *d_x1, *d_x2, *d_x3, *d_w1, *d_w2, *d_w3, *d_b1, *d_b2, *d_b3;
    CUDA_CHECK(cudaMalloc(&d_x0, BATCH * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_x1, BATCH * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_x2, BATCH * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_x3, BATCH * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_w1, D * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_w2, D * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_w3, D * D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_b1, D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_b2, D * sizeof(half)));
    CUDA_CHECK(cudaMalloc(&d_b3, D * sizeof(half)));

    CUDA_CHECK(cudaMemcpy(d_x0, h_x0.data(), BATCH * D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_w1, h_w1.data(), D * D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_w2, h_w2.data(), D * D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_w3, h_w3.data(), D * D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b1, h_b1.data(), D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b2, h_b2.data(), D * sizeof(half), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b3, h_b3.data(), D * sizeof(half), cudaMemcpyHostToDevice));

    auto run_ffn_once = [&]() {
        int threads = 256;
        int blocks = (BATCH * D + threads - 1) / threads;
#ifdef USE_CUBLAS
        float a = 1.0f, b = 0.0f;
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, D, BATCH, D, &a, d_w1, CUDA_R_16F, D, d_x0, CUDA_R_16F, D, &b, d_x1, CUDA_R_16F, D, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
        add_bias_relu_f16<<<blocks, threads>>>(d_x1, d_b1, BATCH, D, true);
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, D, BATCH, D, &a, d_w2, CUDA_R_16F, D, d_x1, CUDA_R_16F, D, &b, d_x2, CUDA_R_16F, D, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
        add_bias_relu_f16<<<blocks, threads>>>(d_x2, d_b2, BATCH, D, true);
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, D, BATCH, D, &a, d_w3, CUDA_R_16F, D, d_x2, CUDA_R_16F, D, &b, d_x3, CUDA_R_16F, D, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
        add_bias_relu_f16<<<blocks, threads>>>(d_x3, d_b3, BATCH, D, false);
#else
        dim3 blk(64, 2);
        dim3 grd((D + 31) / 32, (BATCH + 31) / 32);
        wmma_hgemm_kernel<<<grd, blk>>>(d_x0, d_w1, d_x1, BATCH, D, D);
        add_bias_relu_f16<<<blocks, threads>>>(d_x1, d_b1, BATCH, D, true);
        wmma_hgemm_kernel<<<grd, blk>>>(d_x1, d_w2, d_x2, BATCH, D, D);
        add_bias_relu_f16<<<blocks, threads>>>(d_x2, d_b2, BATCH, D, true);
        wmma_hgemm_kernel<<<grd, blk>>>(d_x2, d_w3, d_x3, BATCH, D, D);
        add_bias_relu_f16<<<blocks, threads>>>(d_x3, d_b3, BATCH, D, false);
#endif
    };

    for (int i = 0; i < FFN_WARMUP; ++i) run_ffn_once();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < FFN_ITERS; ++i) run_ffn_once();
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float ffn_total_ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&ffn_total_ms, ev_start, ev_stop));
    double ffn_ms_per_iter = (double)ffn_total_ms / FFN_ITERS;

    CUDA_CHECK(cudaMemcpy(h_out.data(), d_x3, BATCH * D * sizeof(half), cudaMemcpyDeviceToHost));
    write_bin("./ffn_out.bin", h_out.data(), BATCH * D * sizeof(half));

#ifdef USE_CUBLAS
    CUBLAS_CHECK(cublasDestroy(handle));
#endif
    CUDA_CHECK(cudaFree(d_x0)); CUDA_CHECK(cudaFree(d_x1)); CUDA_CHECK(cudaFree(d_x2)); CUDA_CHECK(cudaFree(d_x3));
    CUDA_CHECK(cudaFree(d_w1)); CUDA_CHECK(cudaFree(d_w2)); CUDA_CHECK(cudaFree(d_w3));
    CUDA_CHECK(cudaFree(d_b1)); CUDA_CHECK(cudaFree(d_b2)); CUDA_CHECK(cudaFree(d_b3));
    CUDA_CHECK(cudaEventDestroy(ev_start));
    CUDA_CHECK(cudaEventDestroy(ev_stop));

    printf("{\n");
    printf("  \"cuda_driver_version\": %d,\n", driver_ver);
    printf("  \"cuda_runtime_version\": %d,\n", runtime_ver);
    printf("  \"gpu_enumeration\": {\n");
    printf("    \"name\": \"%s\",\n", prop.name);
    printf("    \"sm_count\": %d,\n", prop.multiProcessorCount);
    printf("    \"total_global_mem_bytes\": %llu,\n", (unsigned long long)prop.totalGlobalMem);
    printf("    \"total_global_mem_mib\": %.2f,\n", (double)prop.totalGlobalMem / (1024.0 * 1024.0));
    printf("    \"compute_capability\": \"%d.%d\",\n", prop.major, prop.minor);
    printf("    \"l2_cache_bytes\": %d,\n", prop.l2CacheSize);
    printf("    \"ecc_enabled\": %s,\n", prop.ECCEnabled ? "true" : "false");
    printf("    \"pci_bus_id\": %d,\n", prop.pciBusID);
    printf("    \"pci_device_id\": %d,\n", prop.pciDeviceID);
    printf("    \"pci_domain_id\": %d\n", prop.pciDomainID);
    printf("  },\n");
    printf("  \"deterministic_cuda_correctness\": {\n");
    printf("    \"kernel\": \"det_gemm_f32_256x256\",\n");
    printf("    \"max_abs_err\": %.12g,\n", max_abs_err);
    printf("    \"passed\": %s\n", (max_abs_err < 1e-5) ? "true" : "false");
    printf("  },\n");
    printf("  \"memory_transfer_gbps\": {\n");
    printf("    \"buffer_bytes\": %zu,\n", XFER_BYTES);
    printf("    \"iterations\": %d,\n", XFER_ITERS);
    printf("    \"h2d_gbps\": %.4f,\n", h2d_gbps);
    printf("    \"h2d_avg_ms\": %.4f,\n", (double)h2d_ms / XFER_ITERS);
    printf("    \"d2h_gbps\": %.4f,\n", d2h_gbps);
    printf("    \"d2h_avg_ms\": %.4f,\n", (double)d2h_ms / XFER_ITERS);
    printf("    \"d2d_gbps\": %.4f,\n", d2d_gbps);
    printf("    \"d2d_avg_ms\": %.4f\n", (double)d2d_ms / XFER_ITERS);
    printf("  },\n");
    printf("  \"fp16_and_fp32_compute\": {\n");
    printf("    \"backend\": \"%s\",\n", gemm_backend);
    printf("    \"m\": %d, \"n\": %d, \"k\": %d, \"iterations\": %d,\n", GM, GN, GK, GEMM_ITERS);
    printf("    \"fp32_ms\": %.4f,\n", fp32_ms_per_iter);
    printf("    \"fp32_tflops\": %.4f,\n", fp32_tflops);
    printf("    \"fp16_ms\": %.4f,\n", fp16_ms_per_iter);
    printf("    \"fp16_tflops\": %.4f\n", fp16_tflops);
    printf("  },\n");
    printf("  \"bounded_native_inference\": {\n");
    printf("    \"model\": \"3_layer_fp16_mlp_ffn\",\n");
    printf("    \"batch\": %d,\n", BATCH);
    printf("    \"d_model\": %d,\n", D);
    printf("    \"iterations\": %d,\n", FFN_ITERS);
    printf("    \"latency_ms_per_iter\": %.4f\n", ffn_ms_per_iter);
    printf("  }\n");
    printf("}\n");
    return 0;
}
