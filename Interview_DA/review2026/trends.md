# Interview trends refresh, Dec 2026 (checked 2026-12-24; baseline = Oct 2026 research files)

Read this first:
- **[S] = search-result snippet or the search tool's summary only. NO web page was read** (direct fetch of 3 hosts failed: network not allowed). Verify before quoting a date or number.
- The search tool pooled several pages per answer, so the URL paired with a claim is the best match and may be wrong, even where not flagged.
- **[J] = my judgement or suggested wording, not observed in any source.** **[B] = local baseline files.**
- Most sources are prep blogs or vendors. No 2026 first-hand Hyderabad or Bengaluru DA report was found. Stars below are advice, not measured frequency.

## Cross-book summary
- SQL still leads. Expect live writing plus "why / what if" follow-ups ([B]; https://www.interviewquery.com/p/ai-in-technical-interviews-2026-data [S]).
- New since baseline: AI verification questions, anti-cheating checks, AI screening rounds, pressure on entry-level hiring.
- Hiring: white-collar +2% year on year, 0-3 years -0.5%, AI/ML +20% (Naukri Oct-Nov 2026 as retold) https://dev.to/skills101india/naukri-jobspeak-oct-nov-2026-fresher-hiring-flat-aiml-jobs-up-20-f2g [S].
- Indeed India data/analytics postings -14% in 3 months to Jul 2026 https://skillcept.online/resources/is-data-science-saturated/ [S].
- Fix first (dated): Looker Studio name, Tableau exam name, Power BI Q&A date, Infosys test disruption, UPI/labour-code/CPI facts. Details below.

## Interview formats and question styles
### Round types (2025-2026)
- Online assessment: aptitude + communication screen, then SQL; 3-5 rounds overall https://upplioai.com/resources/data-analyst-interview-questions-for-freshers [S].
- Live SQL on a shared screen or coding platform; narrate as you write https://evikaacademy.com/blog/data-analyst-interview-preparation-india-2026 [S].
- A commonly described loop: SQL test or take-home, live SQL 30-45 min (2-3 problems), business case, behavioural https://dev.to/manyoffer_career/data-analyst-interview-questions-2026-what-actually-shows-up-across-all-three-rounds-29g5 [S].
- Take-home case/dashboard, then presentation; one guide says 4-7 days is usual https://careerservices.upenn.edu/blog/2026/01/29/data-analyst-case-study-interview-2026-guide/ [S] (US source).
- Project deep-dive; follow-ups on chosen aggregations, late-arriving data, scaling https://prachub.com/resources/data-analyst-take-home-presentation-explain-your-findings-and-handle-follow-up-questions [S] (attribution within the result set uncertain).
- One-way (recorded) video: fixed prompts, e.g. "walk through an analysis that changed a decision", "a time your analysis was wrong" https://testlify.com/one-way-video-interview-questions/ [S] (generic vendor list, not India reports).
- AI/bot screening before a human at more Indian IT firms https://www.crackinterviewai.in/blog/ai-interview-round-wipro-virtusa-cognizant-infosys-tcs [S] (vendor, weak). No first-hand DA report found.
- AI-assisted rounds: 1.1% of technical interview reports in Q3 2026 (0.04% in Q1 2025); most still ban AI https://www.interviewquery.com/p/ai-in-technical-interviews-2026-data [S] (self-reported, not India or DA specific).
- AI-allowed mode is switched on by the interviewer on HackerRank; proctor mode flags tab switches and leaving full screen https://hackerrank-knowledge-base.help.usepylon.com/articles/5663779659-proctor-mode , https://www.aceround.app/blog/hackerrank-ai-assisted-interview-guide/ [S].
- Integrity checks: Infosys postponed online and in-person tests for 20,000+ applicants (June 2026) over reported impersonation; it had moved to online + in-person https://www.peoplematters.in/news/recruiting-and-onboarding/infosys-postpones-hiring-exams-for-20000-candidates-following-impersonation-cases-50153 [S].
- Advice to add in Book 0: ask the recruiter whether AI, Excel help, or a second screen is allowed [J].

### Wording and follow-up chains, by skill (reviewers: use as answer "Likely follow-ups")
- SQL [S: https://www.codebegun.com/interview/sql/how-to-find-the-second-highest-salary-in-sql , https://sanjaysokal.com/blog/second-highest-salary-sql]: "2nd highest salary" -> ties/duplicates? -> RANK vs DENSE_RANK -> per department -> Nth -> who earns it -> no 2nd value returns what?
- SQL [J]: "Read your query aloud" -> what grain is the result? -> did the join multiply rows? -> how would you check the total? -> faster version?
- SQL topics reported at Indium: joins in scenarios, HAVING vs WHERE, execution order, LAG https://www.interviewquery.com/guides/indium-software-data-analyst [S].
- Excel/MIS: timed 20-45 min task on raw data: lookup, SUMIFS, pivot, duplicate check https://celselabs.com/blog/what-is-mis-executive [S] (attribution uncertain). Chain [J]: VLOOKUP -> why #N/A? -> XLOOKUP/INDEX-MATCH -> older Excel? -> prove pivot total = source total.
- Python: live tasks: groupby+agg, merge on key, fill nulls with group mean, multi-condition filter https://codebasics.io/blog/top-10-python-interview-questions-for-data-analyst-roles-in-2026 [S] (attribution uncertain). Chain [J]: merge -> row count changed, why? -> validate= -> do it in SQL.
- Power BI: "report is slow": Performance Analyzer -> DAX or render? -> star schema, unused columns, bi-directional filters -> visuals per page -> DirectQuery source https://hyring.com/jobseeker-toolkit/interview-questions/technical/power-bi [S] (attribution uncertain). RLS: static vs dynamic -> who bypasses it (workspace editors) https://www.cohesyve.com/interview-questions/power-bi [S] (attribution uncertain).
- AI use: "Walk me through an analysis where you used an AI assistant" -> where was it wrong? -> how did you check? -> what data do you never paste in? https://www.kore1.com/data-analyst-interview-questions-2026/ [S].
- AI SQL [S: https://upplioai.com/resources/data-analyst-interview-questions-for-freshers] (attribution uncertain): generate with AI, then explain and improve it without the tool.
- Guesstimate: estimate daily ride bookings in India -> what would cut demand? https://evikaacademy.com/blog/data-analyst-interview-questions-2026 [S] (attribution uncertain).
- Stats [J]: "p = 0.03, ship it?" -> meaning of p -> practical size -> peeked early? -> groups split 60/40 instead of 50/50?
- Aptitude [J]: timed MCQ, no follow-ups; occasionally "explain your approach" at interview.
- Scenario/case [J]: "Sales fell 20%" -> is the data right? -> which segment? -> one hypothesis first -> what do you tell the manager today?
- Domain [J]: "Which 3 metrics for attrition / credit risk?" -> define the denominator -> what could mislead?
- HR/soft [J]: "Why leave HR?" -> show proof project -> who used it -> what did you learn from failure?
- Logical [J]: puzzle aloud -> state assumptions -> "now add a constraint".

## Book 0 / 12 (process, job search, resume)
- Add: entry market is tight (numbers above). AI-led roles 4% of fresher postings (from 1%), data analyst 24% of them; fresher hiring -10% (foundit, Jul 2026) https://www.masaischool.com/resources/ai-jobs-in-india-2027 [S].
- Add: LinkedIn India Skills on the Rise 2026 lists querying, data storytelling, prompt engineering, workflow automation https://www.deccanchronicle.com/amp/jobs-and-education/most-sought-after-skills-in-india-1939538 [S].
- Add: recruiters report more AI-generated applications; defend every resume line https://www.peoplematters.in/amp/article/talent-management/exclusive-hiring-is-upbut-resumes-arent-converting-into-jobs-linkedin-explains-why-47872 [S].
- Add: proof of work (real GitHub projects) over course lists https://www.naukri.com/campus/career-guidance/?p=9907 [S] (attribution uncertain).
- Fix: Book12 Guide (~line 590) and FAQs Q93 say "Tableau Desktop Specialist"; now "Salesforce Certified Tableau Desktop Foundations" (July 2025) https://open-exam-prep.com/blog/tableau-desktop-specialist-exam-guide-2026 [S]. Fee reports conflict (US$75 vs 100); do not restate.
- Certs: AI-900 retired 30 Jun 2026, replaced by AI-901 https://learn.microsoft.com/en-us/credentials/support/retired-certification-exams [S]. No AI-900 mention found in books (grep).
- Google Data Analytics certificate now teaches Python (some Google pages still say R) https://www.coursera.org/professional-certificates/google-data-analytics [S]. Check Book 12 wording.
- BA roles: IIBA ECBA revised (75 min for 50 questions; blueprint reports conflict) https://www.adaptiveus.com/blog/ecba-2026-exam-update-new-syllabus-changes/ [S]. Mention only, hedged.
- BA rounds: BRD vs FRD vs SRS, Agile vs Waterfall, requirement gathering https://onjob.io/mock-interview/business-analyst/ [S]. Re-rate BA basics to 2 stars if Book 0 covers them [J].
- Service firms: Accenture cognitive round moving to game-based; sources disagree on stages https://papersadda.com/article/accenture-game-based-cognitive-2026-new-pattern/ [S]. Say "check your test invite".
- TCS NQT 2027 pattern not published by mid-Dec 2026; do not state one https://www.careerride.com/article/career-ahead/tcs-nqt/has-tcs-announced-nqt-2027-official-vs-rumour.aspx [S].

## Book 1 Excel
- Already handled: =COPILOT() retirement 14 Sep 2026 (Book01 Part11) https://mc.merill.net/message/MC1454373 [S].
- Add/re-rate: Agent Mode in Excel generally available (Jan 2026; needs Copilot or eligible plan) https://techcommunity.microsoft.com/blog/ExcelBlog/agent-mode-in-excel-is-now-generally-available-on-desktop/4457408 [S]. One 1-2 star question: "how do you check what the agent changed?" No Agent Mode mention found in books.
- Python in Excel: no book mentions it (grep); no interview evidence found. Optional 1 star [J].
- Office 2021 support ended 13 Oct 2026 https://software-supplies.co.uk/2026/05/02/office-2021-end-of-support-what-uk-users-need-to-do-before-october-2026/ [S]. GROUPBY/PIVOTBY not in 2021; 2024 status conflicts, so say "Microsoft 365".
- Fix: Book01 Part08 (~line 1040) says "Looker Studio (formerly Data Studio)"; Google renamed it back to Data Studio (April 2026) https://cloud.google.com/blog/products/data-analytics/looker-studio-is-data-studio [S]; paid tier is Data Studio Pro.
- New but niche: MOS Excel 2016 retired (third party says 30 Jun 2026, unconfirmed) https://practicetestgeeks.com/excel/excel-updates [S]. No action.
- MIS practical test (lookup, SUMIFS, pivot, duplicates) stays 3 stars [J].

## Book 2 SQL
- Keep 3 stars: joins, GROUP BY/HAVING, ties, window functions, CTE, NULLs https://www.interviewquery.com/p/sql-questions-data-analyst [S].
- Add to answers: "verify AI-written SQL" (wrong join, silent row duplication) [J].
- PostgreSQL 19 released 19 Nov 2026 https://www.postgresql.org/docs/19/release-19.html [S]. Version notes only.
- MySQL 8.0 end of life April 2026 (exact day differs); 8.4 LTS supported https://blog.invgate.com/mysql-8-0-end-of-life [S]. Re-label "MySQL 8.0" examples.
- SQL Server 2025 has native regex (GA 18 Nov 2025); REGEXP_LIKE needs compatibility level 170 https://devblogs.microsoft.com/azure-sql/general-availability-announcement-regex-support-in-sql-server-2025-azure-sql/ [S]. Fix any "SQL Server has no regex" line.
- No evidence found that any new dialect feature is being asked in interviews.

## Book 3 Python / pandas
- pandas 3.0 (21 Jan 2026): Copy-on-Write only; chained assignment does not update the parent; text is `str` dtype; needs Python 3.11+ https://www.heise.de/en/news/Pandas-3-0-brings-unified-string-type-and-performance-optimization-11154474.html [S] (details from the result set).
- Add if missing: "why did old code stop changing my DataFrame?" and "why does dtype == object fail?" (2 stars) [J]. Book code already runs on 3.0.5 [B].
- Python 3.10 reached end of life Oct 2026 https://en.wikipedia.org/wiki/Python_(programming_language) [S].
- Polars / DuckDB in DA interviews: no evidence found. Keep 1 star or omit.

## Book 4 Power BI / Tableau
- Fix/verify: Q&A retirement was "by December 2026" https://mc.merill.net/message/MC1218421 [S]; later guides say February 2027 (iOS/iPad virtual analyst 22 Jan 2027) https://dev.to/simantdhakal/power-bi-qa-is-retiring-what-to-remove-before-january-22-and-february-2027-32im [S]. Update Part11 Q10: "extended to Feb 2027, per third-party reports".
- Copilot replacement needs paid Fabric F2+ or Premium P1+ https://www.metisbi.co.uk/blog/power-bi-q-a-retirement-in-february-2027-what-breaks-and-how-to-migrate-to-copilot [S].
- PL-300 outline dated 20 April 2026; size of change reported differently https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/pl-300 [S]. Guides mention Copilot, visual calculations, DAX query view.
- DAX user-defined functions GA (June 2026) https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Power-BI-June-2026-Feature-Summary/ba-p/5193264 [S]. 1 star.
- Direct Lake on OneLake GA (March 2026) https://community.fabric.microsoft.com/t5/Power-BI-Updates-Blog/Power-BI-March-2026-Feature-Summary/ba-p/5173928 [S]. Keep Import vs DirectQuery vs Direct Lake at 2 stars [J].
- PBIR report format becoming default; rollout timing differs https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/power-bi-january-2026-feature-summary/5173952 [S]. No question needed.
- Calendar-based time intelligence was still preview (same March 2026 summary area) [S]; do not teach as default.
- Tableau: Tableau Next is positioned as agentic analytics (Tableau Agent, Pulse) https://www.tableau.com/blog/what-is-tableau-next [S]. No interview evidence; 1 star.

## Book 5 Statistics
- No new 2026 India-specific trend found.
- Keep product-test follow-ups: peeking, sample ratio mismatch, Simpson's, novelty https://www.datainterview.com/blog/ab-testing-interview-questions [S] (general, undated). Book 5/8 already mention SRM/CUPED (grep).
- Guesstimate/GDP/CPI examples: CPI base now 2024 (first release 12 Feb 2026), GDP base 2022-23 (27 Feb 2026) https://www.pib.gov.in/PressReleseDetailm.aspx?PRID=2226269 [S]. Check Book05 Part01 "base year" wording.

## Book 6 Aptitude
- Game-based sections: Accenture (above); Capgemini reported by one prep site only https://faceprep.in/article/capgemini-logical-reasoning-questions-with-answers/ [S]. Add a short format note, not new question banks.
- Communication test (spoken + written) remains an elimination stage at Cognizant/Accenture per prep sites https://dev.to/brevis_dewald_c67c3dedbf7/cognizant-genc-interview-questions-for-freshers-2026-test-pattern-sql-java-coding-and-hr-mdl [S].
- No evidence of changed quant topics; no re-rating.

## Book 7 Guesstimates / cases
- Fix/check: quick-commerce apps dropped "10-minute" branding in Jan 2026 after government intervention https://www.outlookbusiness.com/corporate/quick-commerce-giants-drop-10-minute-delivery-promise-after-govt-intervention [S].
- Dark-store unit economics is good case material, but figures conflict https://inc42.com/features/quick-commerce-in-2026-a-tale-of-two-balance-sheets/ [S]. Teach the formula, label numbers invented.
- UPI: 24.72 billion transactions, Rs 31.13 lakh crore, Nov 2026 (about 824 million a day) https://www.zeebiz.com/india/news-upi-transactions-november-2026-24-72-billion-transactions-406248 [S].
- Population: Census 2027 houselisting Apr-Sep 2026; population count Feb 2027 https://www.businesstoday.in/india/story/initial-phase-of-census-2027-to-begin-on-april-1-houselisting-to-be-done-within-30-day-period-509920-2026-01-08 [S]. No new official total; say "about 1.4-1.5 billion, rounded assumption" [J].

## Book 8 Scenarios
- Add (2-3 stars [J]): "AI summary/SQL disagrees with the dashboard", "manager pasted customer data into a public AI tool", "model recommendation contradicts raw data" https://interviewplan.ai/interview-questions/data-analyst [S] (attribution uncertain).
- Add (2 stars [J]): take-home presentation challenges: "why this metric?", "what if data arrives late?", "what would change your mind?" (prachub link above) [S].
- DPDP: main duties due about 13 May 2027; Consent Manager part about 13 Nov 2026; no notified amendment found https://www.mirvolegal.com/insights/dpdp-rules-2025-compliance-timeline/ [S]. Check Book 8/9 dates.

## Book 9 ML / AI tools
- Rising: validating AI output, privacy, over-reliance https://copilotinterview.com/blog/ai-interview-questions-for-data-analysts [S] (vendor). Raise these to 3 stars [J].
- AI skills in 15.4% of tech job descriptions (Naukri 2026) https://www.masaischool.com/resources/skills-to-learn-in-2027 [S] (all tech, not DA).
- Agents / MCP / semantic layer in DA interviews: no evidence found. No book mentions MCP; add at most one 1-star definition [J].
- ML internals: no evidence of a rise; keep baseline cuts [B].

## Book 10 Domain
- HR (add, 2 stars [J]): labour codes in force 21 Nov 2025; "wages" must be at least about half of pay via the 50% exclusion cap, not "basic = 50% of CTC" (sources differ) https://www.taxmann.com/post/blog/new-labour-code-salary-structure-ctc-restructuring-examples [S]. No book mentions labour codes (grep).
- BFSI: RBI expected-credit-loss rules effective 1 April 2027 https://www.sansalegal.com/post/rbi-issues-final-expected-credit-loss-directions-for-banks-effective-april-2027-india-s-biggest-pro [S]. Check Part03 wording.
- BFSI: two-factor authentication directions for digital payments effective 1 April 2026 https://kpmg.com/in/en/insights/2025/12/reserve-bank-of-india-rbi-authentication-mechanisms-for-digital-payment-transactions-directions-2025.html [S].
- Tax/finance: GST 2.0 from 22 Sep 2025; Income-tax Act 2025 from 1 April 2026 https://www.business-standard.com/economy/news/2026-rings-in-policy-tax-reforms-new-labour-codes-cbam-to-take-effect-125123100748_1.html [S]. Fix old GST slabs if any; slabs not verified here.
- Quick commerce: update "10-minute" wording (Book 7 link).

## Book 11 Soft skills
- Add (3 stars [J]): "How do you use AI in your work, and when was it wrong?" (kore1 link above). Books already have AI items (Part04 Q78, Part06 Q66, Part09 Q39): re-rate from 1 to 2-3 stars.
- Add (2 stars [J]): recorded one-way video technique (time limit, no interviewer reaction, look at camera); in-person re-verification of online answers.
- "A time your analysis was wrong" (testlify link above) [S]: check STAR bank has it.
- Career switch/gap advice specific to 2026: no evidence found.

## Book 13 / 14 Logical reasoning
- No evidence found of new question types or exam changes for Indian analyst hiring.
- Vendor tests still list puzzles, arrangements, deductions, data sufficiency, critical thinking https://mettl.com/test/logical-reasoning-ability-test/ [S].
- Optional note in Book 13 Part 1: some firms use game-based sections and proctoring (links above). No re-rating.
- Book 14 (teaching textbook): no change needed [J].

## Not found (do not claim)
- Company-wise 2026 loops for Amazon, Deloitte, Wells Fargo, Flipkart, Meesho, PhonePe: no new first-hand evidence; keep Oct baseline [B].
- Any certification newly required by JDs; any new JD skill-frequency sample (baseline n=186 not re-run) [B].
