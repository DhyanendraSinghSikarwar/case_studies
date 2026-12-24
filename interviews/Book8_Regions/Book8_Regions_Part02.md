# Book 8 — Part 2: North America (United States, Canada)

**Topic:** How hiring for data science, ML engineer, applied scientist, research scientist and GenAI roles tends to run in the United States and Canada, how the process differs from the Indian process, and how to use Books 1-7 to prepare, built from live search research with an evidence tag on every claim.

**Target:** 2 region profiles  |  **Actual:** 2 (United States, Canada)  |  **Date:** 2026-10-31, reviewed 2026-12-24  |  **Status:** Complete (profiles merged, checked, reviewed)

**Scope note:** same profile layout as Part 1. The United States profile is split by employer segment (big tech, finance, healthcare, consulting, research labs, start-ups, government) and every claim carries a segment tag, because no segment describes the whole market. The Canada profile names the hub where a source does (Toronto, Montreal, and so on). Pay is out of scope. Work authorisation sections only name the official authority to consult and what to verify there: nothing in this book states a visa, work-permit, immigration, tax or employment-law rule, threshold, fee or timeline. Items that touch law (Quebec language rules for job ads, Ontario's "Canadian experience" posting change, AI-disclosure rules) are reported only as things candidates may see in coverage, tagged unverified, with no legal claim. Comparisons with India are about process, never about people.

**How to read the evidence tags:** `[S1]`, `[S2]`... point to the numbered sources at the end of the same profile; `[G]` is a general pattern, not specific to the country; `[U]` is unverified or weakly sourced and should be checked. "Anecdotal" means a single candidate report, which is never the norm. Book 9 (soft skills) is written; the profiles point to its parts where relevant.

**Evidence limits:** WebFetch does not work in this environment, so no page was opened; every source is a WebSearch result snippet or summary. Evidence levels: United States Medium for big-tech loops and CV conventions, Thin for every other segment; Canada Thin to Medium (solid on resume conventions, thin on interview evidence, which is mostly single Toronto reports). Several Glassdoor and similar details come from search summaries of more than one page, so some source lines say the page-to-detail match is approximate. AI-policy statements for candidates conflict across blogs and secondary reporting and are flagged. Confirm everything on the employer's own pages and the official sources named in each profile. See `scratch/B8P02_R*/sources.md` and `review_notes/Book8_Part02_review.md`.

---

## Comparison at a glance (process features only, only what the profiles support; read each profile for tags and caveats)

| Region | Evidence | Stages as reported | Live coding versus take-home | CV conventions (sources partly disagree) | Official place to check |
|---|---|---|---|---|---|
| United States (R1) | Medium (big tech, CV); Thin (other segments) | Big tech data science: recruiter screen, technical screen (SQL, sometimes a short product case), loop of about four to five rounds (SQL, statistics, product sense, experimentation, behavioural); ML engineer loops add coding and ML design | Live coding and SQL common in big-tech reports; take-home appears in some segments (tagged per segment) | One page early in a career, two pages with more experience; no photo or personal details; referrals described as a hiring channel | USCIS, the Department of State and the Department of Labor named without URLs (none appeared in results); USAJOBS portal for federal jobs |
| Canada (R2) | Thin to Medium | Recruiter or hiring-manager screen first in most reports, then a technical step, then depth rounds | Both shapes in single reports: live coding (Toronto) and take-home (Loblaw Digital, Kinaxis, Unity Montreal) | No photo, one to two pages, a cover letter, applicant-tracking-friendly layout; length advice differs | Government of Canada "Work in Canada" page and Job Bank named |

Patterns across both profiles, each supported where tagged: a recruiter or manager screen followed by SQL or coding is the common start; behavioural and leadership-style questions are expected; CV conventions are short, photo-free and personal-detail-free in both markets [G]. Treat these as things to prepare for, not as a promised process.

---

### R1 United States (North America)

**Evidence level:** Medium for big-tech loops and CV conventions, Thin for every other segment. The US market is broad, so this profile is split by employer segment and no segment is generalised to the whole market. Big-tech data science and ML loops are described by several guides and anonymous candidate reports that broadly agree on shape [S1][S2][S4][S5]. Finance, healthcare, consulting and research-lab evidence is a few prep-site guides and single reviews each [S10][S11][S12][S14][S16]. Start-ups are covered by commentary only [S32]. Government is sourced only at the application-portal level [S18]. Defence: not found [U]. Snippets only; no page was opened. Segment labels used below: (big tech), (finance), (healthcare), (start-up), (consulting), (government), (research lab).

**Market snapshot for data and ML roles (as reported):**
- Segments seen in results: big tech (Google, Meta, Uber, Amazon) [S1][S3][S4][S8]; finance (Capital One) [S10]; healthcare and pharma (GSK, Pfizer, CVS Health) [S11][S12][S13]; consulting (McKinsey QuantumBlack) [S14][S15]; start-ups, as general commentary with no named US firm confirmed [S32]; federal agencies via USAJOBS announcements [S18]. Defence employers: not found [U].
- Role type matters by segment. Product-focused data scientist loops (SQL, stats, product sense) are reported mainly at consumer big tech [S1][S3][S4]. Applied scientist and research scientist loops add science or research rounds [S8][S16][S17].
- Market direction (directional only; vendor and blog sources): one summary of Indeed Hiring Lab figures says ML and AI engineer listings sit well above their 2020 level while overall tech listings sit well below, and other pieces say the generic data scientist title is shrinking in favour of specialists who ship production systems [S34][S35]. Treat these as commentary, not measurement.
- 2026 brought large tech job cuts alongside AI hiring, per a trade summary of layoff counts, so check that a requisition is live [S37].
- Hubs and hiring season: not found in sources [U]. Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. (big tech, data scientist) Recruiter screen, then a technical screen, usually SQL and sometimes a short product case, then a multi-round loop [S2][S3]. One Meta report describes a 45-minute video screen combining SQL and product questions (anecdotal) [S3].
2. (big tech, data scientist) The loop is typically four to five rounds across SQL, statistics, product sense, experimentation and behavioural; this is a pattern across anonymous reports, not a fixed format [S2][S3]. One Uber report lists five rounds: product sense, stats and experimentation, applied modelling, data processing, behavioural bar-raiser (anecdotal) [S4]. One Google product data scientist report lists stats and modelling, experimentation and a "Googleyness" round (anecdotal) [S1].
3. (big tech, ML engineer) Recruiter screen, one or two coding rounds, an ML system design round and a behavioural round; one guide gives four to six stages over three to six weeks [S5][S6]. Meta reports range from two coding rounds plus one ML design round plus one behavioural round (anecdotal) [S7].
4. (big tech, applied scientist) Amazon guides describe leadership-principle questions throughout, alongside coding, ML depth and breadth, system design and science application; stage counts differ between guides [S8][S9]. Amazon's own prep page for the role exists, but only title-level text appeared [S8].
5. (research lab) Research scientist loops at DeepMind and Meta FAIR are described as including a research talk or job talk plus research-focused interviews, with coding and behavioural rounds (a guide and a few reviews; anecdotal) [S16][S17].
6. (finance) Capital One analyst and senior analyst reports describe a recruiter screen, an online assessment of messy-data work, then a final day of several interviews with case, data-challenge and behavioural parts [S10]. This is a data analyst loop at one firm, not proof for all banks. Model-risk and quant-style data science loops: no interview guide found [U].
7. (healthcare) GSK reviews and a Pfizer guide describe a recruiter conversation, a behavioural or technical interview, a take-home case on a healthcare-style dataset and a presentation to a panel [S11][S12]. One CVS Health review describes a long virtual onsite mixing behavioural questions, A/B testing and industry cases (anecdotal) [S13].
8. (consulting) QuantumBlack reports describe an online coding and stats assessment, technical experience interviews, a pair-programming interview and a data-science case of 45 to 60 minutes; sources disagree on round counts [S14][S15]. In 2026 McKinsey piloted a final-round exercise in which some candidates work a case with its AI assistant and are watched on how they use it; which candidates and which tool sources report differently [S38].
9. (government) Federal roles are applied for through USAJOBS announcements; each posting sets its own rules, and some use a resume builder and an online questionnaire [S18]. Interview stages for federal data roles: not found [U].
10. Timelines: a "three to six weeks" figure appears in one ML guide [S6]; one Meta report cites about two months (anecdotal) [S17]. No reliable market-wide timeline found [U].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| SQL / data wrangling screen | Standard in big-tech data scientist loops; a messy-data online assessment at one finance firm | SQL, data cleaning, calculations | [S2][S3][S10] anecdotal |
| Statistics and experimentation | Reported at Google, Uber, Meta data scientist loops | Sampling, tests, A/B design | [S1][S2][S4] anecdotal |
| Product sense / business case | Reported at big tech, finance, healthcare, consulting | Metric reasoning, framing, recommendation | [S2][S3][S10][S13][S15] anecdotal |
| Live coding | Reported in ML engineer and applied scientist loops | Python and algorithms | [S5][S7][S8] |
| ML system design | Standard in ML engineer loops (big tech) | End-to-end ML architecture | [S5][S6][S7] anecdotal |
| Take-home | Reported in healthcare, consulting and start-up-style processes; views on its value are mixed | Analysis, code quality, communication | [S11][S12][S24][S25][S32] anecdotal |
| Presentation of a case or past work | Reported in healthcare and research-lab processes | Communication to mixed audiences | [S11][S12][S16][S17] anecdotal |
| Behavioural / leadership-style | Reported in most big-tech loops; Amazon applies it throughout | Past examples, depth under follow-up | [S2][S5][S8][S9] |
| Pair programming with AI tools | Spreading: reported at Meta, a Google pilot and some start-ups (see Book 7 Part 1) | Prompting, review, debugging, explanation | [S29][S31][S32] mixed quality |

Candidate reports are anecdotal; a single report is not the norm for the segment.

**Culture and communication style in interviews:**
- Behavioural answers in STAR form (situation, task, action, result) are the standard advice in guides, and interviewers are described as probing the depth and authenticity of stories with follow-ups [S9][S8].
- Specific results and your own contribution are expected in answers; this comes from prep guides, not a study [S9][G].
- Tone, small talk and formality norms: not found in sources [U].

**CV and application format:**
- Length: most guides say one page for early-career candidates and two pages once experience is longer; one gives about seven years as the point for two pages (guides pooled in a search summary; university and commercial pages) [S19][S20][S21].
- Photo, date of birth, marital status: guides advise leaving them off, and a university engineering career page says the same [S19][S20]. One source gives anti-discrimination rules as the reason; this book makes no legal claim [U].
- Layout: plain single column with standard headings (summary, skills, experience, projects, education), no text boxes or images, because applicant-tracking systems read plain text better; file-type advice conflicts (some say PDF, some .docx unless the posting says otherwise), so follow the posting [S19][S20][S21].
- Cover letter and references: no usable guidance appeared in the results [U].
- Federal applications differ: since September 2025 resumes are limited to two pages, and USAJOBS will not let you build or upload a longer one [S39][S40]. Some announcements also use the resume builder and an online questionnaire; read each announcement [S18].
- Referrals as a channel: an SHRM-hosted item is titled as saying referrals remain a top source of hires [S22]. A search summary reported an Ashby analysis putting referrals at roughly 18 per cent of hires and called the widely repeated 30 to 50 per cent figure weakly sourced; the page carrying the Ashby figure was not identified, and a referral-statistics page [S23] came from the same result list, so attribution is approximate [S23][U]. Referral share by employer size and sector: not established [U].

**Language and location notes:**
- English is the working language in all sources; no non-English requirement appeared [G].
- Hubs, remote versus office policy and hiring season: not found in sources [U].
- Google is reported to have reintroduced in-person rounds over AI-cheating concerns (secondary reporting) [S30].

**Work authorisation: where to check:**
- Official bodies a candidate should check: US Citizenship and Immigration Services, the Department of State and the Department of Labor; no URL for them appeared in the results, so find them through the official government site [U].
- For federal jobs, the USAJOBS portal and each announcement state who may apply: https://www.usajobs.gov/job/809634200 [S18].
- Verify on official pages: which route applies to you, what the employer must do, and timelines. This book states no rules and no figures [G].
- For what employers may ask in interviews, check the Equal Employment Opportunity Commission's own pages; results gave only law-firm and career-site summaries, which are not used here [U].

**Process differences for candidates coming from India's process:**
- Expect a recruiter screen, a technical screen and a multi-round loop at one employer, rather than a single large test; stage counts vary by team [S2][S5][G].
- Expect SQL, statistics, experimentation and product-sense as separate rounds for data scientist roles at consumer tech [S2][S3][S4].
- Expect an explicit behavioural round, with Amazon applying leadership-principle questions throughout [S8][S9].
- Expect a CV of one page, with no photo or personal details, and at some employers a plain layout tuned for applicant-tracking software [S19][S20].
- Expect referrals and networking to be a real channel for reaching a recruiter; the share is uncertain [S22][S23].
- Expect some employers to use a take-home or presentation, and policies on AI tools to differ, so ask [S11][S24][S27].
- Segment differences are wider than any single US pattern: a pharma panel, a consulting case and a big-tech loop have different shapes [S10][S11][S14].

**How to use Books 1-7 for this market:**
- Book 3 Part 4 (window functions: ranking, top-N per group), Part 6 (date/time: retention, cohorts) and Part 8 (funnels, conversion, DAU/MAU, product metrics) for SQL screens [S2][S3].
- Book 1 Part 10 (A/B testing, causal inference, experimentation) and Book 1 Part 13 (statistics deep dive I) for stats and experimentation rounds [S1][S4].
- Book 6 Part 1 (product metrics and metric drops) and Book 6 Part 5 (business case studies) for product-sense and case rounds [S3][S10].
- Book 1 Part 11 (ML system design) and Book 4 Part 6 (serving) for ML engineer design rounds [S5][S7].
- Book 1 Part 12 (NumPy/pandas/sklearn live-coding & AI-code-review rounds) and Book 5 Part 1 (arrays and hashing) for coding rounds and AI-assisted formats [S5][S31].
- Book 2 Part 12 (GenAI system design + coding) for GenAI roles [G].
- Book 6 Part 9 (domain sets: fintech, e-commerce, healthcare, ads) for finance and healthcare segments [S10][S11].
- Book 6 Part 6 (stakeholder conflicts & trade-off decisions) for behavioural rounds [G].
- Book 9 Parts 1 and 2 (STAR stories, communication) [G].

**Preparation checklist (2 weeks):**
- Days 1-2: One-page plain CV without photo or personal details; list people in your network who could refer you [S19][S20][S22].
- Days 3-4: SQL and pandas: Book 3 Parts 4, 6, 8 [S2][S3].
- Days 5-6: Stats and experimentation: Book 1 Parts 10, 13 [S1][S4].
- Days 7-8: Product-sense and business-case practice: Book 6 Parts 1, 5 [S3][S10].
- Days 9-10: ML system design for ML roles: Book 1 Part 11 [S5][S7].
- Days 11-12: Write STAR stories with results and follow-up depth [S9][G].
- Days 13-14: Mock loop; prepare a 10 to 15 minute project or case presentation if the segment uses one; ask the recruiter about AI-tool policy and take-home scope [S11][S27][G].

**Common mistakes:**
- Treating one segment's loop (big tech) as the US process for finance, healthcare or government [S10][S11][S18].
- Preparing only coding for data scientist loops that include stats, product sense and behavioural rounds [S2][S4].
- Generic behavioural answers with no result or follow-up depth [S9].
- Using AI tools in a round or take-home without checking the stated policy [S27][S30].
- Quoting a referral-share figure from a blog without its origin [S23].

**Recent changes and AI-era notes:**
- Policies are mixed and changing, and sources disagree: a 2026 tracker says Amazon candidates acknowledge not using unauthorised tools; Anthropic's candidate guidance (dated July 2025) allows AI to refine application materials but not in live interviews or take-homes unless it says so [S41]; Meta and Google are reported both as restricting AI and as piloting AI-assisted coding rounds (blogs and secondary reporting; check with the recruiter) [S27][S28][S29][S30].
- Google is reported to require at least one in-person round, and Cisco and McKinsey are reported to have added in-person interviews for some roles [S30][S42].
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].
- Take-home debate: some posts argue AI has weakened take-homes and favour live rounds, others describe candidates choosing between formats (blogs, one podcast, anonymous forum threads) [S24][S25][S26][S36].
- A data-engineering survey claims most companies ban AI on take-homes while most candidates use it; it is specific to data engineering and not used as evidence for ML roles [S33][U].
- Market commentary on ML roles rising and entry-level pressure is vendor and blog material, not official statistics [S34][S35].

**Sources:**
- S1: https://www.tryexponent.com/experiences/google-senior-data-scientist-interview-190f70 . Supports: one Google senior product data scientist report (stats and modelling, experimentation, Googleyness; SQL plus schema design screen); anecdotal, via search summary. Seen 2026-10-31. Snippet only.
- S2: https://www.tryexponent.com/blog/data-science-interview-guide . Supports: 2025 guide describing recruiter screen, technical screen, multi-round onsite (SQL, stats and ML, product case, behavioural); commercial. Seen 2026-10-31. Snippet only.
- S3: https://www.glassdoor.co.uk/Interview/Meta-Interview-E40772-RVW96638825.htm . Supports: Meta reports as pooled in a search summary (45-minute screen with SQL and product questions; SQL, product sense, stats, behavioural loop); attribution approximate; anonymous. Seen 2026-10-31. Snippet only.
- S4: https://dataford.io/interview-guides/uber/data-scientist/experiences . Supports: one Uber data scientist report of a five-round virtual onsite; anecdotal, via summary. Seen 2026-10-31. Snippet only.
- S5: https://www.tryexponent.com/courses/ml-engineer/ml-engineer-intro/ml-engineer-interview-loop . Supports: typical ML engineer loop with coding, ML system design and behavioural rounds; commercial. Seen 2026-10-31. Snippet only.
- S6: https://www.f1jobs.io/resources/blog/ml-engineer-interview-loop-2026 . Supports: four to six stages over three to six weeks, as reported in a search summary that pooled several guides, so attribution is approximate; commercial. Seen 2026-10-31. Snippet only.
- S7: https://dataford.io/interview-guides/meta/machine-learning-engineer/experiences . Supports: Meta ML engineer reports (two coding rounds, one ML design, one behavioural) via a search summary; anecdotal. Seen 2026-10-31. Snippet only.
- S8: https://amazon.jobs/content/en/how-we-hire/applied-scientist-interview-prep . Supports: Amazon's own applied scientist prep page exists; the leadership-principle and loop details in the summary came from several third-party guides, so attribution is approximate. Seen 2026-10-31. Snippet only.
- S9: https://www.interviewquery.com/guides/amazon-data-scientist . Supports: guide saying interviewers probe two to three principles with follow-ups and STAR advice; commercial. Seen 2026-10-31. Snippet only.
- S10: https://www.interviewquery.com/guides/capital-one-data-analyst . Supports: Capital One analyst loop (recruiter screen, online assessment, final day with case, data challenge and behavioural); data analyst role, commercial guide plus reviews. Seen 2026-10-31. Snippet only.
- S11: https://static.glassdoor.com.ar/Interview/GSK-Interview-E3477-RVW90585806.htm . Supports: GSK review stages as pooled in a search summary (recruiter, behavioural, take-home case, panel presentation); anecdotal; attribution approximate. Seen 2026-10-31. Snippet only.
- S12: https://www.cleverprep.com/companies/pfizer/data-scientist . Supports: Pfizer guide describing a take-home case and presentation; prep-site, unverified against Pfizer. Seen 2026-10-31. Snippet only.
- S13: https://www.glassdoor.ie/Interview/CVS-Health-Interview-E437-RVW54872907.htm . Supports: one CVS Health review of a long virtual onsite with behavioural, A/B testing and industry cases; anecdotal. Seen 2026-10-31. Snippet only.
- S14: https://preplounge.com/en/consulting-forum/mckinsey-data-scientist-tei-technical-interview-1121 . Supports: forum thread on McKinsey data scientist technical experience interviews; anecdotal. Seen 2026-10-31. Snippet only.
- S15: https://www.hackingthecaseinterview.com/pages/mckinsey-quantumblack-interview . Supports: QuantumBlack guide with coding and stats assessment and a 45 to 60 minute data-science case, round counts disagree across sources; commercial. Seen 2026-10-31. Snippet only.
- S16: https://www.techinterview.org/post/3233474918/deepmind-interview-process-2026/ . Supports: DeepMind research scientist loop with a research talk, research interviews, coding and behavioural; blog. Seen 2026-10-31. Snippet only.
- S17: https://static.glassdoor.at/Interview/Meta-Interview-E40772-RVW101763834.htm . Supports: Meta research-type reports as pooled in a summary (job talk, about two-month process in one review); anecdotal, attribution approximate. Seen 2026-10-31. Snippet only.
- S18: https://www.usajobs.gov/job/809634200 . Supports: a USAJOBS announcement; search summary of several announcements says application is via USAJOBS, resume builder or questionnaire in some, each posting differs. Seen 2026-10-31. Snippet only.
- S19: https://engineering.utdallas.edu/engage/students/technical-resume-best-standards-and-practices . Supports: university technical-resume guidance on plain layouts and leaving off photo and personal details. Seen 2026-10-31. Snippet only.
- S20: https://atsverification.com/blog/us-resume-format-2026/ . Supports: 2026 US resume format guide (length, no photo, plain layout, file-type advice); commercial. Seen 2026-10-31. Snippet only.
- S21: https://tobeadatascientist.substack.com/p/here-is-how-to-structure-your-data-science-resume . Supports: data science resume structure (standard headings, one column); newsletter. Seen 2026-10-31. Snippet only.
- S22: https://shrm.org/topics-tools/news/talent-acquisition/employee-referrals-remain-top-source-hires . Supports: title-level evidence that referrals remain a top hiring source; no figures read. Seen 2026-10-31. Snippet only.
- S23: https://www.noon.ai/blog/articles/360-employee-referral-statistics-2026 . Supports: referral statistics page in the result list; the roughly 18 per cent Ashby figure and the caution about the 30 to 50 per cent claim came from a summary of several results, so attribution is approximate; vendor blog. Seen 2026-10-31. Snippet only.
- S24: https://towardsdatascience.com/take-home-exercises-can-make-or-break-your-ds-interviews-5aac8b63f6d1 . Supports: article on take-homes in data science interviews, including difficulty asking clarifying questions; blog. Seen 2026-10-31. Snippet only.
- S25: https://towardsdatascience.com/please-stop-giving-take-home-assignments-to-data-science-candidates-e47b1cc5a9f3/ . Supports: opinion against take-homes for data science candidates; blog. Seen 2026-10-31. Snippet only.
- S26: https://www.techinterview.org/post/3233476830/live-coding-vs-take-home-2026/ . Supports: 2026 post arguing live coding is overtaking take-homes because of AI; blog. Seen 2026-10-31. Snippet only.
- S27: https://www.techinterview.org/post/3233474911/ai-tool-policy-tracker-tech-companies-2026/ . Supports: 2026 tracker of company AI-in-interview policies (Amazon acknowledgement, Meta restrictions, "use your usual tools" on mid-tier take-homes); blog, check with the recruiter. Seen 2026-10-31. Snippet only.
- S28: https://fortune.com/2025/07/21/billion-dollar-giant-anthropic-ai-ban-hiring-policy-change-job-seekers-interview-process . Supports: 2025 news report on Anthropic's policy on AI in live interviews; later reversal reported elsewhere, current position unverified. Seen 2026-10-31. Snippet only.
- S29: https://careers.northeastern.edu/blog/2026/05/13/googles-ai-assisted-coding-interview-2026-guide/ . Supports: university career blog on a Google AI-assisted coding interview pilot (secondary). Seen 2026-10-31. Snippet only.
- S30: https://www.cxodigitalpulse.com/google-reinstates-in-person-job-interviews-amid-rising-ai-cheating-concerns/ . Supports: secondary report that Google reintroduced in-person interviews over AI-cheating concerns. Seen 2026-10-31. Snippet only.
- S31: https://www.techinterview.org/post/3233474916/cursor-era-pair-programming-interview/ . Supports: post on AI-enabled pair-programming interview formats, including a reported Meta pilot; blog. Seen 2026-10-31. Snippet only.
- S32: https://www.recruitingfromscratch.com/blog/is-leetcode-dead-how-ai-startups-are-changing-technical-interviews . Supports: recruiter blog on start-up loops with portfolio chat, tool-aided coding and light take-home; general, not US-specific. Seen 2026-10-31. Snippet only.
- S33: https://datadriven.io/blog/80-of-des-use-ai-on-take-homes-now-what . Supports: data-engineering survey claim on AI use in take-homes; DE-specific, vendor. Seen 2026-10-31. Snippet only.
- S34: https://www.interviewquery.com/p/jan-data-science-job-market-report . Supports: January 2026 market report citing Indeed Hiring Lab-based figures for data scientist listings (via a pooled summary); vendor, approximate. Seen 2026-10-31. Snippet only.
- S35: https://aiweekly.co/node/2390 . Supports: newsletter piece on ML roles rising while tech cuts continue; vendor, directional. Seen 2026-10-31. Snippet only.
- S36: https://www.teamblind.com/post/airbnb-is-making-me-do-a-homework-assignment-for-their-data-science-interview-tt-wahocbwa . Supports: anonymous forum thread about a take-home for a data science interview; anecdotal. Seen 2026-10-31. Snippet only.
- S37: https://www.fullstack.com/blog/tech-hiring-trends-2026-what-employers-need-to-know . Supports: 2026 job-cut and AI-hiring summary; vendor. Seen 2026-12-24. Snippet only.
- S38: https://www.irishtimes.com/business/2026/01/14/mckinsey-challenges-graduates-to-use-ai-chatbot-in-recruitment-overhaul . Supports: McKinsey AI-assistant interview pilot. Seen 2026-12-24. Snippet only.
- S39: https://www.opm.gov/policy-data-oversight/hiring-information/merit-hiring-plan-resources/agency-guidance-on-the-two-page-limit-on-resume-length . Supports: official two-page federal resume limit. Seen 2026-12-24. Snippet only.
- S40: https://help.usajobs.gov/faq/application/documents/resume/page-limit . Supports: USAJOBS enforces the page limit. Seen 2026-12-24. Snippet only.
- S41: https://www.anthropic.com/candidate-ai-guidance . Supports: official candidate AI guidance. Seen 2026-12-24. Snippet only.
- S42: https://www.entrepreneur.com/business-news/google-mckinsey-reintroduce-in-person-interviews-due-to-ai/496041 . Supports: in-person rounds added by some employers. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Medium for big-tech loop shape and CV conventions; low for round counts and timelines (anonymous reports, mixed years) [S1][S2][S6].
- Thin for finance, healthcare, consulting, research labs, start-ups and government; defence not found [U].
- Not found: hubs, hiring season, cover letter and reference conventions, federal interview stages, model-risk loops [U].
- Verify with the recruiter: stages, take-home scope, AI-tool policy, level and team format.
- Verify on official pages: work authorisation, and federal announcement rules [S18].

### R2 Canada (North America)

**Evidence level:** Thin to Medium. No Canada-wide guide to data scientist, ML engineer or applied scientist loops appeared. The process picture is a scatter of single anonymous Glassdoor and Jointaro reports, mostly Toronto, plus two vendor guides for Shopify [S1][S2][S3][S4][S5]. Montreal has two or three small reports, Vancouver, Waterloo, Ottawa and Calgary have almost none for interviews [S11][S13]. CV conventions, the Quebec language rules and AI-in-hiring coverage are better sourced, but mostly from commercial blogs, law-firm notes and press [S14][S18][S24]. Snippets only; no page was opened. Borealis AI, Mila, Vector Institute and Cohere interview detail was searched for and not found [U].

**Market snapshot for data and ML roles (as reported):**
- Hubs, by a 2026 CBRE tech-talent ranking summarised in press: Toronto third in North America, Waterloo Region tenth, Vancouver ninth, Montreal eleventh, Ottawa fourteenth, Calgary fifteenth [S28]. The same coverage says most Canadian AI jobs sit in Toronto, Montreal and Vancouver [S28]. Treat the ranking as one commercial report.
- Another guide names Toronto, Vancouver, Montreal, Ottawa, Calgary and Waterloo as hubs and Amazon among large Vancouver offices [S32]. An industry report says Ontario holds about half of Canada's tech workforce [S29].
- Employer types in the reports, Toronto: banks (RBC, TD) [S1][S8], e-commerce and platforms (Shopify, Instacart, Loblaw Digital) [S2][S7][S9], fintech and payments (Stripe, Affirm) [S6][S12], software firms (Kinaxis, Exadel) [S4][S10], big tech (Meta) [S5]. Montreal: an insurer (Intact) and a games and software firm (Unity, one review) [S13][S11].
- Market direction: one 2026 industry report describes modest growth and steady AI-skill demand [S29]. A single October 2026 vendor snapshot found very few entry-level titles among open Data and AI roles in Canada, and another source says AI and ML roles are usually mid-to-senior; weak, one-day evidence [S30]. A 2026 press report describes a hard, selective tech job market after layoffs, with AI roles doing better than other tech roles [S36].
- Hiring season: not found in sources [U]. Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. Recruiter or hiring-manager screen first in most reports (Exadel HR call, Kinaxis and Loblaw hiring-manager screens); one TD report had no HR screen and started with live coding [S4][S9][S10][S8].
2. Technical step, two shapes. Live coding: Meta phone screen then live coding, Affirm one LeetCode-medium problem, Instacart one easy coding round, Exadel SQL and Python [S5][S6][S7][S4]. Take-home: Loblaw Digital ML assignment with a review meeting, Kinaxis two-hour coding test, Unity take-home (Montreal) [S9][S10][S11]. Each is a single review (anecdotal).
3. Depth rounds: theory, statistics, A/B testing, system design (Exadel; Loblaw review meeting) and behavioural or director interviews (some RBC reports) [S4][S9][S1]. Montreal Intact reports describe coding then a technical and behavioural interview with a data scientist and a software engineer [S13].
4. Shopify data scientist: guides say five to six rounds over four to six weeks, varying by team [S2][S3] (vendor guides). RBC: phone interviews, one-on-ones, skills tests and presentations are the most-listed stages in a 29-review Glassdoor summary [S1].
5. Round counts in reports: four at Instacart; three stages after HR at Exadel [S7][S4]. Timelines: about four weeks (one RBC Toronto 2019 report) [S1]; Glassdoor shows an average near 49 days for Meta ML engineer from 13 submissions [S5]. Rough only.
6. Data scientist versus ML engineer: a vendor guide says ML engineer prep centres on production and pipelines, data scientist prep on analysis and experimentation [S31]. Canada-specific split not found [U].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| Recruiter / hiring-manager screen | Most reports | Background, fit | [S4][S9][S10] anecdotal |
| Live coding (LeetCode-style, SQL) | Meta, Affirm, Instacart, TD, Exadel, RBC code tests | Python, SQL, algorithms | [S5][S6][S7][S8][S4][S1] anecdotal |
| Take-home | Loblaw Digital, Kinaxis, Unity | ML modelling, coding, discussed afterwards | [S9][S10][S11] anecdotal |
| Presentation | RBC reports (about one in eight stages listed) | Communication of past work | [S1] anecdotal |
| Stats, A/B, ML theory | Loblaw review, Intact, Shopify guides | Statistics, ensembles, experiment design | [S9][S13][S3] |
| System design / ML design | Exadel; Amazon applied scientist reports (US-heavy) | Design of ML systems | [S4][S34] anecdotal |
| Behavioural | RBC director round; Intact; Amazon (company-wide) | Culture, past behaviour, STAR | [S1][S13][S33] |

Anecdotal throughout; a single review is not the norm, and one source notes some candidates felt under-prepared for live coding [S5].

**Culture and communication style in interviews:**
- No source on Canadian interview etiquette or tone appeared; interview style is mostly [U].
- Amazon says its interviews use behavioural questions scored on its Leadership Principles and recommends STAR answers; that is company-wide, not Canadian [S33]. Job Bank advises practising with friends or family and bringing a resume copy and reference list [S17].
- One advice page says to be ready to explain every line of your resume with specific examples [S17] (third-party advice via summary).

**CV and application format:**
- Photo: sources agree on none for most roles [S14][S17]. Personal details such as age or marital status left off [S14][S17].
- Length: one to two pages in most guides; one says a single page under ten years' experience; a disagreement to check with the employer [S14].
- References: guides say drop "available on request"; supply when asked [S14]. Job Bank mentions bringing a reference list to interviews [S17].
- Cover letter: most guides say one page for most applications [S14].
- ATS: plain layout, no tables or text boxes; PDF versus .docx disagree, so follow the posting [S14].
- Tech: one summary says Vancouver tech values GitHub and portfolio links; weak [S16]. Tailor each application and volunteer work can be listed [S15].
- Quebec: a resume guide mentions bilingual rules and provincial differences, details not seen [S16].

**Language and location notes:**
- Outside Quebec, English is the working language in all reports [G]. No source gave an English-only statement for specific cities [U].
- Quebec / Montreal: law-firm coverage of Bill 96 (2022) says French versions of job descriptions are needed and an English requirement may need justification; I state no rule beyond that, and the current text is for the Office quebecois de la langue francaise or a Quebec lawyer to confirm [S18]. Tech leaders warned in 2022 it could hurt recruitment [S19].
- Practice: a general guide says some Montreal start-ups work mainly in English, large firms are strict [S20] (weak). Two Montreal ML postings list French and English fluency [S21]. Mix is unclear; read each advert [U].
- Toronto, Vancouver, Waterloo, Ottawa and Calgary: no language-specific interview source found [U]. Keep hubs apart: reports are mostly Toronto [S4][S5][S6][S7][S8][S9][S10], Montreal [S11][S13], Vancouver only through listings [S32].

**Work authorisation: where to check:**
- Official source: the Government of Canada "Work in Canada" page, https://www.canada.ca/work-in-canada [S35], and Immigration, Refugees and Citizenship Canada (IRCC) through it. Job Bank, https://www.jobbank.gc.ca/findajob [S17], is the official job-search service.
- Verify there: which route fits your situation, what the employer must do, current timelines, and whether the employer appears on the official non-compliant list mentioned on the Work in Canada page [S35].
- Seen in results: several archived or third-party pages were old, so rely only on current official pages [U]. This book states no rules.

**Process differences for candidates coming from India's process:**
- "Canadian experience": sources discuss it as a screening practice, not a rule. Ontario coverage says rules on advertised postings changed in 2026 [S22]; HR commentary says it may persist quietly in resume screening [S23]. Plan to show role evidence and local-format resume; verify any legal point with official Ontario pages [U].
- Expect a shorter, photo-free resume with no personal data, plus a cover letter more often than a CV-only process [S14][S17].
- Expect take-home plus review at some employers and live LeetCode-style rounds at others; both appear in the reports [S9][S10][S5][S6].
- Expect a behavioural component, with STAR at least at big employers [S33][S1].
- Expect AI-disclosure wording in some Ontario postings (employer side) [S24].
- Quebec postings may be French-first or bilingual, so check the language line [S18][S21].
- Round counts and timelines vary widely between employers [S2][S5][S7].

**How to use Books 1-7 for this market:**
- Book 1 Part 12 (NumPy/pandas/sklearn live-coding & AI-code-review rounds) for take-home and live Python [S9][S10].
- Book 3 Part 4 (window functions: ranking, top-N per group) and Book 3 Part 3 (subqueries, CTEs) for SQL screens [S1][S4].
- Book 5 Part 1 (arrays & hashing) and Part 3 (strings) for LeetCode-style coding screens [S6][S5].
- Book 1 Part 10 (A/B testing, causal inference, experimentation) and Part 13 (statistics deep dive I) for stats and A/B rounds [S9][S3].
- Book 4 Part 1 (Git, code quality, packaging, testing ML code) for take-home code quality [G].
- Book 1 Part 11 (ML system design) and Book 2 Part 12 (GenAI system design + coding) for design and GenAI roles [S4][G].
- Book 6 Part 5 (business case studies) and Part 6 (stakeholder conflicts & trade-off decisions) for presentation and behavioural rounds [S1][G].
- Book 7 Part 1 (Amazon, Meta, Microsoft, Google) and Part 4 (Booking.com, Klarna) for company examples; do not repeat their claims here.
- Book 9 Part 1 (behavioural stories) and Part 4 (scenarios) [G].

**Preparation checklist (2 weeks):**
- Days 1-2: one-to-two-page photo-free resume, a one-page tailored letter, and a project list [S14].
- Days 3-4: SQL and pandas drills: Book 3 Parts 3-4 [S1][S4].
- Days 5-6: LeetCode-style practice under time: Book 5 Parts 1 and 3 [S6][S7].
- Days 7-8: a timed take-home, with README and explained choices: Book 1 Part 12, Book 4 Part 1 [S9][S10].
- Days 9-10: stats, A/B, ML theory: Book 1 Parts 10 and 13 [S9][S13].
- Days 11-12: ML design (and GenAI design for those roles): Book 1 Part 11, Book 2 Part 12 [S4].
- Days 13-14: STAR stories, a 10-minute project presentation, and questions for the recruiter on format, language and AI policy [S1][S33][G].

**Common mistakes:**
- Treating one Glassdoor report or one Toronto employer as the Canadian norm [S1][S5].
- Preparing only LeetCode when a take-home and review meeting is possible, or the reverse [S9][S5].
- Adding a photo or personal data to the resume [S14].
- Skipping the language line on Quebec postings [S18][S21].
- Relying on blogs or recruiters for work-authorisation points rather than the official pages [S35].

**Recent changes and AI-era notes:**
- Employer side: law-firm notes say that since 1 January 2026 publicly advertised Ontario postings from larger employers must disclose AI used to screen, assess or select applicants; this is not legal advice, so check the official Ontario text [S24][S37]. Another proposal in Nova Scotia was described as not yet in force, via the same summary; unverified [U].
- Candidate side: a recruiter article cites a 2026 survey in which 44% of Canadian job seekers use AI to prepare for interviews; recruiter survey, attribution approximate [S25]. News coverage discusses employers and candidates using AI in hiring [S26]. A vendor-style article claims hidden real-time AI in video interviews; not independent research [S27].
- No Canadian data scientist or ML source on AI rules during live coding or take-homes appeared. Shopify (Toronto) is reported to allow candidates' own AI tools in pair-programming rounds, on third-party evidence only [S38].
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].
- Older evidence: several reports date 2019-2022 [S1][S5].

**Sources:**
- S1: https://www.glassdoor.ca/Interview/RBC-Interview-E3358-RVW99495226.htm . Supports: RBC (Toronto) data scientist stages as summarised across several RBC Glassdoor results (phone 30%, one-on-one 17%, skills test 15%, presentation 13%, from 29 reviews; a code-based first round with two SQL questions; HackerRank test and director behavioural interview in some reports); also https://www.glassdoor.ca/Interview/RBC-Interview-E3358-RVW92581760.htm and https://fr.glassdoor.ch/Entretien/RBC-Entretien-E3358-RVW30382928.htm; attribution approximate, anecdotal. Seen 2026-10-31. Snippet only.
- S2: https://prepfully.com/interview-guides/shopify-data-scientist . Supports: Shopify (Toronto) data scientist guide: 4-6 weeks, about one week between stages, 5-6 rounds, varies by team and level; vendor guide. Seen 2026-10-31. Snippet only.
- S3: https://interviewquery.com/interview-guides/shopify-data-scientist . Supports: Shopify data scientist guide describing about five rounds with fairly standard topics; vendor guide (also https://static.glassdoor.com.br/Interview/Shopify-Interview-E675933-RVW65138660.htm, one Toronto report, October 2025, no offer, anecdotal). Seen 2026-10-31. Snippet only.
- S4: https://www.glassdoor.ca/Interview/Exadel-Interview-E242799-RVW104123281.htm . Supports: Exadel (Toronto): HR call, then live coding (SQL and LeetCode-style Python), theory, system design, manager interview; one report, anecdotal. Seen 2026-10-31. Snippet only.
- S5: https://www.glassdoor.ca/Interview/Meta-Interview-E40772-RVW82854381.htm . Supports: Meta (Toronto) phone screen then live coding (one 2022 report); Glassdoor ML engineer page average of 49 days from interview to hire from 13 submissions (via summary). Anecdotal. Seen 2026-10-31. Snippet only.
- S6: https://www.jointaro.com/interviews/companies/affirm/experiences/machine-learning-engineer-toronto-on-february-29-2024-no-offer-neutral-df2938aa/ . Supports: Affirm Toronto ML engineer (2024): one LeetCode-medium string problem (anecdotal). Seen 2026-10-31. Snippet only.
- S7: https://www.jointaro.com/interviews/companies/instacart/experiences/machine-learning-engineer-toronto-on-february-1-2025-no-offer-positive-4cff4ed0/ . Supports: Instacart Toronto ML engineer (2025): four rounds, one easy-level coding (anecdotal). Seen 2026-10-31. Snippet only.
- S8: https://www.glassdoor.ie/Interview/TD-Interview-E3767-RVW97129130.htm . Supports: TD (Toronto): first round live coding, second in person, no HR screen in that report (anecdotal). Seen 2026-10-31. Snippet only.
- S9: https://static.glassdoor.ca/Interview/Loblaw-Digital-Interview-E1263777-RVW73038410.htm . Supports: Loblaw Digital (Toronto): hiring manager screen, take-home ML assignment, review meeting on ML theory, statistics, A/B testing, Python, SQL, OOP; no live coding in that report (anecdotal). Seen 2026-10-31. Snippet only.
- S10: https://fr.glassdoor.ca/Entretien/Kinaxis-Entretien-E13770-RVW56789640.htm . Supports: Kinaxis (Toronto): 30-minute hiring manager interview then a 2-hour take-home coding test (anecdotal, one report). Seen 2026-10-31. Snippet only.
- S11: https://www.glassdoor.es/Entrevista/Unity-Entrevista-E455854-RVW20038093.htm . Supports: Unity (Montreal office per one review): take-home, then a technical round on past experience (anecdotal). Seen 2026-10-31. Snippet only.
- S12: https://www.jointaro.com/interviews/companies/stripe/experiences/machine-learning-engineer-toronto-on-september-19-2024-no-offer-positive-95d71648/ . Supports: Stripe Toronto ML engineer report (2024) described as very selective; tiny sample (also a June 2023 report). Seen 2026-10-31. Snippet only.
- S13: https://static.glassdoor.com.br/Interview/Intact-Interview-E329903-RVW35108956.htm . Supports: Intact (Montreal) data science reports as summarised: coding round then a technical and behavioural interview; one hour with a data scientist and a software engineer; a question on ensembling; anecdotal. Seen 2026-10-31. Snippet only.
- S14: https://resumegenius.com/blog/resume-help/canadian-resume . Supports: Canadian resume conventions pooled in a search summary (no photo, one to two pages, no personal details such as age or marital status, drop "references available", cover letter for most applications, ATS-friendly layout, PDF versus .docx disagreement); also https://employmenthero.com/en-ca/blog/canadian-resume-format/ and https://enhancv.com/blog/canadian-resume-format; commercial blogs. Seen 2026-10-31. Snippet only.
- S15: https://welcomeaide.com/en/blog/canadian-resume-format-guide-newcomers . Supports: newcomer-focused resume guide; tailoring and listing volunteer work; commercial. Seen 2026-10-31. Snippet only.
- S16: https://resumegeni.com/blog/how-to-write-resume-canada . Supports: title only: Canadian resume guide covering bilingual rules and provincial differences; one summary also credits a guide with noting that Vancouver tech values GitHub and portfolio links (mapping approximate); commercial. Seen 2026-10-31. Snippet only.
- S17: https://www.jobbank.gc.ca/findajob . Supports: official Government of Canada job-seeker resources page; Job Bank interview tips include practising, bringing a resume copy and a reference list; Resume Builder needs an account (via summary of Job Bank pages, also https://www.bc.jobbank.gc.ca/hiring/newcomers). Seen 2026-10-31. Snippet only.
- S18: https://www.osler.com/en/resources/regulations/2022/bill-96-understanding-quebec-s-french-language-law . Supports: law-firm discussion of Quebec's Bill 96 and job postings (French version comparable to other languages; justification for requiring English); 2022, not legal advice here. Seen 2026-10-31. Snippet only.
- S19: https://betakit.com/quebecs-new-french-language-bill-prompts-letter-of-concern-from-tech-business-leaders/ . Supports: 2022 letter of concern from Quebec tech leaders about recruitment (also https://www.cbc.ca/lite/story/1.6486985). Seen 2026-10-31. Snippet only.
- S20: https://citiesinsider.com/country/canada/montreal/guides/montreal-employment/ko . Supports: general guide claiming some Montreal start-ups and tech firms operate mainly in English while large firms are strictly compliant; not a legal source. Seen 2026-10-31. Snippet only.
- S21: https://careerbeacon.com/fr/emplois-12/1960150/hr-project-partners-inc/bilingual-specialist-machine-learning-developer . Supports: one Montreal ML developer posting listing French and English fluency; one posting only (a second posting was also seen on https://www.selbyjennings.com/en-jp/job/machine-learning-engineer-pr540410_1743777976). Seen 2026-10-31. Snippet only.
- S22: https://moving2canada.com/news-and-features/features/work/ontario-job-posting-law-bans-canadian-work-experience/ . Supports: coverage that Ontario changed rules on "Canadian work experience" in publicly advertised postings, reported as in force from 1 January 2026 for larger employers (via summary; also https://silaws.com/2026/06/18/ontario-canadian-experience-job-ban-2026-en/). Not a legal statement here. Seen 2026-10-31. Snippet only.
- S23: https://www.hrreporter.com/news/hr-news/end-call-for-canadian-experience-editors-notes/315027 . Supports: older HR trade commentary that "Canadian experience" is rarely requested bluntly but may persist in resume screening (via summary; commentary). Seen 2026-10-31. Snippet only.
- S24: https://www.osler.com/en/insights/blogs/employment-and-labour-law-blog/ai-in-hiring-ontario-employers-grappling-with-new-job-posting-disclosure-requirement/ . Supports: law-firm blog on an Ontario requirement for postings to disclose AI use in screening; employer-side only (via summary). Seen 2026-10-31. Snippet only.
- S25: https://www.morganmckinley.com/article/5-ways-ai-in-recruitment-reshaping-hiring-process-in-canada . Supports: recruiter article on AI in Canadian hiring; a figure of 44% of Canadian job seekers using AI to prepare for interviews comes from a search summary of a 2026 survey and may sit on a different page (attribution approximate; recruiter survey). Seen 2026-10-31. Snippet only.
- S26: https://globalnews.ca/news/12048714/employers-job-seekers-ai-hiring-process/ . Supports: title level: news coverage of employers and job seekers using AI in hiring (also https://www.theglobeandmail.com/business/article-ai-is-changing-hiring-candidates-are-adapting). Seen 2026-10-31. Snippet only.
- S27: https://learnformula.com/latest-intelligence/the-invisible-teleprompter-how-canadian-hr-must-adapt-as-job-candidates-weaponize-real-time-ai-in-virtual-interviews . Supports: vendor-style article on candidates using hidden real-time AI in video interviews; not independent research. Seen 2026-10-31. Snippet only.
- S28: https://www.cbre.com/insights/articles/3-takeaways-from-cbres-latest-scoring-tech-talent-report . Supports: CBRE 2026 tech talent ranking with Toronto 3rd, Vancouver 9th, Montreal 11th, Ottawa 14th, Calgary 15th, Waterloo Region 10th; 60 per cent of Canadian AI jobs in Toronto, Montreal and Vancouver (via summary of CBRE and press coverage, also https://www.ctvnews.ca/kitchener/article/waterloo-region-lands-in-north-american-tech-top-10-cbre-report/). Seen 2026-10-31. Snippet only.
- S29: https://www.comptia.org/en/blog/canadastechworkforce/ . Supports: industry report on Canada's tech workforce: modest growth, AI-skill postings counted, Ontario about half of tech workforce (via summary; methodology unchecked). Seen 2026-10-31. Snippet only.
- S30: https://jobrise.io/en/blog/entry-level-data-ai-jobs-in-canada-how-to-get-hired-in-2026/ . Supports: one-day snapshot (14 October 2026) with very few entry-level titles among a small count of open Data and AI jobs; vendor snapshot, weak. Also https://moving2canada.com/?p=96841 for a view that AI and ML roles are usually mid-to-senior. Seen 2026-10-31. Snippet only.
- S31: https://jobrise.io/pt/blog/canada-machine-learning-engineer-application-guide-2026/ . Supports: Portuguese-language vendor guide distinguishing ML engineer (production, pipelines, deployment) from data scientist (analysis, experimentation); generic. Seen 2026-10-31. Snippet only.
- S32: https://welcomeaide.com/en/blog/data-analysts-data-scientists-career-guide-canada-2026 . Supports: guide naming Toronto, Vancouver, Montreal, Ottawa, Calgary and Waterloo as hubs, Calgary, Edmonton, Ottawa and Halifax as emerging, and Amazon among large Vancouver offices; commercial. Seen 2026-10-31. Snippet only.
- S33: https://www.aboutamazon.com/md/news/workplace/amazon-interview-best-tips . Supports: Amazon recruiting blog: behavioural questions scored against Leadership Principles, STAR advice (not Canada-specific; see Book 7 Part 1 Amazon). Seen 2026-10-31. Snippet only.
- S34: https://www.glassdoor.ca/Interview/Amazon-Interview-E6036-RVW74248457.htm . Supports: an applied scientist report in a summary: ML fundamentals, applied research problems, STAR behavioural; mostly US reports, not Canada-specific (anecdotal). Seen 2026-10-31. Snippet only.
- S35: https://www.canada.ca/work-in-canada . Supports: official Government of Canada "Work in Canada" landing page, including a check for employers listed as non-compliant (via summary; named, not summarised further). Seen 2026-10-31. Snippet only.
- S36: https://thelogic.co/news/canada-tech-jobs-hiring-layoffs/ . Supports: 2026 Canadian tech job market. Seen 2026-12-24. Snippet only.
- S37: https://www.littler.com/news-analysis/asap/canada-new-ontario-job-posting-requirements-force-january-1-2026 . Supports: Ontario posting requirements in force 1 January 2026 (law firm). Seen 2026-12-24. Snippet only.
- S38: https://newsletter.pragmaticengineer.com/p/how-ai-is-changing-software-engineering . Supports: Shopify does not ban AI tools in its interview process (newsletter, secondary). Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Medium for resume conventions (many pages agree) and for the broad shapes of live coding versus take-home [S14][S9][S5].
- Low for round counts and timelines, single reviews [S1][S5][S7].
- Montreal, Vancouver, Waterloo, Ottawa and Calgary interview processes: Thin or not found [U].
- Not found: Borealis AI, Mila, Vector, Cohere; hiring season; interview etiquette [U].
- Verify with the recruiter: rounds, take-home length, language of interview (especially Quebec), AI policy. Verify on official pages: authorisation [S35][S17], and any Ontario or Quebec rule.

