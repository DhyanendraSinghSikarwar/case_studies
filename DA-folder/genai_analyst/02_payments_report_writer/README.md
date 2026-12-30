# Can an AI write 36 state reports without one wrong number?

**Want every detail?** [FULL_PROJECT_EXPLAINED.md](FULL_PROJECT_EXPLAINED.md) explains the data, each step, each decision and each number.

A personal project on real payment data of India (PhonePe Pulse, up to July to September 2026). Tools: SQL (DuckDB), Python, prompts, a free local AI model, Excel.

**The idea:** SQL does the sums, the AI writes the words, and a program checks every number.

## What I found

| Test | Result |
|---|---|
| The AI does the sums from raw numbers | **92 of 180** right. In 11 states it said "down" and the truth was "up" |
| The AI writes sentences from ready numbers | **180 of 180** right at the first try, in 36 reports |
| The checker, with 814 mistakes put in on purpose | First version found 75%. After the repair it finds all |
| Questions in plain English | **32 of 32** right, 8 of these are questions that the data cannot answer |

- **The same model, two jobs.** It is bad at arithmetic and good at wording. So SQL gets the arithmetic.
- **A test that is always green has to be tested too.** The checker did not notice when two right numbers had changed places.
- **If the text always has the same shape, a template is enough.** The five sentences here could be written without AI. It earns its place with the free questions.

## One report

**Telangana, July to September 2026,** written by the AI:

> - Telangana made 404.9 crore payments in July to September 2026, up 4.4% from the quarter before and up 25.4% from a year ago.
> - The payments were worth ₹5.17 lakh crore, up 23.5% from a year ago.
> - The average payment fell from ₹1,297 a year ago to ₹1,277.
> - Shops received 66.2% of all payments, up from 64.4% a year ago.
> - Rangareddy had the most payments, with 22.4% of the total, and Medak grew fastest, up 33.8% in a year.

All 36 are in [outputs/reports/2026-Q3](outputs/reports/2026-Q3). GitHub shows web pages as code, so download the folder and open a page in a browser. [outputs/overview_2026-Q3.xlsx](outputs/overview_2026-Q3.xlsx) has every sentence in one table.

## What the payments data says

- 4,037 crore payments worth ₹45.13 lakh crore in three months, 22.3% more payments than a year ago.
- The average payment fell from ₹1,156 to ₹1,118. People use the phone for smaller purchases.
- Telangana is third, after Maharashtra and Karnataka.
- **A trap in the data:** Delhi seemed to have a district that grew by 80.6%. New districts had been added to the data, so growth per district could not be compared. The report now leaves it out and says so.

## How it works

| Step | File | What it does |
|---|---|---|
| 1 | `sql/01_checks.sql` | Five checks of the data. One problem stops everything |
| 2 | `sql/02_state_facts.sql`, `python/facts.py` | All numbers of the report, with window functions, written as finished words |
| 3 | `python/02_can_ai_do_the_sums.py` | Test: raw numbers to the AI |
| 4 | `python/03_write_reports.py`, `python/checker.py` | The AI writes five sentences per state. The checker reads each one. After a problem the AI gets one more try, then a fixed sentence is used |
| 5 | `python/04_ask_the_data.py` | A question in English becomes a small form, and fixed code runs the query. The AI never writes SQL |
| | `python/06_test_the_checker.py` | Puts mistakes into right sentences and counts how many the checker finds |
| 6 | `python/05_make_pages.py` | 36 web pages, one Excel file, one email draft (nothing is sent) |

## Run it

1. `pip install -r requirements.txt`
2. `python run_all.py` uses the saved AI answers. No model is needed.
3. Your own question needs [Ollama](https://ollama.com) (free) and `ollama pull qwen3:4b-instruct`. Then: `python python/04_ask_the_data.py "Which 3 states had the most payments?"`

## Limits

- PhonePe only, not all UPI payments.
- The checker checks numbers, directions, places and whole sentences. It does not check style or every possible wrong claim.
- The question tool knows five measures.
- A small free model. A larger one was not tested.
- Not set up on a schedule, and not run on Windows yet.
