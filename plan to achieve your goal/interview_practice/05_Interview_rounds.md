# How the interview rounds work

Written on 26 December 2026 for data scientist jobs in India, at every level.

**In short:** the first rounds check that you can code. The middle rounds check that you understand machine learning and can use it on a business problem. The last rounds check how you work with people.

- [What each round is for](#what-each-round-is-for)
- [How it changes by type of company](#how-it-changes-by-type-of-company)
- [What candidates reported, company by company](#what-candidates-reported-company-by-company)
- [How to work through a coding question](#how-to-work-through-a-coding-question)
- [What they expect in each subject](#what-they-expect-in-each-subject)
- [Using AI tools](#using-ai-tools)
- [What I could not check](#what-i-could-not-check)

## What each round is for

This is the common order in the reports below. No company follows it exactly, and most use four to six of these steps. Ask the recruiter for the exact list.

| Step | Usual length | What it is for | How they ask | What gets you through |
| --- | --- | --- | --- | --- |
| Recruiter call | 15 to 30 min | Does your background fit the job? | Your current work, notice period, level | A two-minute story of your work, with one result in numbers |
| Online test (some companies) | 60 to 90 min | Cut a long list of applicants | SQL, one or two Python problems, multiple choice. Analytics firms add aptitude | Speed on easy questions. Finish the ones you know first |
| **Round 1: coding** | 45 to 60 min | Can you write working code while someone watches? | One or two SQL questions, a pandas task or an easy to medium DSA problem, in a shared editor | Asking questions first, talking while you type, testing your own code |
| **Round 2: machine learning depth** | 45 to 60 min | Do you know why things work? | Deep questions on a project from your CV, then statistics. Often one model to code from scratch | Reasons for each choice, and what you would do differently |
| **Round 3: case or ML design** | 45 to 60 min | Can you turn a business problem into a solution? | An open question, such as "design delivery time prediction" or "orders fell 10%, find out why" | Goal, metric, data, simple first model, how to test it, what can go wrong |
| **Round 4: hiring manager** | 45 to 60 min | Do they want to work with you? | Conflicts, failures, ownership, why this company | Six to eight true stories, each with your own part and the result |
| Bar raiser or senior panel (some big companies) | 45 to 60 min | A second opinion on level | Mix of behaviour and depth | The same calm answers as before |
| HR | 15 to 30 min | Offer, joining date | Practical questions | Know your notice period and your questions for them |

## How it changes by type of company

| Type | What is different | Practise first in this set |
| --- | --- | --- |
| Service and analytics firms (Tiger Analytics, Fractal, Deloitte and similar) | Online test with aptitude, SQL in almost every report, then a client or business case. DSA is light | SQL up to window functions, pandas groupby and merge, DSA arrays |
| Global capability centres and banks (Optum, Wells Fargo, Visa and similar) | SQL joins and ranking come up most. Often a take-home or a small live model | SQL must-do list, pandas reported questions, the end-to-end ML exercises |
| Indian product companies (Swiggy, Meesho, Flipkart, Zepto and similar) | Coding comes first and can end the process. SQL can be hard. ML design matters | DSA must-do list, all SQL including hard, logistic regression, k-means |
| Big product companies (Google, Amazon, Microsoft, Uber, Meta) | Four or five interviews close together. More statistics, experiments and behaviour | DSA medium, SQL hard, sampling in code, ML from scratch |

**The level changes the questions, not the basics.** In the reports I read, senior candidates still got SQL and coding, with more weight on ML design, experiments and leading others.

## What candidates reported, company by company

Each row is one person's account or one site's summary. Use it to know what to expect, not as a promise.

| Company and role | Rounds as reported | Source |
| --- | --- | --- |
| Swiggy, data scientist 1 (2025, got an offer) | Four one-hour rounds, each one can end the process: coding (Python, pandas groupby, SQL subqueries, a stock-price DSA problem), ML depth with statistics, ML design with a director, hiring manager | [Candidate post](https://leetcode.com/discuss/post/6740564/swiggy-data-scientist-1-interview-by-kus-uba1/) |
| Meesho, data scientist 1, Bengaluru (April 2025) | Statistics and ML with two coding problems, then two panels on ML depth, then a project and a visual search case, then an overall round | [Candidate post](https://leetcode.com/discuss/interview-experience/6746173/) |
| Flipkart, data scientist 2 (posted May 2025, got an offer) | 30-minute screen, maths modelling, ML depth and design, a 2-hour hands-on fraud detection task, two hiring managers | [Candidate post](https://leetcode.com/discuss/post/6740402/flipkart-data-scientist-2-interview-by-a-is2i/) |
| Zepto, data scientist 2, Bengaluru (posted January 2025) | Online test with 6 multiple choice, 1 SQL and 1 Python question, then coding, SQL and ML in 45 minutes, then CV, then hiring manager | [Candidate post](https://medium.com/@sajit9285/my-data-scientist-2-interview-experience-at-zepto-efe79364b732) |
| Uber India, senior data scientist | Recruiter, then one hour: experiment design, pandas top 3 drivers per city and month, sample size. Python only | [Candidate post](https://www.aced.io/experiences/uber-senior-data-scientist-interview-a7f982) |
| Uber, senior data scientist (October to December 2026) | Two phone screens (coding with a case, then a case), then two cases, a behaviour round with a bar raiser, and the hiring manager | [Candidate post](https://www.1point3acres.com/interview/thread/1199878) |
| Visa, senior data scientist, Bengaluru (posted July 2025) | A coding round with SQL and Python: actors by favourite genre, and splitting CamelCase names | [Candidate post](https://leetcode.com/discuss/post/6937441/visa-coding-round-bengaluru-senior-data-t3zk2/) |
| Microsoft, senior applied scientist (posted April 2026, got an offer) | 60-minute phone screen (Min Stack), then four: ML basics with k-means, ML problem solving with coding, data analysis with self-attention, merge intervals with ML | [Candidate post](https://leetcode.com/discuss/post/7791470/microsoft-senior-applied-scientist-l63-i-jvy4/) |
| Amazon, applied scientist | One or two 60-minute phone screens, then four 55-minute interviews. Each has two or three behaviour questions on the Leadership Principles. Result within five business days. No brain teasers | [Amazon's own page](https://atoz.amazon/en-us/jobs/hiring-process/interview-prep/applied-scientist) |
| Google, data scientist | Recruiter 30 minutes, technical 45 to 60 minutes with statistics and live coding, then up to five interviews of about 45 minutes | [IGotAnOffer guide](https://igotanoffer.com/blogs/tech/google-data-science-interview) |
| Meta, data scientist | 45-minute screen with one SQL and one product problem, then four parts: SQL, analytical execution, analytical reasoning, behaviour | [PracHub guide](https://prachub.com/interview-guide/meta-data-scientist-interview-guide) |
| Tiger Analytics | Recruiter, online test or take-home, live SQL and Python, ML and projects, business case, HR | [Greenroom guide](https://usegreenroom.app/blog/tiger-analytics-interview-questions) |
| Fractal | Online test (aptitude, SQL, Python, statistics), live Python and SQL, ML and projects, business case, HR | [Greenroom guide](https://usegreenroom.app/blog/fractal-analytics-interview-questions) |
| Optum | HR, live coding (clean data and build a first model), deep dive, manager round. Three to five weeks | [Dataford guide](https://dataford.io/interview-guides/optum/data-scientist) |
| Wells Fargo | Recruiter, technical with the manager, take-home or live coding, onsite, behaviour or case. Four to six weeks | [Dataford guide](https://dataford.io/interview-guides/wells-fargo/data-scientist) |

For more companies, read Book 7: [big tech](../../interviews/Book7_Companies/Book7_Companies_Part01.md), [Indian product companies](../../interviews/Book7_Companies/Book7_Companies_Part02.md), [global companies in India](../../interviews/Book7_Companies/Book7_Companies_Part03.md) and [Europe and global](../../interviews/Book7_Companies/Book7_Companies_Part04.md).

## How to work through a coding question

This fits a 30-minute question. Practise it with every question in this folder.

1. **Minutes 0 to 4, ask.** Repeat the task in your own words. Ask about empty input, duplicates, missing values, ties and size.
2. **Minutes 4 to 8, plan.** Work one small example by hand. Say a simple solution first, then a better one. Say how fast each is.
3. **Minutes 8 to 22, write.** Talk while you type. Use clear names. If you get stuck, say what you are stuck on, because interviewers often help.
4. **Minutes 22 to 27, test.** Walk your small example through the code line by line. Then try one odd case.
5. **Minutes 27 to 30, close.** Say how long it takes to run, how much memory it uses and what you would improve.

The minutes are my suggestion. A working simple answer with clear thinking beats a clever one that isn't finished.

## What they expect in each subject

| Subject | How it is usually asked | What they look for |
| --- | --- | --- |
| DSA | One easy or medium problem, sometimes told as a story ("can one car serve all these riders?") | You spot the pattern, handle odd cases and know the speed |
| SQL | Two or three tables on a screen. It starts simple, then "now show it per month", then "now only the top 3" | You say what one row means, choose the right join and handle NULL, ties and duplicates |
| Pandas | A small table or file: clean it, join it, group it | You check row counts after a merge, avoid loops and notice wrong data types |
| ML from scratch | "Write k-means with only NumPy", often followed by "now remove the loop" | Correct shapes, no loops, a stopping rule, and you can explain each line |
| End-to-end task | A file and one to two hours, documentation allowed | Clean split with no leakage, a simple first model, the right metric, tidy code |
| Statistics in code | "Simulate it": coin tosses, confidence intervals, sampling | A fixed seed, enough repeats, and a plain-words reading of the result |

## Using AI tools

Rules differ, and some companies publish them. Visa's careers page bans AI during interviews. American Express allows it only if the interviewer says so. [Book 7, Part 3](../../interviews/Book7_Companies/Book7_Companies_Part03.md) has the notes and links. Ask the recruiter for each round, and practise without AI.

## What I could not check

- No company has confirmed these reports, apart from Amazon's own page. The posts are anonymous.
- Glassdoor and AmbitionBox pages could not be opened, and some posts show only part of their text without paying.
- Reports from Hyderabad offices are few. Most Indian ones here are from Bengaluru or don't name a city.
- Rounds change often and differ by team, so the recruiter's word wins.
