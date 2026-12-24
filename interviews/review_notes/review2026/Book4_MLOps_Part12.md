# Review 2026: Book4_MLOps_Part12
## Fixed
- Text versus output: Q41 claimed managed wins for small teams with few models (the table says build at team 4); Q5 summed two p99 values past its own budget (now simulates p99 total, 55.3 ms of 60); Q1/Q5 clashed on peak TPS; Q8's two recall figures explained.
- Evaluator: Q12 and Q44 pointed to a scratch file; now use `iam_eval_sketch.py` from Part 10 Q7.
- Session temp paths removed (Q11, Q19); Q19 re-run on torch 2.16.0 and output replaced.
- Dated (search snippets): RBI model risk guidance of 3 Dec 2026 (Q3, Q7, Q21, Q30, Q37), DPDP Rules dates (Q30), `torch.load` default (Q29).
- Q29: said plainly that the toy scanner can be bypassed through pickle memo reads.
- Cross-references put in `Part N Qn` form; "Set F Q2" style rewritten as "Set F question 2" so the renumber script does not remap set positions.
- Stars re-rated (13 / 18 / 14); header and status updated.
## Added
- No new questions (gateway, LLM cost and agent boundary are already covered).
## Checks
- "stars not sorted": intentional (renumber script).
- --run: 7 blocks fail in isolation by design: Q12, Q44 (evaluator file), Q16 (path argument), Q30, Q32, Q33 (YAML files), Q19 (slower than the time limit). All seven were run with those inputs and pass.
## Unresolved
- Regulatory points rest on search snippets; no primary RBI or DPDP text was read.
- Timing figures in Q19 are sandbox CPU only and vary between runs.
- Headings are long task-style prompts; not shortened.
