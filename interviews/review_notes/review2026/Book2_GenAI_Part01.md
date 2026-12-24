# Review 2026: Book2_GenAI_Part01 (2026-12-24)

## Fixed
- Q41: bug-evidence numbers re-run one bug at a time; several did not reproduce (row sums, causality change) and were replaced.
- Q44: code had no seed, so its numbers could not be reproduced; seeded and updated. Gemma 3 / Qwen3 QK-norm noted.
- Q46: pseudocode fenced as Python failed to run; now a text block. DiffusionGemma added.
- Q35 logit diff (build-dependent); Q25 code uses the meta device; Q26 share depends on GQA; Q47 24 GB claim corrected.
- Dated: Q27, Q29, Q39 (hybrid / local-global open models, Qwen3 bias), Q11/Q43 (FlashAttention-4), Q22 (diffusion transformers).
- Cross-refs (Q10, Q19), Llama-2 labelled older, Q34 wording, header.

## Added
- Q48: KV-cache arithmetic and reach with mixed global / sliding-window layers (code executed).

## Stars
- Q2 to 2; Q24, Q34 to 3.

## Unresolved
- Model-layout facts (Gemma 3, gpt-oss, Qwen3-Next, Kimi Linear, Nemotron 3, DiffusionGemma, FlashAttention-4) rest on search snippets or prior knowledge; no page opened.
- checks.py: "stars not sorted" is expected (reorder script).
