# Review 2026: Book4_MLOps_Part06
## Fixed
- All headings cut to plain questions; stars re-rated; header and authoring notes cleaned; missing `---` separators added.
- Q42: `torch.jit.trace/script/load/save` no longer exist in torch 2.16, so the script failed; rewritten with the legacy exporter and `torch.export`, re-run. Q9/Q10 say so.
- Q3: `--preload` does not share a model loaded in lifespan (checked with gunicorn); deprecated worker class; 3 GB example arithmetic was wrong (1 copy, not 2).
- Q30: idempotency check-then-insert race and a crash on retry after expiry fixed; concurrency test added. Q31: timeout ordering was backwards.
- Q12: wrong-weekday past Sunset date and old-draft Deprecation value fixed (RFC 9745 form). Q37: lifespan instead of on_event. Q29: makes its output dir.
- Q1 and Q20: scripts and configs that were only referenced are now shown. Session paths removed. Q14, Q45 bash now matches output.
- Dated: TorchServe archived, Seldon BSL, KServe CNCF and mode limits, Dynamo-Triton, BentoML/Modular, Vertex and SageMaker AI names, ModelMesh hedge.
## Added
- Q46 migrating off TorchServe, with a parity harness (run).
## Checks
- "stars not sorted": intentional.
- --run failures are multi-file labs (`# ===== file =====` blocks that import each other), argv or env-driven scripts, servers not running, or bentoml/tritonclient/Triton not installed. Changed labs were run from the book text: Q1, Q4, Q8, Q9, Q10, Q12, Q29, Q30, Q36, Q37, Q45.
## Unresolved
- Triton, KServe, Seldon, TorchServe, containers and GPUs not executed. Status claims rest on search snippets.
- Most outputs keep their original library versions.
