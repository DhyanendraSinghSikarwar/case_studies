# Book 2 Part 10: 2026 review (2026-12-24)

## Fixed
- Title and header: TGI down-ranked (now "vLLM, SGLang"); date, status and counts updated.
- Q12: TGI marked legacy; repository archive (March 2026) labelled as a third-party claim, not confirmed.
- Q9: added that the AutoAWQ library is deprecated in favour of llm-compressor (AWQ the method is still current).
- Q21 and Q46: replaced "no preemption counter seen" with `vllm:num_preemptions_total` and `vllm:kv_cache_usage_perc`.
- Header note: Llama-2/3 shapes are older models used only as arithmetic.
- Cross-references rewritten to `Part N Qm` form (body lists and header scope note); all targets exist.

## Added
- Q50 (3 stars): serving reasoning models: thinking tokens, KV memory, latency SLOs, cost, controls; code run.

## Checks
- checks.py --run: 50 Python blocks, 0 failed (Q22 runs now that torch is in the scratch venv).
- "stars not sorted" is expected: Q50 is appended at the end for the reorder script.
- Output comparison: 48 of 50 identical. Q33 and Q43 differ only in timings (machine dependent).

## Unresolved
- Q33: the prose ratios ("about 14x more results for about 4.5x the time") come from the original timed run; a rerun on a loaded machine gave different ratios. Already labelled noisy.
- TGI, AutoAWQ and vLLM metric facts come from search snippets only.
- vLLM defaults and flags dated 2026-10-24 (V1 chunked prefill, preemption mode, LoRA flags, guided_* removal) were not re-verified.
