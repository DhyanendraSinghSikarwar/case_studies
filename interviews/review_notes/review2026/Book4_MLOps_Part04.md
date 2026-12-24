# Review 2026: Book4_MLOps_Part04
## Fixed
- All 40 headings cut to plain interview questions; stars re-rated; header and authoring notes cleaned.
- Q10: artifact proxying was wrong (`--default-artifact-root` is direct access; `--artifacts-destination` proxies). Re-run on MLflow 3.19.0 with both server modes; output replaced.
- Q8/Q10/Q32: "registry needs a database / file store has no registry" corrected; SQLite default and file-store deprecation stated.
- Q34: `-A` means all commits, not all branches and tags (`-a` branches, `-T` tags); policy text fixed.
- Q17: `-S` edits the workspace params.yaml; `git gc` claim removed. Q11: nested-run mistake wording.
- Q3, Q37, Q38, Q39: scripts that were only named are now shown. Session paths removed; Q24 re-run (3.19.0).
- Dated: DVC now with lakeFS, W&B with CoreWeave, Neptune shut down, SageMaker AI and Vertex renames, DPDP Rules, sklearn 1.10 `C` deprecation.
## Added
- Q41 MLflow 3 changes and 2.x upgrade (code run).
## Checks
- "stars not sorted": intentional (renumber script).
- --run failures are blocks that need files or CLI args from their lab (Q3, Q14, Q17, Q26, Q39: params/sweep YAML; Q10, Q15, Q34, Q36, Q38: argv).
## Unresolved
- MLflow removals list in Q41 rests on a search snippet. `mlflow db upgrade`, cloud stores, hosted W&B not executed.
- DVC and most other labs not re-run on newer versions than stated in each output.
