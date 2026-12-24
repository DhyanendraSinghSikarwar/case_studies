# Review 2026: Book4_MLOps_Part03 (2026-12-24)

## Fixed
- Dated: HPA scale-to-zero beta in 1.37 (Q9, Q18, Q19, Q36); in-place resize, VPA Auto (Q2, Q18); Helm 4 flags, Helm 3 end (Q11, Q23); ingress-nginx retired (Q14); EndpointSlices (Q1, Q6, Q27); IPVS (Q26); image volumes (Q13, Q28); KServe mode names (Q29); Trainer v2, Kueue v1beta2, native gang scheduling (Q30, Q31); user namespaces (Q35); vendor renames (Q31, Q37); support window (Q40).
- Errors: Q5 reason counts can exceed node count; Q25 surge rollout deadlocks; Q19 wrong backlog figure; Q4 init-container limit; Q3 exit codes; Q39 GPU quota wording; Q21 MIG profile did not match the card; Q30 checkpoint volume needs shared access.
- Q7 MLflow alias (hashes rerun). Q31 leaked path. Q36, Q38, Q40 now include their data files (rerun from the text).

## Added
- Q41 LLM serving on Kubernetes (llm-d, KServe); Q42 ingress-nginx to Gateway API; Q43 DRA vs device plugin. Python executed; CRD YAML not validated.

## Stars
- Q38, Q39 to 2.

## Unresolved
- Feature stages and dates rest on search snippets; sources disagree on VPA InPlaceOrRecreate status.
- Validator schemas end at 1.37 (1.38 is current). LLMInferenceService sketch field names unverified.
- No cluster or helm: cluster behaviour not executed.
- checks.py: 23 of 43 python blocks fail by design (argument-driven or multi-file); "stars not sorted" expected.
