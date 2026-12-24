# Review 2026: Book4_MLOps_Part05
## Fixed
- Headings cut to plain questions; stars re-rated (10 / 17 / 14); stale "answers pending" status and authoring notes removed.
- Session-specific `/tmp/claude-0/b5p05...` paths and references to unpublished `code/qNN/run.sh` drivers removed.
- Broken code: Q8 classic DAG lacked the `datetime` import; Q7 deferrable file lacked imports; Q4 mixed a DB query into the DAG file; Q14 and Q21 referred to files not shown (added); Q1 check script was commented out.
- Airflow 3.4 changed internals: `xcom` table is now `xcom_v2` (Q4).
- Q6 output contradicted itself; Q9 said "by a margin" but compared with `>`; Q20 secret resolution order was reversed in a comment.
- Dated: Airflow 2 end of life, trigger timetable as the 3.x default (Q2), hybrid executors removed (Q16), task-group loops (Q1, Q18), Argo `schedules:` (Q28), SageMaker AI and Vertex naming, Prefect and Dagster Labs news.
- Labs re-run on Airflow 3.4.1, Prefect 3.9.9, kfp 2.18.3 (incl. Q35 with provider 12.1.0).
## Added
- Q41 RAG index refresh pipeline (run: demo and `dags test`).
## Checks
- "stars not sorted": intentional.
- --run failures: airflow, dagster, kfp.kubernetes are not in the checker's venv; multi-file labs; scripts that need arguments or files; Q40 exits 1 on purpose.
## Unresolved
- No scheduler, Celery, Kubernetes, Argo, Kubeflow or cloud run. Dagster (Q36) not re-run.
- Prefect/Dagster deal closing and cloud product names rest on search snippets. Company/posting claims in Q32 not re-checked.
- Q41 "Asked at" is editorial judgement.
