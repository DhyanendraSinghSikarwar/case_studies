# Book 1 Part 07 — 2026 review (2026-12-24)

## Fixed
- Header: stale "Phase 1 (questions only)" removed; counts and date updated.
- Q6/Q19: noted scikit-learn ndcg_score uses linear gain (differs from the formula and LightGBM); Q19 XGBoost qid added, odd "40 s" runtime claim removed.
- Q13: example omitted user 3's test pair. Q1: duplicated "mean-centring" mistake removed.
- Q38: semantic IDs no longer "research only"; production use now reported by some platforms (hedged, from search snippets).
- Q44: XGBoost has lambdarank_unbiased (docs snippet). Q20: DiskANN row. Q41: DSA non-profiling feed.
- Stars: Q20, Q26 to 3; Q37, Q38, Q39, Q43 to 2 (retrieval/LLM topics now common).
- All python blocks executed; outputs match the text (Q36 sparse-mask note re-checked).

## Added
- Q50 market basket analysis (support, confidence, lift); Q51 target attention (DIN) vs average pooling. Code executed. Neither existed in Book 1.

## Unresolved / not verified
- Company production claims in Q38 and vendor-style latency budgets (Q9, Q34) are illustrative or company-reported.
- Paper attributions (replicability study, DIN, Unbiased LambdaMART) not re-verified by search.
- checks.py "stars not sorted" expected until renumber.py runs.
