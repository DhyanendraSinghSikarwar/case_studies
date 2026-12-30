# Plan for the repeat

This is a plan. The test has not been run.

| Part | Decision |
|---|---|
| **Main metric** | Sessions with at least one click. Now 17.2% (group b, 1 to 7 March) |
| **Guardrails** | Searches with no result, page load time, sessions with a repeat search |
| **Rise worth finding** | 1 point (17.2% to 18.2%) |
| **Sessions per group** | 22,889, for a 5% false alarm rate and an 80% chance to notice a real rise |
| **Traffic** | About 4,800 sessions a day in each group |
| **Length** | 5 days would be enough by count. Run **14 days**, so that each weekday counts twice |
| **When to read** | Once, on day 15. A daily look is allowed only for the split and for harm |

## Checks before anyone looks at the result

1. **Split:** sessions per group match the plan (p-value of the split check above 0.001).
2. **Shape:** the share of sessions with one event is nearly the same in both groups. This one check would have saved the first test.
3. **Every day** of the test has data in both groups.
4. **No session** appears in both groups.
