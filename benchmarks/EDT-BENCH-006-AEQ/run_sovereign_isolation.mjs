import assert from 'node:assert';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

function canonicalJson(obj) {
  if (Array.isArray(obj)) return '[' + obj.map(canonicalJson).join(',') + ']';
  if (obj && typeof obj === 'object') {
    const keys = Object.keys(obj).sort();
    return '{' + keys.map(k => JSON.stringify(k) + ':' + canonicalJson(obj[k])).join(',') + '}';
  }
  return JSON.stringify(obj);
}

(async () => {
  fs.mkdirSync('/tmp/vmn_home', { recursive: true });

  // 1. OS-level network isolation verification
  const ifaces = Object.keys(os.networkInterfaces());
  assert.deepStrictEqual(ifaces, ['lo'], 'Unexpected network interface: ' + ifaces);

  const attemptedConnections = [];
  for (const target of ['https://portal.exergynet.org/api/health', 'https://huggingface.co/', 'https://1.1.1.1/']) {
    try {
      await fetch(target);
      attemptedConnections.push({ target, blocked: false });
    } catch (err) {
      attemptedConnections.push({ target, blocked: true, error: err.cause ? (err.cause.code || err.cause.message) : err.message });
    }
  }
  assert(attemptedConnections.every(x => x.blocked), 'Outbound network must be blocked under --network=none');

  // 2. Local model weight inspection
  const snapDir = fs.readdirSync('/hf_bge/snapshots')[0];
  const stPath = path.join('/hf_bge/snapshots', snapDir, 'model.safetensors');
  const stBuf = fs.readFileSync(stPath);
  const stSha256 = crypto.createHash('sha256').update(stBuf).digest('hex');

  // 3. Offline local VMN ingest, BM25 index & recall
  const core = await import('/vmn/dist/core.js');
  const { syncToVault, readVaultObject } = await import('/vmn/dist/vault_bridge.js');
  const vmnIng = core.ingest_text(
    'Sovereign isolated persistence test: SHA-256 content-addressed memory operates offline.',
    { title: 'Sovereign Test', namespace: 'sovereign_isolated' }
  );
  const vmnRoot = typeof vmnIng === 'string' ? vmnIng : (vmnIng.root_hash || vmnIng.hash || vmnIng.xlmp_root);
  const recalled = await core.retrieve_evidence(vmnRoot, 'isolated persistence');
  assert(JSON.stringify(recalled).includes('Sovereign isolated persistence test'), 'Offline VMN recall failed');

  // Attempt remote sync inside isolated container -> must fail closed and preserve local shard
  const remoteAttempt = await syncToVault('Sovereign isolated persistence test', 'isolated-check');
  assert.strictEqual(remoteAttempt.verified, false);
  assert(readVaultObject(vmnRoot) !== null, 'Local VMN shard was not preserved on failed remote sync');

  // 4. Verify EDT-BENCH-006-AEQ SHA-256 hash chain + Ed25519 signatures offline inside --network=none
  const bundle = JSON.parse(fs.readFileSync('/aeq_bundle.json', 'utf-8'));
  const pubRaw = Buffer.from(bundle.authority_public_key_hex, 'hex');
  const spki = Buffer.concat([Buffer.from('302a300506032b6570032100', 'hex'), pubRaw]);
  const pubKeyObj = crypto.createPublicKey({ key: spki, format: 'der', type: 'spki' });

  let prev = '0'.repeat(64);
  let verifiedRecords = 0;
  let sigsVerified = 0;
  for (const rec of bundle.evidence_chain) {
    assert.strictEqual(rec.prev_chain_hash, prev);
    const body = {};
    for (const k of Object.keys(rec)) {
      if (k !== 'chain_hash') body[k] = rec[k];
    }
    const calc = crypto.createHash('sha256').update(canonicalJson(body), 'utf-8').digest('hex');
    assert.strictEqual(calc, rec.chain_hash);
    if (rec.authority_envelope) {
      const env = rec.authority_envelope;
      const unsigned = {};
      for (const k of Object.keys(env)) {
        if (k !== 'signature' && k !== 'signature_algorithm') unsigned[k] = env[k];
      }
      const sigOk = crypto.verify(null, Buffer.from(canonicalJson(unsigned), 'utf-8'), pubKeyObj, Buffer.from(env.signature, 'hex'));
      assert(sigOk, 'Ed25519 signature check failed offline');
      sigsVerified++;
    }
    prev = rec.chain_hash;
    verifiedRecords++;
  }
  assert.strictEqual(prev, bundle.final_chain_root);

  console.log(JSON.stringify({
    campaign_id: 'EDT-DEMAND-002-SOVEREIGN-ISOLATION',
    disposition: 'EXERGYNET_ISOLATED_EXECUTION_QUALIFIED',
    executed_at_utc: new Date().toISOString(),
    os_isolation_boundary: 'docker run --network=none (interfaces=[' + ifaces.join(',') + '])',
    attempted_external_connections: attemptedConnections,
    remote_sync_attempt_under_isolation: {
      attempted_url: remoteAttempt.url || 'https://portal.exergynet.org/api/xlmp/ingest',
      verified: remoteAttempt.verified,
      message: remoteAttempt.message,
      local_vmn_shard_preserved: true
    },
    local_weights_audited: {
      embedding_model: 'BAAI/bge-small-en-v1.5',
      safetensors_bytes: stBuf.length,
      safetensors_sha256: stSha256,
      local_generative_llm_weights_present: false,
      note: 'Local embedding weights verified on disk; generative GGUF/Safetensors LLM weights were not pre-staged on host and require explicit offline model staging for disconnected generative inference.'
    },
    offline_checks: {
      local_vmn_ingest_and_recall: true,
      local_vmn_root: vmnRoot,
      aeq_bundle_records_verified: verifiedRecords,
      aeq_ed25519_signatures_verified: sigsVerified,
      aeq_final_chain_root: prev
    },
    accreditation_and_certification_claims: {
      fedramp_authorized: false,
      dod_il4_il5_il6_accredited: false,
      classified_environment_cleared: false,
      hipaa_certified: false
    }
  }, null, 2));
})();
