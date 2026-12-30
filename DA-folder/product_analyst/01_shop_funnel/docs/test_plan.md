# Test plan: help expensive carts to the finish

This is a plan. The test has not been run.

| Part | Decision |
|---|---|
| **Idea** | People leave carts because delivery cost and pay-in-parts options show up only at the last step. |
| **Hypothesis** | If the cart page shows both from the start, more carts will be bought. |
| **Who** | Every visitor who adds a product to the cart. |
| **Split** | 50/50, by person and not by visit, so nobody sees both versions. |
| **Main metric** | Share of cart visits that end in a purchase. Now 48.6%. |
| **Guardrails** | Money per buying visit, cancelled orders, page load time. |
| **Rise worth finding** | 3 points. Smaller gains take too long here (see below). |
| **Length** | 4 full weeks. Fixed before the start. |
| **Decision** | Launch if the main metric is clearly up and no guardrail is clearly worse. Stop early only for harm. |

## Why 3 points and not 1

From `outputs/q08b_test_length.csv`, with 2,158 cart visits a week:

| Rise worth finding | Cart visits per group | Weeks |
|---|---|---|
| 1 point | 39,229 | 36.4 |
| 2 points | 9,807 | 9.1 |
| **3 points** | **4,357** | **4.0** |
| 5 points | 1,566 | 1.5 |

One caution: the split is by person, but these numbers count visits. People with several cart visits make the real test need a little more. I would add 10% and check again with real data.
