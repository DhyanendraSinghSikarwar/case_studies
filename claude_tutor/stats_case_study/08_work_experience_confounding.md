# Why did work experience seem to stop mattering?
Source: stats_case_study/case_studies/08_work_experience_confounding/notebooks/01_analysis.ipynb, stats_case_study/case_studies/08_work_experience_confounding/README.md, data in stats_case_study/case_studies/08_work_experience_confounding/data/

## In 30 seconds
An income estimate model showed experience almost vanish when job grade was added. Experience still matters. It mostly raises pay by getting people promoted. Three other proposals to simplify the model were also wrong or needed care.

## The business problem
The team wanted to remove experience, add a metro city uplift, drop years at the current employer, and drop education. The model owner had to sign off the new version.

## The data
The data is simulated. It has 6,000 salaried customers with salary, age, education, experience, years with the current employer, employer type and city. Job grade is verified for about 60 percent.

## How we solved it
1. We added variables one group at a time and watched each effect move.
2. We split experience's effect into the part that runs through grade and the part that does not.
3. We compared metro and non metro within each employer type.
4. We tested years with employer while holding experience equal.
5. We compared postgraduates and graduates at the same experience.
6. We compared model versions on customers they had not seen.
7. We asked how strong a hidden factor would need to be to overturn each result.

## What we found
Without grade, each year of experience goes with about 4.3 percent more pay, other things equal. With grade it is about 0.5 percent. About 87 percent of the effect runs through promotion.
The metro premium of about 12 percent disappears once employer type is included.
Years with employer shows no link alone, but about minus 3.9 percent per year at the same experience.
Postgraduates look equal to graduates, but earn about 21 percent more at the same experience. They are much younger.

## What the business should do
Use the model with grade when grade is verified, and the model without grade otherwise. Keep experience, tenure and education. Reject the metro uplift.

## Limits
These are observational links. Personal ability is not measured. The education pattern is specific to this customer mix.

## Likely questions
Q: What is the difference between a confounder and a mediator?
A: A confounder comes before the factor and drives both. A mediator comes after it and carries its effect. Grade is a mediator because experience leads to promotion.

Q: Can the data alone tell them apart?
A: No. Both shrink the effect in the same way. You need to know the time order.

Q: So should we keep experience in the model with grade?
A: It adds almost nothing to accuracy there. It is essential for the 40 percent of customers without a verified grade, so keeping one form is simplest.

Q: Why keep a variable with zero correlation?
A: Tenure has two opposite effects that cancel when viewed alone. Holding experience equal reveals one of them. This is called suppression.

Q: Why is there no metro uplift?
A: High paying employers are mostly in metros. Adding a metro uplift would count the employer effect twice.

Q: Why not fit the model only on high salary customers?
A: Choosing people by the thing you are predicting flattens the effects. Experience fell from 4.3 to 1.3 percent that way.

Q: Why not judge missing grade data by p values?
A: With thousands of rows, tiny differences look significant. The size of the difference matters, and here it is negligible.

Q: How sure are you about the 0.5 percent direct effect?
A: Not very. A moderately strong hidden factor could explain it away. The total effect is much sturdier.

Q: Why leave out age?
A: Age and experience are almost the same number. Keeping both would make both estimates unstable.

## Words explained
Mediation: an effect that works through a middle step.
Confounding: a third factor creating or distorting a link.
Suppression: a variable that only shows its value alongside another.
Masking: a real effect hidden by the make up of the sample.
Robustness value: how strong a hidden factor would need to be to cancel a result.
