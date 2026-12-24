# Review 2026: Book4_MLOps_Part02 (2026-12-24)

## Fixed
- Dated: bookworm/trixie and Docker Hardened Images (Q4); CUDA 13 wheels and drivers (Q5, Q45); CDI (Q6); Docker 29 containerd image store (Q30, Q37); Kaniko archived (Q34); newer Docker GitHub actions (Q33); Trivy compromise (Q32); transformers v5 cache variable (Q10); image volumes (Q16).
- Q14: MLflow 3.5+ Host check breaks the compose stack (reproduced with MLflow 3.19.0); MinIO images discontinued; Postgres 18 data path.
- Errors: Q19/Q23 doubled braces; Q25 truncated output and leaked path; Q30/Q44 volume prune wording; Q40 sizes not matching output; Q38 cross-ref; Q45 matrix and base image (PEP 668), rerun.
- Secret mount env= (Q9), --start-interval (Q12), hadolint hook rev (Q24).

## Added
- No new questions: new topics fit existing ones.

## Stars
- Q13, Q17, Q43 to 2; Q18 to 3.

## Unresolved
- No Docker daemon: image build/run behaviour not executed.
- Example image tags (uv/torch in Q28, NVIDIA CUDA tags) not verified against registries.
- checks.py: 21 of 41 python blocks fail by design (argument-driven or multi-file, long-running, /ckpt path); "stars not sorted" expected.
