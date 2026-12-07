#include <cuda_runtime.h>
#include <cuda_fp16.h>
#include <cublas_v2.h>
#include <cstdio>
#include <cstdlib>
#include <vector>

#define CUDA_CHECK(call) do { \
    cudaError_t err = (call); \
    if (err != cudaSuccess) { \
        fprintf(stderr, "CUDA error %s:%d: %s\n", __FILE__, __LINE__, cudaGetErrorString(err)); \
        std::exit(1); \
    } \
} while (0)

#define CUBLAS_CHECK(call) do { \
    cublasStatus_t st = (call); \
    if (st != CUBLAS_STATUS_SUCCESS) { \
        fprintf(stderr, "cuBLAS error %s:%d: %d\n", __FILE__, __LINE__, (int)st); \
        std::exit(1); \
    } \
} while (0)

static double bench_sgemm(cublasHandle_t handle, cublasMath_t mode, int M, int N, int K,
                          const float* dA, const float* dB, float* dC, int iters,
                          cudaEvent_t ev_start, cudaEvent_t ev_stop) {
    float alpha = 1.0f, beta = 0.0f;
    CUBLAS_CHECK(cublasSetMathMode(handle, mode));
    for (int i = 0; i < 5; ++i) {
        CUBLAS_CHECK(cublasSgemm(handle, CUBLAS_OP_N, CUBLAS_OP_N, N, M, K, &alpha, dB, N, dA, K, &beta, dC, N));
    }
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < iters; ++i) {
        CUBLAS_CHECK(cublasSgemm(handle, CUBLAS_OP_N, CUBLAS_OP_N, N, M, K, &alpha, dB, N, dA, K, &beta, dC, N));
    }
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&ms, ev_start, ev_stop));
    double flops = 2.0 * (double)M * (double)N * (double)K;
    return flops / (((ms / (double)iters) / 1000.0) * 1e12);
}

int main() {
    const int M = 2048, N = 2048, K = 2048, ITERS = 50;
    size_t sz32 = (size_t)M * K * sizeof(float);
    size_t sz16 = (size_t)M * K * sizeof(__half);

    float *dA32 = nullptr, *dB32 = nullptr, *dC32 = nullptr;
    __half *dA16 = nullptr, *dB16 = nullptr, *dC16 = nullptr;
    CUDA_CHECK(cudaMalloc(&dA32, sz32));
    CUDA_CHECK(cudaMalloc(&dB32, sz32));
    CUDA_CHECK(cudaMalloc(&dC32, sz32));
    CUDA_CHECK(cudaMalloc(&dA16, sz16));
    CUDA_CHECK(cudaMalloc(&dB16, sz16));
    CUDA_CHECK(cudaMalloc(&dC16, sz16));
    std::vector<float> hA32(M * K), hB32(K * N);
    std::vector<__half> hA16(M * K), hB16(K * N);
    for (int i = 0; i < M * K; ++i) {
        float v = (float)((i % 19) - 9) * 0.03125f;
        hA32[i] = v;
        hA16[i] = __float2half(v);
    }
    for (int i = 0; i < K * N; ++i) {
        float v = (float)(((i * 5) % 17) - 8) * 0.03125f;
        hB32[i] = v;
        hB16[i] = __float2half(v);
    }
    CUDA_CHECK(cudaMemcpy(dA32, hA32.data(), sz32, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB32, hB32.data(), sz32, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dA16, hA16.data(), sz16, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(dB16, hB16.data(), sz16, cudaMemcpyHostToDevice));

    cublasHandle_t handle;
    CUBLAS_CHECK(cublasCreate(&handle));
    cudaEvent_t ev_start, ev_stop;
    CUDA_CHECK(cudaEventCreate(&ev_start));
    CUDA_CHECK(cudaEventCreate(&ev_stop));

    double fp32_pedantic_tflops = bench_sgemm(handle, CUBLAS_PEDANTIC_MATH, M, N, K, dA32, dB32, dC32, ITERS, ev_start, ev_stop);
    double fp32_tensor_op_tflops = bench_sgemm(handle, CUBLAS_TENSOR_OP_MATH, M, N, K, dA32, dB32, dC32, ITERS, ev_start, ev_stop);

    float alpha = 1.0f, beta = 0.0f;
    CUBLAS_CHECK(cublasSetMathMode(handle, CUBLAS_TENSOR_OP_MATH));
    for (int i = 0; i < 5; ++i) {
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, N, M, K,
                                  &alpha, dB16, CUDA_R_16F, N, dA16, CUDA_R_16F, K,
                                  &beta, dC16, CUDA_R_16F, N, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
    }
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaEventRecord(ev_start));
    for (int i = 0; i < ITERS; ++i) {
        CUBLAS_CHECK(cublasGemmEx(handle, CUBLAS_OP_N, CUBLAS_OP_N, N, M, K,
                                  &alpha, dB16, CUDA_R_16F, N, dA16, CUDA_R_16F, K,
                                  &beta, dC16, CUDA_R_16F, N, CUBLAS_COMPUTE_32F, CUBLAS_GEMM_DEFAULT_TENSOR_OP));
    }
    CUDA_CHECK(cudaEventRecord(ev_stop));
    CUDA_CHECK(cudaEventSynchronize(ev_stop));
    float ms16 = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&ms16, ev_start, ev_stop));
    double fp16_tensor_op_tflops = (2.0 * (double)M * (double)N * (double)K) / (((ms16 / (double)ITERS) / 1000.0) * 1e12);

    printf("{\n");
    printf("  \"fp32_pedantic_simt_tflops\": %.4f,\n", fp32_pedantic_tflops);
    printf("  \"fp32_cublas_tensor_op_math_mode_tflops\": %.4f,\n", fp32_tensor_op_tflops);
    printf("  \"fp16_tensor_core_tflops\": %.4f\n", fp16_tensor_op_tflops);
    printf("}\n");

    CUDA_CHECK(cudaEventDestroy(ev_start));
    CUDA_CHECK(cudaEventDestroy(ev_stop));
    CUBLAS_CHECK(cublasDestroy(handle));
    CUDA_CHECK(cudaFree(dA32));
    CUDA_CHECK(cudaFree(dB32));
    CUDA_CHECK(cudaFree(dC32));
    CUDA_CHECK(cudaFree(dA16));
    CUDA_CHECK(cudaFree(dB16));
    CUDA_CHECK(cudaFree(dC16));
    return 0;
}
