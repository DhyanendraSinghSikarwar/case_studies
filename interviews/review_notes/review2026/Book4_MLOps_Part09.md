# Book 4 Part 9: 2026 review (2026-12-24). Dated facts checked with search snippets or local runs.

## Fixed
- Feast behaviour changed: 0.69.0 returns null (not a dropped row) for a value older than TTL. Q6, Q9, Q30 text and outputs re-run; 0.67.0 behaviour kept as history.
- Q15 was irreproducible (copied unseen files from a sandbox path): now self-contained, re-run on Feast 0.69.0.
- Hard-coded sandbox and repo paths removed (Q13, Q14, Q21-Q24, Q27-Q31). Q27 re-run, numbers updated.
- Q4/Q10: KRaft-only Kafka 4, KIP-848. Q16: idempotence default since 3.0.
- Q28: Spark Real-Time Mode (4.1 to 4.3). Q30: Tecton/Databricks, Vertex rename. Q23: liquid clustering.

## Added
- Q36 (2 stars): Kafka 4.x and share groups, pure-Python emulation (run).
- Q6: Spark 4.3 `ASOF JOIN` example, run on 4.3.0 (needs `spark.sql.join.asofJoin.enabled=true`).
- Stars: Q29, Q34 1->2.

## Unresolved / not verified
- No Kafka broker or client, Flink, Kafka Streams or cloud feature store was run.
- Share group lock default and the KIP details come from search snippets; dead-letter support hedged.
- Older outputs stay labelled with the versions that produced them (Feast 0.67.0, Spark 4.2.0).
- checks.py: "stars not sorted" expected; all RUN failures are multi-file or argv blocks, or the main venv has no Feast/PySpark. Q13, Q14, Q21-Q24, Q28 were run from the file on Spark 4.3.0; Q1, Q2, Q6, Q8, Q9, Q15, Q27, Q30 on Feast 0.69.0.
- Q29, Q31, Q33-Q35 code unchanged and not re-run.
