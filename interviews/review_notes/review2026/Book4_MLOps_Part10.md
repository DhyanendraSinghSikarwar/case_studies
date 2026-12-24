# Review 2026: Book4_MLOps_Part10
## Fixed
- Wrong: Q7/Q30 said a resource-policy grant to a role ARN escapes the permissions boundary. It does not (role session or IAM user ARN does). Evaluator fixed, cases 14-15 added.
- The evaluator was only in scratch files: now printed in Q7 (`iam_eval_sketch.py`) and Q47 (`iam_eval_ext.py`, same boundary fix).
- Session paths removed (Q1 script, Q18 output, Q31 temp dir); Q18 demo inputs shown; Q43/Q48/Q49 companion files named.
- Q10 re-run with SigV4 (old output showed a SigV2 URL). Q1 shell script re-run.
- Dated (search snippets): SageMaker AI rename, SDK v3, scale-to-zero with inference components, RCPs, full SCP language, S3 If-Match and RenameObject, Object Lock on existing buckets, SnapStart, Lambda scaling rate, launch configurations, HyperPod, key quarantine policy.
- Stars re-rated; header and status cleaned.
## Added
- Q51 Bedrock AgentCore versus self-hosting (code run offline; API names read from the SDK).
## Checks
- "stars not sorted": intentional (renumber script).
- --run: 12 blocks fail only because each runs alone without `iam_eval_*.py` or the YAML saved beside it. With those files written from the book, all blocks run; differences from the printed output are dates, random ids, and one extra "0 finding(s)" line in Q18.
## Unresolved
- No real AWS call; dated points rest on search snippets.
- Outputs keep the library versions of the original runs.
- Headings are long task-style prompts; not shortened.
