# Book 4 Part 8: 2026 review (2026-12-24). Dated facts checked with search snippets only.

## Fixed
- Q30: the `for: 2h` simulation fired one sample early (4 samples). It needs 5 at 30-minute spacing: fires at t=240. Code re-run; added the stale-sample warning.
- Q27: `catalogue_bad.yaml` was not shown (irreproducible output). Added; output re-run and matches.
- Q45: broken code fence and a sandbox path. Q43: f-string that needs Python 3.12. Q39: sandbox path, 0.237/0.079 vs output 0.236/0.078.
- Q15: WhyLabs hosted service discontinued, whylogs telemetry, GX Cloud withdrawn, SageMaker Model Monitor closed to new customers, Vertex AI rename; Evidently/pandas 3 failure rechecked.
- Q31: same managed-service changes; dead `code/q31` path. Q29: DPDP Rules 2025. Q41: RBI final model-risk guidance (3 Dec 2026).
- Q42: pointed at a "later LLMOps part" that does not exist; now Book 2, with judge sampling and traces.
- Wrong cross-reference in Q40; authoring notes in Q1/Q20; external "Q1, Q2..." numbers in 37 "Asked at" lines reworded so the renumber script cannot remap them.
- Q5 (SciPy returns JS distance), Q7 comment, repeated "Python (python3 -I ...)" boilerplate.

## Added
- No new questions: LLM/agent monitoring is already covered in Book 2 Parts 9 and 11.
- Stars: Q15 3->2; Q41, Q42 1->2.

## Unresolved / not verified
- RBI text not read (summaries only); effective dates differ between sources.
- Prometheus, Alertmanager, promtool and the cloud monitors not run.
- checks.py: "stars not sorted" expected; Q15, Q27, Q30 are multi-file blocks; Q22 needs great_expectations, not installed here and its code unchanged.
- ```py blocks (Q35-Q45) are not picked up by checks.py; only the changed Q43 was re-run.
