# Experiment readout: search results, group a against group b

| | |
|---|---|
| **Decision** | **No decision. The test is not valid.** |
| **Period** | 1 to 8 March 2016 |
| **Sessions** | 29,420 in a, 38,531 in b |
| **Main metric** | Sessions with at least one click on a result |
| **Result as measured** | a 66.96%, b 17.37%. Difference -49.6 points (range -50.3 to -48.9) |

## Why I do not trust it

1. **Sessions are missing.** Not one of the 29,420 sessions in a has a single event. In b it is 71.6%. People who search once and leave exist in every group. In a, they were not recorded.
2. **The groups are not the same size.** 43.3% against 56.7%. If 50/50 was planned, this cannot be chance. The source does not state the plan.
3. **Behaviour differs before any click.** Among longer sessions, a has 3.1 searches per session and b has 1.5.
4. **The engine looks the same.** Searches with no result: 18.4% in a, 18.6% in b. A real 50 point jump in clicks would normally come with some change here too.

## Next steps

| What | Who |
|---|---|
| Find out why a drops sessions with one event | Developers who own the logging |
| Run a test with no difference (A/A) for two days and check the split | Analyst |
| Repeat the test for two full weeks | Product manager and analyst |

## What we can still learn from the data

- 67% of first clicks go to the first result, and 80% to the first two. Ranking matters more than the number of results.
- About 18% of searches find nothing. That is a product problem in both groups and needs no test to start working on.
