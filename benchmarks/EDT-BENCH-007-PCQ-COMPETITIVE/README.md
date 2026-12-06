# EDT-BENCH-007-PCQ-COMPETITIVE & PCQ INDUSTRY Option 2

- **Zenodo Archive (DOI):** [10.5281/zenodo.24901528](https://doi.org/10.5281/zenodo.24901528)
- **Manuscript:** [COMPETITIVE_PUBLIC_MANUSCRIPT.pdf](../../publications/GEN1-COMPETITIVE-2026/COMPETITIVE_PUBLIC_MANUSCRIPT.pdf)
- **Hugging Face Dataset:** https://huggingface.co/datasets/exergynet/ExergyNet-EDT-BENCH-007-PCQ-COMPETITIVE
- **Web Page:** https://exergynet.org/research-edt-bench-007-competitive.html

## Summary & Attribution
- **PCQ Competitive (2,400 rows, 10 runs):** GEN1 `100.0%` (`240/240`, `40/40` `F4_DEP_MUTATION`, `20/20` `UNVERIFIED_INFERENCE_OUTPUT`) vs EDT Ref. Exec. Skill Comp (`93.33%`, `25/40` dep mut.), vLLM Prefix (`92.50%`, `3.619x` warm speedup), Procedural Skill (`90.42%`), Neural SemCache (`27.50%` at `tau*=0.6575`; `29.17%` at `tau=0.92`).
- **PCQ Industry (4,160 rows):** Commercial-cleared `ORIG 270` GEN0/GEN1 parity `23.70%`; labeled `PCQ-ADAPT 150` `90.67%` GEN1 vs `82.00%` GEN0. `SkillCraft` excluded (unlicensed); `LoCoMo CC BY-NC 4.0` segregated.
