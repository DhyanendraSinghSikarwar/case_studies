# Choosing the right payment gateway for each payment

Source: case_studies/fintech/01_payment_routing_success_rate.ipynb, case_studies/fintech/indian_fintech_data_science_case_studies.md (Case Study 1, Juspay), case_studies/fintech/data/generate_case_1.py

## In 30 seconds
A merchant sends each online payment through one of four payment gateways. Fixed rules decide which one, and about 17 percent of payments fail. We show that a router that learns from results can raise the success rate from 82.7 percent to 83.7 percent. That is worth about 41 lakh rupees of extra order value a month. The data is simulated.

## The business problem
A payment gateway connects the merchant to the customer's bank or UPI app. Gateways are not equally good everywhere, and they have bad hours. Fixed rules cannot see this. Every failed payment can mean a lost sale. In this setup, one percentage point of success rate is about 80 lakh rupees of order value a month.

## The data
The data is simulated. It is tuned to figures that Juspay has published. It has about 4.2 lakh payments a month across four gateways, including a gateway outage of two and a half hours.

## How we solved it
1. We cleaned the data, so that duplicates and mistakes do not distort the success rates.
2. We compared the gateways with statistical tests, to check if differences are real or just luck.
3. We looked inside each payment method and bank, because an average can hide a local winner.
4. We replayed the same payments through a learning router called Thompson Sampling. It sends more traffic to gateways that are doing well, but keeps testing the others.
5. We built a simple alarm chart to spot outages quickly.
6. We studied what happens if someone peeks at a live test every day and stops early.

## What we found
There is no single best gateway. The top two are at 84.0 and 83.9 percent, which is a statistical tie. The winner depends on the customer's bank. One gateway is better for State Bank customers, and another for HDFC and ICICI customers.

One gateway is clearly worse on cards, by 6 to 7 percentage points. Almost all of that is customers failing the one time password step.

The learning router gained 0.91 percentage points, with a confidence range of 0.87 to 0.96. It won on all 30 days. During the outage it kept success at 75 percent, against 67 percent for the rules.

That means about 3,800 extra successful payments a month, worth about 41 lakh rupees after allowing for customers who would have retried. The range is 16 to 60 lakh.

The alarm chart catches an outage in 15 minutes. The router alone takes about 30 minutes to react.

If you check a test every day and stop when it looks good, the chance of a false win rises from 5 percent to 27 percent.

## What the business should do
First, apply four segment rules that are already proven in this data. Second, switch on the outage alarm. Third, run a live test for 14 days, half on the rules and half on the router, with about 89,000 payments on each side. Read the result once, at the end. Then roll out slowly, and keep a small group on the old rules to keep measuring.

## Limits
The sizes of the gaps were chosen by us, so the rupee figure is a planning estimate, not a forecast. Real payments are often retried by the same person, and real gateways drift over time. The router also looks only at success rate, not at what each gateway costs.

## Likely questions
Q: Why not just send everything to the best gateway?
A: There is no clear best one, and the winner changes by bank. Also, if you stop sending traffic to a gateway, you never learn when it improves.

Q: Why Thompson Sampling and not a normal A and B test?
A: An A and B test splits traffic evenly and waits for the end. Thompson Sampling shifts traffic towards better gateways while it is still learning. We still use an A and B test to prove the router beats the rules.

Q: What is a replay?
A: We take the same payments and ask what would have happened with a different choice. It is possible here because our simulation knows the true chance of success for each gateway. Real systems do not know that.

Q: Why is peeking a problem?
A: Every extra look gives luck another chance to look like a win. Decide the sample size first and read it once.

Q: How do you know the gap is real?
A: The same payments are compared under both methods, using a paired test. The whole confidence range is above zero.

Q: What happens during an outage?
A: The alarm chart watches success rate and fires when it drops below normal limits. It should also tell the router to move traffic away.

Q: Why is one gateway weak on cards?
A: Customers fail its one time password step much more often, about 22 percent against about 12 percent. So the fix is with that step.

Q: Is 1 percentage point worth the effort?
A: Yes at this scale, because it is about 80 lakh rupees of order value a month. At portfolio scale it is about 9.8 crore rupees a month for every crore payments.

## Words explained
Success rate: the share of payments that go through.
Gateway: the company that carries a payment to the bank.
Thompson Sampling: a method that tries options and favours the ones that are winning.
Confidence range: the range where the true value probably lies.
Control chart: a graph with normal limits, used to raise an alarm.
Peeking: checking test results early and stopping when they look good.
