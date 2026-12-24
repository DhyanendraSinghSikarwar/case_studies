# Book 8 — Part 1: Europe (Sweden, Germany, Netherlands, Ireland, United Kingdom, Switzerland)

**Topic:** How hiring for data science, ML engineer, applied scientist and GenAI roles tends to run in six European markets, how the process differs from the Indian process, and how to use Books 1-7 to prepare, built from live search research with an evidence tag on every claim.

**Target:** 6 region profiles  |  **Actual:** 6 (Sweden, Germany, Netherlands, Ireland, United Kingdom, Switzerland)  |  **Date:** 2026-10-31, reviewed 2026-12-24  |  **Status:** Complete (profiles merged, checked, reviewed)

**Scope note:** each profile covers the market snapshot, hiring process norms, round formats, culture and communication style, CV and application format, language and location notes, where to check work authorisation, process differences for candidates coming from India's process, how to use Books 1-7, a 2-week checklist, common mistakes, recent and AI-era changes, sources and what to verify. Pay is out of scope in this book. Work authorisation sections only name the official authority to consult and what to verify there: nothing in this book states a visa, work-permit, immigration, tax or employment-law rule, threshold, fee or timeline. Comparisons with India are about process (formats, conventions, paperwork, timing), never about people or national characteristics.

**How to read the evidence tags:** `[S1]`, `[S2]`... point to the numbered sources at the end of the same profile; `[G]` is a general pattern, not specific to the country; `[U]` is unverified or weakly sourced and should be checked. "Anecdotal" means a single candidate report, which is never the norm.

**Evidence limits:** WebFetch does not work in this environment, so no page was opened; every source is a WebSearch result snippet or summary. Evidence levels: Netherlands Medium; Germany Medium for CV and language conventions and Thin for interview rounds; United Kingdom Medium-Thin; Ireland Thin to Medium; Sweden Thin; Switzerland Thin. No country has an official or country-wide description of data and ML interview stages in the results; stage detail comes from small, often old, employer-specific candidate reports (many for software or other roles), prep guides and expat or recruiter guides, which disagree on photo and references conventions. AI-in-hiring figures in several profiles come from recruiter or vendor surveys and are labelled weak. Several Glassdoor details come from search summaries of more than one page, so some source lines say the page-to-detail match is approximate. Confirm everything on the employer's own pages and the official sources named in each profile. See `scratch/B8P01_R*/sources.md` and `review_notes/Book8_Part01_review.md`.

---

## Comparison at a glance (process features only, only what the profiles support; read each profile for tags and caveats)

| Region | Evidence | Stages as reported | Take-home or case | CV and application conventions (sources partly disagree) | Official place to check work authorisation |
|---|---|---|---|---|---|
| Sweden (R1) | Thin | HR call, a technical step, hiring-manager or team interviews | Online screen in one anecdote; a take-home presentation reported for one fintech | Short CV (about two pages in one guide); cover letter half to one A4 page; photo advice conflicts | Arbetsformedlingen and EURES pages named; Migrationsverket named without a link |
| Germany (R2) | Medium for CV, Thin for rounds | First screen with HR or hiring manager, technical stage, further interviews | Take-home plus discussion reported in several anecdotes (one with two weeks' time) | Tabular reverse-chronological Lebenslauf up to two A4 pages, cover letter, supporting certificates; photo advice conflicts | Make it in Germany portal named |
| Netherlands (R3) | Medium | Recruiter or HR screen, technical check (live coding or take-home), case or take-home presented, team round | Take-home called very common in one guide | One to two pages, reverse-chronological; photo and references advice differs | government.nl and the IND named |
| Ireland (R4) | Thin to Medium | Recruiter chat, technical screen, loop of about four rounds in Dublin reports | No take-home evidence found | Two pages at most, photo advised against, cover letter views differ | gov.ie employment permits page and the Workplace Relations Commission page named |
| United Kingdom (R5) | Medium-Thin | Recruiter or HR screen, take-home or case, technical interview, final stages | Take-home or case common in employer-specific reports | Two A4 pages, leave photo off, references and cover letter views differ | GOV.UK Skilled Worker pages named |
| Switzerland (R6) | Thin | Guides say 3 to 4 rounds, or 2 to 3 mid-level and 3 to 5 senior; case study or technical test often | Case study or technical test in guides | About two pages; photo expectations depend on language region and employer | SEM and Job-Room named |

Patterns across several of these profiles, each supported where tagged in the profiles: a recruiter screen followed by a technical step is the common start; take-home or case-with-presentation shows up in the Netherlands, Germany, the UK and at some Swedish employers; CV length is about two pages almost everywhere; photo and reference conventions differ by country and by source, so check the employer; competency-style behavioural questions are common in Ireland and the UK [G]. Treat these as things to prepare for, not as a promised process.

---

### R1 Sweden (Europe)

**Evidence level:** Thin. No Sweden-specific guide to data scientist or ML engineer rounds appeared; the process picture rests on a search summary of a few Glassdoor reviews (some dated 2016-2021) for Ericsson, Spotify, ICA, Klarna and Scania, plus one commercial guide [S1][S2]. CV, language and job-seeker material is better sourced, including university and public-body pages [S4][S5][S8]. Snippets only; no page was opened.

**Market snapshot for data and ML roles (as reported):**
- Employer types named in results: scale-ups (Spotify, Klarna), a large enterprise (Ericsson), manufacturing and retail (Scania, H&M, ICA) from candidate reviews [S1][S10]. Listings also show start-ups such as Lovable hiring data scientist and AI engineer roles in Stockholm [S11].
- Hubs named: Stockholm, Gothenburg and Malmo in a 2026 career blog; Gothenburg coverage was thinner in listings [S10][S11].
- Ericsson announced a proposed cut of about 1,600 jobs in Sweden in January 2026 [S18]; check that openings are live.
- Job counts change daily; treat listings as a snapshot [S11]. Hiring season: not found in sources.
- Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. HR or recruiter call first (Ericsson, ICA reviews) [S1].
2. A technical step. Reported forms: an online screen with easy coding, SQL queries and ML multiple-choice questions (one Ericsson review, anecdotal) [S1]; a credit-scoring or default-prediction exercise (one Klarna review, anecdotal) [S1]; a take-home presentation at Klarna per an ML engineer guide [S3].
3. Hiring-manager or team interviews; one Ericsson reviewer describes a non-technical interview with the head of the data science team [S1].
4. Round counts reported: three interviews (Ericsson, ICA) and four rounds (Spotify), each from a single review (anecdotal) [S1]. Spotify detail is in Book 7 Part 4 (Spotify profile).
5. Timeline: one commercial guide says two to four months from application to offer and that teams are involved in decisions [S2]; Glassdoor reviews for Ericsson and Klarna say about four weeks [S1]. The two disagree; treat both as rough.

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| HR / recruiter call | Appears in several reviews | Background, motivation, fit | [S1] anecdotal |
| Online technical screen | One Ericsson review | Easy coding, SQL, ML multiple choice | [S1] anecdotal |
| Take-home or case exercise | Klarna reports (exercise, presentation) | Prediction task, communication of approach | [S1][S3] anecdotal |
| Live coding / ML interview | Not found as Sweden-specific; common elsewhere | Python, ML fundamentals | [G] |
| Product metrics case | One Spotify review mentions metrics scenarios | Product reasoning | [S1] anecdotal |
| Team / hiring manager interview | Several reviews | Experience, team fit | [S1][S2] |
| System design | Not found in sources | n/a | [U] |

**Culture and communication style in interviews:**
- Workplaces are described in general guides as egalitarian, with first-name address and listening to junior views; punctuality is stressed [S12]. These are consultancy-blog descriptions, not interview studies.
- One summary found no source describing Swedish interview formats or questions in detail; interview style is therefore mostly [U] [S12].
- Scania reviews mention being asked about your background and why you work in Sweden (anecdotal, one review) [S1].
- Notes on "lagom" and "fika" in guides are opinion, not documented interview rules [S12].

**CV and application format:**
- CV: short; one guide says typically two pages with a summary, experience, education and skills [S4][S6]. Unverified whether this applies to data roles [U].
- Cover letter (personligt brev): usually half to one A4 page, specific to the role and company, not a repeat of the CV [S4][S5].
- Photo: sources conflict. Optional per a university page and Oresunddirekt; one guide says a photo is the norm [S4][S5][S6]. Leave out unless asked [G].
- Tailor each application; do not rely on machine translation for a Swedish-language letter [S5].
- References and date of birth conventions: not found in sources [U]. Older guide: [S7] (2018, dated).

**Language and location notes:**
- English is reported as the working language in most Stockholm and Gothenburg tech teams, per a commercial guide [S15]. Swedish is expected in smaller local firms, customer-facing roles and the public sector [S16].
- Postings are mixed: some list "Swedish, English", others only English [S15]. A 2011 article argues Swedish requirements in IT were overstated; it is old [S17].
- Colleagues may chat in Swedish socially even where work is in English [S16].
- If you do not speak Swedish, apply in English [S5].

**Work authorisation: where to check:**
- Official body to consult: Migrationsverket (Swedish Migration Agency); no URL for it appeared in the results, so find it through the Swedish government's official pages [U]. One guide itself points to it [S4].
- Public Employment Service (Arbetsformedlingen) English pages: https://arbetsformedlingen.se/other-languages/english-engelska/welcome-to-sweden [S8]. EURES Sweden page: https://eures.europa.eu/living-and-working/living-and-working-conditions/living-and-working-conditions-sweden_en [S9].
- Verify: which route applies to you, what the employer must do, and expected timelines, directly on official pages. This book states no rules [G].

**Process differences for candidates coming from India's process:**
- Expect an optional personal letter and a short CV rather than a long one [S4][S5].
- Expect several rounds with team involvement and no single campus-style test [S2][G].
- Expect English to be usable in most tech interviews, but check the job ad's language line [S15][S16].
- A take-home with a presentation may appear at some employers [S3] (anecdotal).
- Total timeline reports vary widely, so plan for weeks to months [S1][S2].
- Interview style details beyond this: not found [U].

**How to use Books 1-7 for this market:**
- Book 3 Part 4 (window functions: ranking, top-N per group) and Part 6 (date/time: retention, cohorts) for SQL screens [S1].
- Book 1 Part 3 (classification metrics, imbalance, calibration, thresholding) for default-prediction style exercises [S1].
- Book 1 Part 10 (A/B testing, causal inference, experimentation) and Book 6 Part 1 (product metrics and metric drops) for product-metrics cases [S1].
- Book 1 Part 12 (NumPy/pandas/sklearn live-coding) and Book 5 Part 1 (arrays and hashing) for coding screens [G].
- Book 7 Part 4 (Spotify) for a company example; do not repeat its claims here.
- Book 9 Part 1 (behavioural stories) and Part 4 (scenarios) [G].

**Preparation checklist (2 weeks):**
- Days 1-2: write a short CV and a half-page tailored letter [S4][S5].
- Days 3-4: SQL and pandas basics: Book 3 Parts 3-6 [S1].
- Days 5-6: ML metrics and a mini end-to-end prediction exercise: Book 1 Parts 2-4 [S1].
- Days 7-8: Prepare a 10-minute presentation of one project, as take-homes may need it [S3].
- Days 9-10: Stats and A/B: Book 1 Parts 10, 13 [S1].
- Days 11-12: Coding in a plain editor: Book 5 Parts 1-2 [G].
- Days 13-14: Mock team interview; ask the recruiter about format and language [G].

**Common mistakes:**
- Treating a single Glassdoor review as the process [S1].
- Sending a long CV or a generic letter [S4][S5].
- Assuming Swedish is not needed anywhere, or that it is needed everywhere [S15][S16].
- Skipping official checks on authorisation [G].

**Recent changes and AI-era notes:**
- 2026: a Stockholm start-up, Fika Jobs, reported funding for an AI video-interview platform with roughly ten-minute AI interviews; launch still ahead, so early evidence [S13].
- A 2025 qualitative study of nine Swedish recruiters found AI mostly used in early recruitment stages (student paper, small sample) [S14].
- No evidence found on candidate use of AI during Swedish interviews, or Sweden-specific rules on AI in hiring [U].
- EU AI Act duties for high-risk AI, which covers recruitment tools, were postponed to 2 December 2027 (agreed and approved in mid-2026) [S19][S20]; this concerns employers' tools, not your own AI use.
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://www.glassdoor.co.uk/Interview/Ericsson-Interview-E3472-RVW75169886.htm . Supports: Ericsson, Spotify, ICA, Klarna and Scania review summary (HR then technical then team; online screen; credit-scoring exercise; 3-4 rounds; about four weeks); the summary pooled several Glassdoor results (also https://www.glassdoor.co.nz/Interview/Klarna-Interview-E389854-RVW11329968.htm), so attribution is approximate; some reviews date 2016-2021. Seen 2026-10-31. Snippet only.
- S2: https://jobrise.io/en/blog/sweden-data-scientist-application-guide-2026/ . Supports: two to four months estimate, multiple rounds, team involvement; commercial and generic. Seen 2026-10-31. Snippet only.
- S3: https://www.interviewquery.com/interview-guides/klarna-ml-engineer . Supports: Klarna ML engineer guide mentioning a take-home presentation (via search summary). Seen 2026-10-31. Snippet only.
- S4: https://www.oresunddirekt.dk/en/find-a-job-in-sweden/how-to-look-for-a-job-in-sweden/how-to-write-an-application-for-a-job-in-sweden/ . Supports: cover letter half to one A4 page, photo common but not required, short profile on CV. Seen 2026-10-31. Snippet only.
- S5: https://oru.se/english/career/finding-a-job-in-sweden/writing-a-cover-letter . Supports: photo optional, one A4 letter, use English if no Swedish, tailor, avoid machine translation. Seen 2026-10-31. Snippet only.
- S6: https://www.visualcv.com/international/sweden-resume . Supports: contrary view that photo is the norm; typical two pages. Commercial. Seen 2026-10-31. Snippet only.
- S7: https://www.thelocal.se/20180129/how-to-write-perfect-swedish-cv-resume-cover-letter-job-application . Supports: existence of a 2018 CV guide; snippet gave no content. Seen 2026-10-31. Snippet only.
- S8: https://arbetsformedlingen.se/other-languages/english-engelska/welcome-to-sweden . Supports: English section of the Public Employment Service. Seen 2026-10-31. Snippet only.
- S9: https://eures.europa.eu/living-and-working/living-and-working-conditions/living-and-working-conditions-sweden_en . Supports: EURES "How to find a job" page for Sweden (job bank Platsbanken and interview advice named in the search summary). Seen 2026-10-31. Snippet only.
- S10: https://nucamp.co/blog/coding-bootcamp-sweden-swe-top-10-tech-companies-to-work-for-in-sweden-in-2025 . Supports: 2026 career blog on employer types and Stockholm, Gothenburg, Malmo hubs; commercial. Seen 2026-10-31. Snippet only.
- S11: https://inferencejobs.com/jobs/locations/gothenburg-o-sweden/data-science . Supports: job-board listings (Gothenburg thinner; Lovable roles via aggregator summary). Seen 2026-10-31. Snippet only.
- S12: https://hellopebl.com/resources/blog/business-etiquette-in-sweden/ . Supports: punctuality, egalitarian workplace descriptions; blog. Seen 2026-10-31. Snippet only.
- S13: https://mugglehead.com/swedish-startup-fika-raises-us4m-for-ai-job-interview-platform/ . Supports: Fika Jobs AI interview platform report. Seen 2026-10-31. Snippet only.
- S14: https://lup.lub.lu.se/student-papers/record/9219088 . Supports: student paper on recruiters and AI (nine recruiters, via summary; attribution approximate). Seen 2026-10-31. Snippet only.
- S15: https://jobrise.io/en/blog/sweden-software-engineer-application-guide-2026/ . Supports: English as working language in most Stockholm and Gothenburg tech teams; mixed job-ad language lines; commercial. Seen 2026-10-31. Snippet only.
- S16: https://www.expat.com/en/guide/europe/sweden/21141-stockholm-s-labour-market.html . Supports: English common in multinationals and tech; Swedish expected in smaller firms and customer-facing roles. Seen 2026-10-31. Snippet only.
- S17: https://techsverige.se/en/2011/11/ar-it-branschens-krav-pa-svenskakunskaper-overdrivna/ . Supports: 2011 opinion that IT Swedish requirements were overstated; old. Seen 2026-10-31. Snippet only.
- S18: https://www.ericsson.com/en/press-releases/2026/1/ericsson-announces-proposed-headcount-reduction-in-sweden . Supports: January 2026 proposed headcount cut in Sweden. Seen 2026-12-24. Snippet only.
- S19: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai . Supports: European Parliament page on the Digital Omnibus on AI. Seen 2026-12-24. Snippet only.
- S20: https://www.orrick.com/fr-FR/Insights/2026/05/EUs-Digital-Omnibus-on-AI-7-Key-Changes-You-Need-to-Know . Supports: law-firm summary of the new high-risk dates. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Low-to-medium: CV, language and job-seeker pages are reasonably sourced; the interview process is only a few anecdotes [S1][S2].
- Not found: system-design rounds, references, hiring season, AI-use rules in interviews [U].
- Verify with the recruiter: rounds, language, take-home scope, AI policy; and authorisation on official pages [G].

### R2 Germany (Europe)

**Evidence level:** Medium-Thin (rated Medium for CV and language conventions, Thin for interview rounds). CV format and the official job portal are well covered by many pages [S4][S5][S8]. Interview-process evidence is a handful of anonymous Glassdoor-type reports (Sixt, Allianz, Zalando, Delivery Hero, Wolt, Celonis, eBay, HelloFresh, PwC) from single candidates, plus commercial guides [S1][S2][S3]. No German-specific official guidance on data or ML interview rounds appeared. Snippets only; no page was opened.

**Market snapshot for data and ML roles (as reported):**
- Employer types in results: e-commerce and delivery platforms (Zalando, Delivery Hero, HelloFresh), mobility and auto (Sixt, BMW), insurance (Allianz, Munich Re), software and analytics (Celonis, SAP appears in Book 7 Part 4), consulting (PwC, Machine Learning Reply), media and retail data firms [S1][S2][S3]. Company-specific claims for Zalando, Delivery Hero and SAP are in Book 7 Part 4 and are not repeated here.
- Hubs: Berlin has the largest pool of English-only tech openings, Munich and Hamburg behind it, per a 2026 article and guides; a May 2026 Berlin analysis cited about one in five open tech roles with no German requirement [S6][S7]. No data-science-specific city breakdown was found [S7].
- The market is softer: Bitkom (September 2026) counted about 79,000 unfilled IT posts against 149,000 in 2023 [S13].
- Hiring season: not found in sources [U]. Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. First screen with HR or a hiring manager; Machine Learning Reply (Berlin) reported about 30 minutes with a data scientist and a business unit manager (anecdotal) [S1].
2. Technical stage. Forms reported: take-home assignment with code submission, then a discussion and one live Python question (Celonis working-student report, 2022, anecdotal) [S2]; a take-home described as two weeks' time within a three-round process (eBay Berlin, 2024, anecdotal) [S2]; a take-home done in a day or two (HelloFresh junior role, anecdotal) [S2]; a one-day practical case presented in the evening, then technical questions on the methods (PwC, anecdotal) [S9].
3. Hiring manager, product manager and team rounds: Wolt Berlin senior data scientist report lists HR, hiring manager, product manager, data science team (2024, anecdotal) [S1].
4. Round counts reported: two (Allianz Munich case study), three (Sixt Munich), five over two months (Zalando Berlin 2024, called poorly coordinated), all single reviews [S1].
5. Timelines reported: about six weeks (Delivery Hero 2025), seven weeks (Sixt Berlin), two months (Zalando); each is one review [S1]. A German ML guide says take-home deadlines of three to seven days are typical [S3] (commercial).
6. Sequence summary in one guide: first conversation, technical round, sometimes coding test or take-home, then team conversation [S3].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| HR / manager screen | In most reports | Fit, motivation, background | [S1][S3] anecdotal |
| Take-home assignment | Reported by several employers; one guide says common at product companies | Code quality, approach; reviewed in a follow-up | [S2][S3] anecdotal |
| Case study with presentation | PwC and Allianz reports | Problem framing, methods, communication | [S1][S9] anecdotal |
| Live coding | One Celonis report (one Python question) | Python basics | [S2] anecdotal |
| Past-project and tools questions | Allianz report | Experience, tools | [S1] anecdotal |
| Panel or group interview | One Allright report summary | Not detailed | [S1] anecdotal |
| System design | Not found in sources | n/a | [U] |
| Behavioural | Not found as a distinct round | n/a | [U] |

**Culture and communication style in interviews:**
- Guides say to address interviewers formally (Sie, titles with surnames) until invited to switch, and to arrive on time; margins vary by source [S10]. These are career-advice and language-school blogs.
- One German-language guide advises preparing three main projects with problem, your role, method and result, because interviewers want to see what you built rather than certificates [S9] (commercial).
- A case-study guide says the main success factor is clear communication [S9].
- Generalisations about national style in blogs were discarded; only etiquette points repeated across several pages are kept [S10].

**CV and application format:**
- Tabular, reverse-chronological Lebenslauf, dates in one column, up to two A4 pages per sources [S4][S5].
- Package described as Lebenslauf, Anschreiben (one-page cover letter to a named contact) and supporting certificates and references [S4]. One marketing source claims a missing cover letter is routinely rejected, except at very international tech employers; treat as weak [S4] [U].
- Photo: sources conflict. One says expected, another says English-first Berlin scale-ups and tech firms often skip it [S4][S5]. Check the employer's norm [G].
- References and Arbeitszeugnis: sources describe them as part of the package and say a reference letter from a past employer can stand in for candidates who never worked in Germany; the legal side is not covered here [S4].
- For tech roles, one source says a GitHub link is not an optional extra; CEFR-rated language skills are recommended [S4][S5] (commercial).

**Language and location notes:**
- Many tech roles in Berlin do not require German; the share is lower elsewhere and varies by sector [S6][S7]. Job boards list English-speaking data scientist roles in Berlin and Munich [S7].
- The official federal portal says its search works best with German job titles; most postings on the Federal Employment Agency board are in German [S8].
- Interviews in German need formal-register practice per language-school guides [S10].
- Cities named: Berlin, Munich, Hamburg [S7].

**Work authorisation: where to check:**
- Official portal: Make it in Germany, https://www.make-it-in-germany.com/en/making-it/job-listings/ [S8]. It states that its job listings come from the Federal Employment Agency and that its branding is misused by fraudulent providers [S8].
- Also named in results: the Federal Employment Agency (Bundesagentur fur Arbeit) and ZAV for international recruitment; a hotline and email for advice [S8].
- Verify on official pages: the route that fits your situation, what your employer must provide, and processing timelines. This book states no rules and no figures [G].

**Process differences for candidates coming from India's process:**
- Expect a tabular CV, a separate cover letter and supporting documents in many applications, more paperwork than a one-page CV [S4][S5].
- Expect take-home assignments with a follow-up review at some employers, with deadlines that can span days to weeks [S2][S3].
- Expect a case presentation in some processes (consulting-type firms) [S9].
- Expect formal address and punctuality to be stressed in guides [S10].
- Expect job postings on the official board mostly in German even where roles are English-friendly elsewhere [S8][S6].
- Round counts and durations differ widely between employers [S1].

**How to use Books 1-7 for this market:**
- Book 6 Part 5 (business case studies: pricing, churn, fraud, supply chain) and Part 10 ("design a solution end-to-end" open scenarios) for case and take-home presentations [S9].
- Book 1 Part 12 (NumPy/pandas/sklearn live-coding and AI-code-review rounds) for take-home code and live Python [S2].
- Book 4 Part 1 (Git, code quality, packaging, testing ML code) for take-home code-quality expectations [S2].
- Book 3 Parts 3-6 (subqueries and CTEs; window functions; date/time) for data screens [G].
- Book 1 Part 11 (ML system design) for ML engineer roles [G].
- Book 7 Part 4 (Zalando, Delivery Hero, SAP) for company examples; do not repeat their claims here.
- Book 9 Part 2 (communication) and Part 5 (playbooks) [G].

**Preparation checklist (2 weeks):**
- Days 1-2: build a tabular CV, a one-page cover letter and a document set [S4].
- Days 3-4: Practise a time-boxed take-home from data to clean repository: Book 4 Part 1, Book 1 Part 12 [S2].
- Days 5-6: Rehearse a 15-minute case presentation: Book 6 Parts 5 and 10 [S9].
- Days 7-8: Prepare three project stories (problem, your role, method, result) [S9].
- Days 9-10: SQL and statistics refresh: Book 3 Parts 3-6, Book 1 Parts 10 and 13 [G].
- Days 11-12: ML fundamentals and system design: Book 1 Parts 3, 4, 11 [G].
- Days 13-14: Mock panel with formal address; check job-ad language line and ask recruiter about take-home length [S3][S10].

**Common mistakes:**
- Treating one review as the standard process [S1].
- Submitting a take-home as a notebook with no explanation or tests; reviewers discuss it afterwards [S2] (inferred) [U].
- Skipping the cover letter or document set without checking the employer's norm [S4].
- Assuming roles are English-only, or German-only [S6][S7].
- Arriving late or using first names unprompted [S10].

**Recent changes and AI-era notes:**
- A 2026 law-firm guide discusses AI in German recruiting in terms of GDPR, the EU AI Act and works council involvement; it is a law firm's summary and should be checked against primary sources [S11] [U].
- German university career workshops teach using AI for applications and interviews while staying authentic [S12].
- No German 2025-2026 survey on recruiter or candidate AI use in interviews was found; a US figure on ChatGPT use is not German evidence and is not used [U].
- Older: 2018 and 2020 pilots of recruiting robots and chatbots appeared; not relied on [U].
- EU AI Act duties for high-risk AI, which covers recruitment tools, were postponed to 2 December 2027 (agreed and approved in mid-2026) [S14][S15]; this concerns employers' tools, not your own AI use.
- Changes at large Berlin and Walldorf employers in 2026 (an Uber takeover offer for Delivery Hero, reported cuts at SAP, restructuring at Zalando, less Spotify engineering in Germany) are in Book 7 Part 4; check openings are live [G].
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://www.glassdoor.co.uk/Interview/Sixt-Interview-E10875-RVW72611919.htm . Supports: summary of Glassdoor reports for Allianz (two rounds, case study), Wolt Berlin (HR, manager, PM, team), Machine Learning Reply (30-minute first screen), Zalando (five rounds, two months), Delivery Hero (six weeks), Sixt (three rounds, seven weeks), Allright; the summary pooled several results (also https://static.glassdoor.sg/Interview/Delivery-Hero-Interview-E504556-RVW99785483.htm and https://www.glassdoor.com/Interview/Zalando-Interview-RVW84395986.htm), attribution approximate; single anonymous reviews. Seen 2026-10-31. Snippet only.
- S2: https://www.jointaro.com/interviews/companies/ebay/experiences/machine-learning-engineer-berlin-march-1-2024-no-offer-positive-504410fa/ . Supports: eBay Berlin take-home (two weeks, three-round process); Celonis (https://fr.glassdoor.ca/Entretien/Celonis-Entretien-E1307503-RVW60780236.htm) take-home with live Python; HelloFresh (https://www.glassdoor.com.ar/Entrevista/HelloFresh-Entrevista-E998728-RVW24953386.htm) take-home in a day or two; all anecdotal, details from search summary. Seen 2026-10-31. Snippet only.
- S3: https://jobrise.io/de/blog/germany-machine-learning-engineer-application-guide-2026/ . Supports: common flow (first conversation, technical round, take-home or coding test, team), take-home common at product companies, three to seven days; commercial and generic. Seen 2026-10-31. Snippet only.
- S4: https://resumegeni.com/blog/how-to-write-resume-germany . Supports: tabular Lebenslauf, two A4 pages, Anschreiben, certificates and references, photo conflict, GitHub note (guides pooled in the search summary; also https://www.visualcv.com/international/germany-cv/); commercial. Seen 2026-10-31. Snippet only.
- S5: https://leapscholar.com/digest/german-ats-friendly-resume-tech-companies-2026-by-expert-leap . Supports: German CV for tech companies, no-photo norms at some international firms, CEFR language levels (via summary); commercial. Seen 2026-10-31. Snippet only.
- S6: https://www.thelocal.de/20260513/revealed-which-companies-in-berlin-offer-jobs-that-dont-require-german . Supports: May 2026 analysis of Berlin tech job listings with no German requirement (about one in five). Seen 2026-10-31. Snippet only.
- S7: https://msingermany.com/blog/jobs-germany-without-german-2026 . Supports: English-friendly tech work Berlin highest, Munich and Hamburg behind; English-speaking data scientist listings (also https://www.arbeitnow.com/english-speaking-jobs); blog and job boards. Seen 2026-10-31. Snippet only.
- S8: https://www.make-it-in-germany.com/en/making-it/job-listings/ . Supports: official portal, listings from the Federal Employment Agency, German-title search works best, ZAV, advice contacts, branding-misuse warning (also https://www.make-it-in-germany.com/de/arbeiten-in-deutschland/job/jobsuche). Seen 2026-10-31. Snippet only.
- S9: https://jobrise.io/de/blog/data-scientist-interview-answers-examples-2026/ . Supports: German-language guide on case study, project preparation; PwC case-study anecdote at https://static.glassdoor.nl/Interview/PwC-Interview-E8450-RVW17358080.htm (one-day case presented in the evening, then technical questions); commercial and anecdotal. Seen 2026-10-31. Snippet only.
- S10: https://www.lingoda.com/blog/en/how-to-have-a-successful-job-interview-in-germany/ . Supports: formal Sie, titles, punctuality, preparation (pooled with https://www.ue-germany.com/blog/how-to-prepare-for-a-job-interview-in-german and https://goausbildung.com/docs/students/interview-prep/understanding-german-interview-culture); language-school and career blogs. Seen 2026-10-31. Snippet only.
- S11: https://compound.law/en-DE/news/ai-recruitment-germany/ . Supports: law-firm discussion of AI recruiting, GDPR, AI Act, works council. Seen 2026-10-31. Snippet only.
- S12: https://www.b-tu.de/en/research/news/detail/28325-german-job-applications-102-interviews-leveraging-ai-for-your-career-start . Supports: university workshop on German interviews and using AI. Seen 2026-10-31. Snippet only.
- S13: https://www.bitkom.org/Presse/Presseinformation/IT-Fachkraeftemangel-hat-sich-in-den-letzten-drei-Jahren-halbiert . Supports: September 2026 IT vacancy count (industry association, German). Seen 2026-12-24. Snippet only.
- S14: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai . Supports: European Parliament page on the Digital Omnibus on AI. Seen 2026-12-24. Snippet only.
- S15: https://www.orrick.com/fr-FR/Insights/2026/05/EUs-Digital-Omnibus-on-AI-7-Key-Changes-You-Need-to-Know . Supports: law-firm summary of the new high-risk dates. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Medium for CV package and English-language availability; low for round counts and timelines (single reviews, mixed employers and years) [S1][S2].
- Not found: system-design rounds, hiring season, references conventions beyond the package, AI-use rules in interviews [U].
- Verify with the recruiter: take-home scope and deadline, language of interview, CV photo and document expectations, AI policy; and authorisation on Make it in Germany and the Federal Employment Agency pages [S8][G].

### R3 Netherlands (Europe)

**Evidence level:** Medium. Several independent sources agree on a broad shape (recruiter or HR screen, a technical check, a take-home or case that is then presented, a final team or manager round), but the process-level evidence is mostly small-sample Glassdoor reviews and career-guide blogs, some years old, and ING itself is described as not standardised across teams. No official employer process page and no reliable AI-era interview source appeared [S1][S3][S5].

**Market snapshot for data and ML roles (as reported):**
- Hiring is described as concentrated in and around Amsterdam, Eindhoven and Utrecht, with ASML, Philips, ING, Rabobank, Booking, Adyen and bol named as regular hirers (one guide; a commercial blog) [S1].
- Employer types in the sources: a large bank (ING, Rabobank) [S2][S4], a travel platform (Booking.com, Amsterdam) [S6][S7], a payments company (Adyen) [S8][S9], a semiconductor equipment maker (ASML, Eindhoven and Veldhoven) [S10], and recruitment agencies, where an intake interview with an external recruiter is described as common [S13].
- A January 2026 outlook describes AI acceleration and a market finding its balance, which is general commentary [S18]. One October 2026 live-listing count for Data and AI roles was very small and is a snapshot of one day, not a trend [S19].
- 2026 changes: ASML announced about 1,700 job cuts in January and later planned fewer in the Netherlands [S20][S21]; Spotify proposed in December to close its Amsterdam office [S22].
- Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. Recruiter or HR screen, sometimes through an agency [S1][S13].
2. A technical check: a live coding session on a platform such as CoderPad, or a take-home, with the take-home called very common in one guide [S1]. At ING, an older report describes an online multiple-choice, SQL and Python assessment [S2].
3. A case or take-home that you present. One ING report describes a take-home case discussed in an hour-long interview [S2]; a more recent ING report describes a high-level technical talk, then a take-home project, then presenting it [S3]. Rabobank's Glassdoor summary lists a presentation stage in all three reviewed interviews, a tiny sample [S4].
4. Final conversation with the hiring manager or team, in some reports a more senior person [S2][S9].
5. Length: about 3-5 weeks and 3 rounds in one vendor guide [S5]; Booking.com reports range from about 2 weeks to about 2 months, with an average near 30 days on one Glassdoor aggregate for the ML engineer role [S6].
6. Not standardised: at ING each team is said to have its own hiring autonomy [S3]. Check with the recruiter.

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| Take-home assignment | Called very common in one guide; reported at ING, Booking.com and Adyen | Data cleaning, modelling choices, a documented notebook | [S1][S3][S6][S9] |
| Live coding or online test | Reported, varies by company | SQL, Python, ML and statistics basics | [S1][S2][S9] |
| Case study discussion | Reported at ING and Booking.com | Business framing, reasoning about a model | [S2][S6] |
| Presentation of your work | Reported at Rabobank, ING and ASML (small samples) | Communication, defending choices | [S3][S4][S10] |
| System or ML design | Reported for Booking.com ML roles (pricing, pipeline questions) | Design of ML pipelines and products | [S6][S7] |
| Behavioural or motivation chat | Reported at ING, Adyen | Motivation, team fit, past work | [S2][S9] |

Anecdotal throughout; a single review is not the norm.

**Culture and communication style in interviews:**
- Guides describe interviews as direct, with blunt follow-up questions on items on your CV; one Eindhoven guide adds that this is not as harsh as it sounds [S13][S14]. These are expat-blog impressions, not data.
- Guides advise focused answers without tangents, punctuality and efficiency [S13].
- One guide says a clean, well-explained notebook can matter more than the best model score [S1].
- A decision is often described as coming within about a week, with a polite follow-up after that [S13].

**CV and application format:**
- Length: guides give one to two pages, with two A4 pages as a common ceiling [S11][S12].
- Format: reverse-chronological is described as the most common layout [S11].
- Photo: sources disagree. Some say it is not required, others say it is common; one source says no photo, birth date or nationality is needed [S11][S12]. Follow the job advert.
- Cover letter (motivatiebrief): described as expected with most applications and usually about one page [S11][S12].
- References: sources differ between "available on request" and listing two referees; diplomas and reference letters are typically asked for later [S11][S12].

**Language and location notes:**
- English is described as the main working language at international companies in Amsterdam, Rotterdam and Eindhoven, and data roles are listed with software roles as typically English [S1][S15].
- Some roles, particularly customer-facing or at traditional Dutch companies, ask for Dutch; the advice is to read each advert [S15].
- Hubs named: Amsterdam, Eindhoven, Utrecht; Delft and Groningen mentioned as growing by one report [S1][S19].

**Work authorisation: where to check:**
- Official sources to consult: the Dutch government page on foreign citizens working in the Netherlands (government.nl) [S16] and the Immigration and Naturalisation Service (IND) [S17].
- Verify there: which route applies to your nationality and situation, what the employer must do or be registered for, who files the application, and current timelines. Do not rely on blogs or recruiters for these points [U].
- This book makes no claim about eligibility, thresholds or timing.

**Process differences for candidates coming from India's process:**
- A take-home plus a presentation round may be more prominent than a series of live algorithm rounds; expect to prepare a written, explained deliverable [S1][S3] (compare the India baseline in Part 3 of this book [G]).
- A cover letter and a motivation conversation are described as normal parts of the application, which a CV-only process would not require [S11][S12].
- Process steps can differ team by team within one employer, so ask the recruiter for the exact stages rather than assuming a fixed loop [S3].
- Direct, blunt follow-ups on CV items are described in guides; prepare a short evidence-backed line for each project [S13][G].
- Paperwork such as diplomas and references is described as requested at a later stage, not with the first application [S12].

**How to use Books 1-7 for this market:**
- Take-home and notebook round: Book 1 Part 12 (NumPy/pandas/sklearn live-coding & AI-code-review rounds) and Book 6 Part 3 (imbalanced, noisy, missing data situations) [G].
- Case discussion: Book 6 Part 5 (business case studies) and Book 6 Part 10 ("design a solution end-to-end" open scenarios) [G].
- Bank and payments employers: Book 6 Part 9 (domain sets: fintech, e-commerce, healthcare, ads) and Book 1 Part 3 (classification metrics, imbalance, calibration) [G].
- SQL and Python screens: Book 3 Part 4 (window functions: ranking, top-N per group) and Book 3 Part 2 (joins) [G].
- ML design for platform companies: Book 1 Part 11 (ML system design) and Book 4 Part 8 (monitoring: drift, data quality) [G].
- Stakeholder or motivation rounds: Book 6 Part 6 (stakeholder conflicts and trade-off decisions) [G].

**Preparation checklist (2 weeks):**
- Days 1-3: Do one timed take-home end to end, with a README and explained choices. Book 1 Part 12 [S1][G].
- Days 4-5: SQL and Python screen practice. Book 3 Parts 2 and 4 [S2][G].
- Days 6-8: Two business case write-ups. Book 6 Part 5 [S2][S6].
- Days 9-10: Prepare a 10-15 minute presentation of a past project with a clear contribution line [S3][S4][G].
- Days 11-12: ML design practice for pricing or ranking style problems. Book 1 Part 11 [S6].
- Days 13-14: CV to two pages, a one-page motivation letter, and a list of referees you have asked [S11][S12].

**Common mistakes:**
- Maximising a model score while leaving the notebook unexplained [S1].
- Assuming one fixed process because of a Glassdoor review; ING is reported as team-specific [S3].
- Sending a CV without a motivation letter when the advert expects one [S11].
- Rambling answers when the style is described as direct [S13].
- Skipping the language line in the advert and discovering a Dutch requirement late [S15].

**Recent changes and AI-era notes:**
- No reliable source on AI-related changes to Dutch data and ML interviews appeared in the search; this is a gap, not evidence of no change [U].
- Market commentary only: a January 2026 outlook mentions AI acceleration in hiring demand [S18].
- Older evidence: the ING candidate reports range from 2015 to recent; the older ones may not reflect current practice [S2][S3].
- EU AI Act duties for high-risk AI, which covers recruitment tools, were postponed to 2 December 2027 (agreed and approved in mid-2026) [S23][S24]; this concerns employers' tools, not your own AI use.
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://jobrise.io/en/blog/netherlands-data-scientist-application-guide-2026/ . Supports: take-home common, notebook advice, direct style, English default, hubs and named employers, rounds guidance (commercial blog). Seen 2026-10-31. Snippet only.
- S2: https://www.glassdoor.ie/Interview/ING-Interview-E4264-RVW8997191.htm . Supports: 2015 Amsterdam ING report: online assessment, HR chat, personality interview, take-home case discussed in an hour (anecdotal, old). Seen 2026-10-31. Snippet only.
- S3: https://static.glassdoor.nl/Interview/ING-Interview-E4264-RVW92317200.htm . Supports: ING reviews as summarised in search: technical talk, take-home, presentation; not standardised across teams (the review-to-claim mapping comes from the search summary; anecdotal). Seen 2026-10-31. Snippet only.
- S4: https://static.glassdoor.nl/Interview/Rabobank-Data-Scientist-Interview-Questions-EI_IE3977.0,8_KO9,23.htm . Supports: presentation stage in all of 3 reviewed Rabobank data scientist interviews (tiny sample). Seen 2026-10-31. Snippet only.
- S5: https://dataford.io/interview-guides/experis-nederland/data-scientist . Supports: about 3-5 weeks and 3 rounds estimate at an agency (vendor guide). Seen 2026-10-31. Snippet only.
- S6: https://www.glassdoor.ie/Interview/Booking-com-Interview-E256653-RVW44499400.htm . Supports: Booking.com Amsterdam reports: online test, case-style question, take-home, 2 weeks to 2 months, about 30 days average, inconsistent between candidates; page-to-claim mapping from a summary of several Booking.com Glassdoor results (anecdotal). Seen 2026-10-31. Snippet only.
- S7: https://www.interviewquery.com/interview-guides/bookingcom-machine-learning-engineer . Supports: general stages (coding assessment, system design, culture fit) for Booking.com ML engineer, a generic guide. Seen 2026-10-31. Snippet only.
- S8: https://www.interviewquery.com/interview-guides/adyen-data-scientist . Supports: Adyen data scientist guide exists; begins with a recruiter screen (generic). Seen 2026-10-31. Snippet only.
- S9: https://www.glassdoor.com/Interview/Adyen-Interview-RVW74340027.htm . Supports: Adyen reports as summarised: non-technical chat then a week-long take-home (2023), older Amsterdam report with coding test and VP discussion (anecdotal; mapping from summary). Seen 2026-10-31. Snippet only.
- S10: https://static.glassdoor.nl/Interview/ASML-Interview-E5781-RVW75061667.htm . Supports: ASML data scientist stages (phone, presentation, one-on-one, skills test) from a small aggregate of 5 interviews. Seen 2026-10-31. Snippet only.
- S11: https://www.iamexpat.nl/career/employment-guides-tools/cv-guide-netherlands . Supports: CV length, reverse-chronological layout, photo and cover letter conventions (expat guide). Seen 2026-10-31. Snippet only.
- S12: https://youngcapital.nl/immigration-netherlands/working-in-the-netherlands/dutch-cv . Supports: Dutch CV conventions: length, no photo or birth date required, motivation letter, references, documents later (recruiter site). Seen 2026-10-31. Snippet only.
- S13: https://www.iamexpat.nl/career/employment-news/mastering-dutch-job-interview-what-expats-need-know . Supports: direct interview style, punctuality, focused answers, agency intake, decision within about a week (expat blog). Seen 2026-10-31. Snippet only.
- S14: https://www.thisiseindhoven.com/en/work-and-study/working-in-the-netherlands . Supports: Dutch directness described as less harsh than its reputation (city guide). Seen 2026-10-31. Snippet only.
- S15: https://jobrise.io/en/blog/english-speaking-netherlands-jobs-2026/ . Supports: English-speaking tech and data roles; some roles ask for Dutch (commercial blog). Seen 2026-10-31. Snippet only.
- S16: https://www.government.nl/topics/foreign-citizens-working-in-the-netherlands . Supports: official Dutch government topic page on foreign citizens working in the Netherlands (named, not summarised). Seen 2026-10-31. Snippet only.
- S17: https://ind.nl/en/about-us/background-articles/national-highly-skilled-migrant-scheme . Supports: IND is the official immigration authority with pages on employer-based routes (named, not summarised). Seen 2026-10-31. Snippet only.
- S18: https://www.sourcegroupinternational.com/insights/dutch-tech-hiring-outlook-2026/ . Supports: existence of a January 2026 Dutch tech hiring outlook on AI acceleration (recruiter report, title level). Seen 2026-10-31. Snippet only.
- S19: https://jobrise.io/en/blog/data-ai-jobs-in-the-netherlands-whos-hiring-right-now-oct-2026/ . Supports: one-day snapshot of live Data and AI listings in October 2026 (small count, weak evidence). Seen 2026-10-31. Snippet only.
- S20: https://dutchreview.com/news/asml-to-fire-1700-people/ . Supports: January 2026 ASML cut plan. Seen 2026-12-24. Snippet only.
- S21: https://www.thestar.com.my/tech/tech-news/2026/06/11/asml-to-cut-fewer-jobs-after-talks-with-dutch-unions . Supports: fewer cuts after union talks. Seen 2026-12-24. Snippet only.
- S22: https://thenextweb.com/news/spotify-layoffs-400-jobs-netherlands-closure . Supports: proposed closure of Spotify's Netherlands office. Seen 2026-12-24. Snippet only.
- S23: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai . Supports: European Parliament page on the Digital Omnibus on AI. Seen 2026-12-24. Snippet only.
- S24: https://www.orrick.com/fr-FR/Insights/2026/05/EUs-Digital-Omnibus-on-AI-7-Key-Changes-You-Need-to-Know . Supports: law-firm summary of the new high-risk dates. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Medium for the broad shape (screen, technical check, take-home or case with presentation, team round) [S1][S3][S6].
- Low for round counts and timelines, which differ by company and team [S3][S5][S6].
- Candidate reports are anecdotal and several are old [S2][S9].
- Verify with the recruiter: exact stages, whether a take-home is timed, whether Dutch is required, and what documents are needed.
- Verify on official pages [S16][S17]: the work route that applies to you and the employer's role in it.
- Not found: official employer process pages; Philips and Picnic reports; AI-era interview changes.

### R4 Ireland (Europe)

**Evidence level:** Thin to Medium. Dublin ML and data scientist interview reports in the results are few, small and mixed across years (2020-2026), and several came from non-Dublin pages that a summary grouped together. The CV, competency-interview and AI-in-recruitment points are better covered by Irish recruiter and institutional pages. No official employer process page appeared [S1][S2][S7].

**Market snapshot for data and ML roles (as reported):**
- Dublin is described as the centre, with Cork, Galway and Limerick described as emerging for fintech and AI (Cork), MedTech (Galway) and hardware engineering (Limerick) in a career-advice piece [S11].
- Employer types in the sources: US technology multinationals with Dublin offices (LinkedIn, Meta, Stripe, Workday, eBay, Indeed) [S1][S5][S3][S2], financial firms (Citi, Mastercard) [S4], and AI-lab and R&D expansions announced in news items such as OpenAI in Dublin and Genesys in Galway [S12].
- Ireland's skills body is quoted as saying demand is intensifying for AI and big data analytics skills [S13]. A one-day live-listing snapshot (October 2026) shows a small number of data and AI listings and should not be read as a trend [S14].
- 2026 has been mixed: Eurofound lists about 350 planned Meta job cuts in Ireland [S20], while the Irish Times reports new Dublin hiring by AI and tech firms including OpenAI, Anthropic and Stripe [S21].
- Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. Recruiter chat, then a technical phone or video screen, for example for an ML engineer role in Dublin [S1].
2. Loop or onsite: one Indeed Dublin data scientist report lists four rounds (math and stats, impact and prioritisation, coding and data wrangling, machine learning) [S2]; the LinkedIn ML engineer report describes a virtual loop with coding, ML design and behavioural rounds [S1].
3. Shorter loops elsewhere: eBay, two rounds on Python, SQL and ML [S3]; Citi, an hour-long phone interview with two lead data scientists [S4].
4. Competency-based questions ("tell me about a time when") are described as the most common interview type in Ireland across sectors, so a behavioural component is likely [S7][S8][G].
5. No consistent timeline appeared in the search [U].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| Recruiter screen | Reported (LinkedIn) | Fit, background | [S1] |
| Technical phone screen | Reported (LinkedIn, Citi) | Coding, data science discussion | [S1][S4] |
| Coding or data wrangling | Reported (Indeed, eBay) | Python, SQL, data frames | [S2][S3] |
| Maths, stats and ML | Reported (Indeed) | Bayes, probability, tuning, over/underfitting | [S2] |
| ML design | Reported for ML engineer (LinkedIn) | End-to-end ML design | [S1] |
| Competency-based behavioural | Described as the usual Irish format | Examples of past behaviour, STAR style | [S7][S8][S9] |
| Take-home | Not clearly found for Ireland | Not found | [U] |

Anecdotal throughout; one Indeed report cites more than 8 interviewers, which is not a norm [S2].

**Culture and communication style in interviews:**
- Irish sources on interviewing emphasise competency examples tied to the job description, at least two strong examples per key competency, and STAR structure [S7][S8].
- Showing enthusiasm and explaining why you applied is advised by one Irish tourism employer guide [S9].
- Small-talk and tone norms did not appear in the results; no claim made [U].

**CV and application format:**
- Length: two pages at most in most sources; one page can suit a graduate [S6].
- Photo: sources advise against it, and also against date of birth, marital status and nationality [S6][S10].
- Cover letter: views differ, from valued to optional unless requested; one page is a safe default [S6][S10].
- References: sources differ between "available on request" and named referees; tell referees in advance [S6][S10].
- Format: reverse-chronological, plain layout for applicant-tracking systems, Irish or UK spelling, usually PDF [S6].

**Language and location notes:**
- Working language is English in all the sources; Irish or UK spelling is advised on CVs [S6]. No claim about Irish-language requirements [U].
- Cork, Galway and Limerick are described as options besides Dublin; a single career blog is the source [S11].

**Work authorisation: where to check:**
- Official sources to consult: the gov.ie employment permits page of the Department of Enterprise, Trade and Employment [S15] and the Workplace Relations Commission page on coming to work in Ireland [S16].
- Verify there: whether you need an employment permit at all, which category fits the role, what the employer must satisfy, current processing times. Secondary guides were seen to disagree and to name outdated departments, so rely on official pages only [U].
- This book makes no claim about eligibility, thresholds or timing.

**Process differences for candidates coming from India's process:**
- A behavioural, competency-based component is described as standard in Irish interviews, so prepare STAR-style examples even for technical roles [S7][S8] (compare the India baseline in Part 3 of this book [G]).
- Loops at multinationals may mix coding, stats and ML in separate rounds rather than one general technical round [S2][S1].
- CV conventions differ from some formats: no photo, no date of birth or marital status, two pages at most, named or on-request references [S6][S10].
- Cover letters are treated as tailored documents by some recruiters, not an afterthought [S6].
- Employers may use AI tools in screening or interview scheduling, and candidates are reported to be using AI when applying, so expect disclosure questions and ask what is used [S17][S18].

**How to use Books 1-7 for this market:**
- Stats and probability round: Book 1 Part 13 (statistics deep dive I) and Book 1 Part 14 (statistics deep dive II: probability puzzles, Bayes) [G].
- ML fundamentals: Book 1 Part 1 (stats, probability, ML fundamentals, from-scratch code) and Book 1 Part 3 (classification metrics, imbalance, calibration) [G].
- Coding and data wrangling: Book 1 Part 12 (NumPy/pandas/sklearn live-coding & AI-code-review rounds) and Book 3 Part 3 (subqueries, CTEs) [G].
- ML design: Book 1 Part 11 (ML system design) and Book 4 Part 6 (serving) [G].
- GenAI roles: Book 2 Part 6 (RAG basics) and Book 2 Part 12 (GenAI system design + coding) [G].
- Impact and prioritisation or behavioural: Book 6 Part 6 (stakeholder conflicts & trade-off decisions) and Book 6 Part 1 (product metrics & metric drops) [G].

**Preparation checklist (2 weeks):**
- Days 1-3: Probability, Bayes and hypothesis tests. Book 1 Parts 13 and 14 [S2].
- Days 4-5: ML fundamentals, tuning, over/underfitting. Book 1 Parts 1 and 3 [S2].
- Days 6-7: Python and pandas data wrangling in a plain editor. Book 1 Part 12 [S2][S3].
- Days 8-9: ML design and, for GenAI roles, RAG design. Book 1 Part 11, Book 2 Part 12 [S1][G].
- Days 10-12: Write two STAR examples for each competency in the job advert [S7][S8].
- Days 13-14: Trim CV to two pages without a photo; prepare referees; two mock loops [S6][S10].

**Common mistakes:**
- Preparing only coding for loops that include stats and an impact or prioritisation round [S2].
- Generic answers to competency questions with no concrete example [S7][S8].
- Putting a photo, date of birth or marital status on the CV [S6][S10].
- Treating one candidate's loop at one company as the standard for all of Dublin [S2][G].
- Relying on blogs for work-authorisation facts rather than the official pages [S15][S16].

**Recent changes and AI-era notes:**
- Employer-side: IrishJobs research reported by the press says 47 per cent of employers use AI to help recruitment and 35 per cent to schedule interviews, while another figure of nearly 8 in 10 appears in a different report with unclear definition; recruiter-sponsored surveys, not comparable [S17][S18].
- Candidate-side: Morgan McKinley reports that 71 per cent of candidates in Ireland use AI when applying, and Greenhouse is quoted saying 36 per cent of Irish job seekers have been interviewed by an AI, with non-disclosure a reason for dropout [S18][S19].
- IrishJobs advises prioritising in-person interviews and project tasks in 2026 [S17].
- No Dublin-specific report of AI-assisted technical rounds appeared [U].
- An IrishJobs survey reported in May 2026 found many recruiters had cut graduate and entry-level roles [S22].
- EU AI Act duties for high-risk AI, which covers recruitment tools, were postponed to 2 December 2027 (agreed and approved in mid-2026) [S23][S24]; this concerns employers' tools, not your own AI use.
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://www.jointaro.com/interviews/companies/linkedin/experiences/machine-learning-engineer-dublin-dublin-january-16-2024-no-offer-negative-a2167ca8/ . Supports: a Dublin ML engineer experience (Jan 2024): recruiter chat, technical phone screen, virtual loop with coding, ML design, behavioural (single negative anecdote). Seen 2026-10-31. Snippet only.
- S2: https://www.glassdoor.ie/Interview/Indeed-Interview-E100561-RVW87674145.htm . Supports: Indeed Dublin reports as summarised: four onsite rounds (math/stats, impact and prioritisation, coding/data wrangling, ML), more than 8 interviewers in one report, Bayes and tuning questions (anecdotal; review-to-claim mapping from a summary of several Indeed results). Seen 2026-10-31. Snippet only.
- S3: https://www.glassdoor.ie/Interview/eBay-Interview-E7853-RVW3170441.htm . Supports: eBay report of two rounds on Python, SQL and ML (anecdotal, one review). Seen 2026-10-31. Snippet only.
- S4: https://www.glassdoor.co.uk/Interview/Citi-Interview-E8843-RVW37573284.htm . Supports: Citi Dublin hour-long phone interview with two lead data scientists (anecdotal, one review). Seen 2026-10-31. Snippet only.
- S5: https://www.jointaro.com/interviews/companies/stripe/experiences/software-engineer-dublin-dublin-april-13-2025-no-offer-positive-1e3b8578/ . Supports: only that Stripe Dublin experiences listed were for software engineers, not ML or data (anecdotal). Seen 2026-10-31. Snippet only.
- S6: https://careerbldr.com/blog/cv-guide-ireland/ . Supports: Irish CV conventions: two pages, no photo, reverse-chronological, references, cover letter, UK/Irish spelling, PDF (the points come from a summary of several CV guides; vendor blog). Seen 2026-10-31. Snippet only.
- S7: https://www.communicationsclinic.ie/latest-news/interview-advice/how-to-prepare-for-a-competency-based-interview-in-Ireland . Supports: competency-based interviews described as the most common type in Ireland; "tell me about a time when"; two examples per competency; STAR (coaching site). Seen 2026-10-31. Snippet only.
- S8: https://careers.bankofireland.com/competency-based-interviews . Supports: an Irish employer's guidance on competency-based interviews (employer page, title and snippet level). Seen 2026-10-31. Snippet only.
- S9: https://www.join-us.failteireland.ie/interview-guide . Supports: advice to show enthusiasm and explain why you applied (Irish tourism agency, general not tech). Seen 2026-10-31. Snippet only.
- S10: https://resumeble.com/career-advice/how-to-write-an-irish-cv . Supports: Irish CV guide listing (no photo, personal details left off, cover letter, referees; vendor blog, mapped via summary). Seen 2026-10-31. Snippet only.
- S11: https://www.expatexchange.com/article/34978/Overseas-Jobs-Skip-Dublin:-Irelands-Rising-Tech-Hubs-in-2026-–-Where-the-Real-Opportunities-Are-Hiding . Supports: Cork, Galway, Limerick as emerging hubs with sector niches (career blog, weak evidence). Seen 2026-10-31. Snippet only.
- S12: https://techcentral.ie/tag/jobs . Supports: news items on OpenAI Dublin and Genesys Galway job announcements (tag page; check dates and details). Seen 2026-10-31. Snippet only.
- S13: https://www.ifsc.ie/news/tech-skills-in-high-demand-as-irish-firms-ramp-up-ai-integration . Supports: skills-body view of rising demand for AI and big data skills (industry news page). Seen 2026-10-31. Snippet only.
- S14: https://jobrise.io/en/blog/data-ai-jobs-in-ireland-whos-hiring-right-now-oct-2026/ . Supports: one-day count of live data and AI listings, October 2026 (not a market survey). Seen 2026-10-31. Snippet only.
- S15: https://www.gov.ie/en/department-of-enterprise-trade-and-employment/policy-information/employment-permits . Supports: official Irish government employment permits page (named, not summarised). Seen 2026-10-31. Snippet only.
- S16: https://www.workplacerelations.ie/en/what_you_should_know/coming_to_work_in_ireland/employment-permits/ . Supports: Workplace Relations Commission page on coming to work in Ireland (named, not summarised). Seen 2026-10-31. Snippet only.
- S17: https://www.irishjobs.ie/recruiters/recruiters-news/top-five-recruitment-trends-for-2026/ . Supports: IrishJobs 2026 predictions, including in-person interviews and project tasks (recruiter site). Seen 2026-10-31. Snippet only.
- S18: https://www.morganmckinley.com/article/how-use-ai-tools-are-impacting-hiring-in-ireland . Supports: employer and candidate AI use in Irish hiring; the employer percentages from IrishJobs research come from the search summary of several results (recruiter survey, definitions unclear). Seen 2026-10-31. Snippet only.
- S19: https://rte.ie/news/2025/0919/1534221-ai-recruitment . Supports: news coverage of AI in Irish recruitment; the Greenhouse figure on AI interviews comes from a summary of several results (survey, weak evidence). Seen 2026-10-31. Snippet only.
- S20: https://apps.eurofound.europa.eu/restructuring-events/detail/300426 . Supports: planned Meta job cuts in Ireland, May 2026. Seen 2026-12-24. Snippet only.
- S21: https://irishtimes.com/business/2026/10/09/whos-hiring-and-whos-firing-in-irelands-technology-sector . Supports: October 2026 view of hiring and cuts. Seen 2026-12-24. Snippet only.
- S22: https://www.irishtimes.com/business/2026/05/19/irish-businesses-cut-entry-and-graduate-level-job-postings-amid-rising-costs-irishjobs/ . Supports: IrishJobs survey on entry-level roles. Seen 2026-12-24. Snippet only.
- S23: https://www.europarl.europa.eu/legislative-train/package-digital-package/file-digital-omnibus-on-ai . Supports: European Parliament page on the Digital Omnibus on AI. Seen 2026-12-24. Snippet only.
- S24: https://www.orrick.com/fr-FR/Insights/2026/05/EUs-Digital-Omnibus-on-AI-7-Key-Changes-You-Need-to-Know . Supports: law-firm summary of the new high-risk dates. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:**
- Thin to Medium: a few small Dublin reports plus well-covered Irish CV and competency-interview conventions [S2][S6][S7].
- Low confidence in round counts, formats and timelines for data science specifically; take-home use in Ireland not found [U].
- Verify with the recruiter: number of rounds, whether stats and ML are separate rounds, whether any AI tool is used in screening or interview, and what is expected for the CV.
- Verify on official pages [S15][S16]: whether an employment permit applies to you and the route for the role.
- Not found: Dublin reports for Google, Intercom and Workday ML roles; small-talk and tone norms; official employer process pages.

### R5 United Kingdom (Europe)

**Evidence level:** Medium-Thin. There is no official or UK-wide survey of data and ML interview stages in the results. The picture is built from a handful of Glassdoor and similar candidate reports for named UK employers (each one anecdotal), one general role guide, and UK-specific surveys on CV norms and AI in hiring. Stage counts differ a lot between reports [S1][S2][S3][S4][S5].

**Market snapshot for data and ML roles (as reported):**
- Employer types that appear in candidate reports: fintech and fraud analytics (Featurespace), a telecom (BT Group), pharma (GSK), AI hardware and autonomous driving (Graphcore in Bristol, Wayve), a bank-technology firm (Thought Machine), and healthcare data (Flatiron Health London) [S1][S3][S4][S10][S8][S9][S6].
- Big-tech and research-lab London roles show up as ML engineer and research or applied tracks, for example Google DeepMind [S19][S7].
- UK public-sector data science roles exist and are described on the official National Careers Service job profile, which lists alternative titles such as machine learning engineer and AI data scientist [S21].
- A job-board snapshot on 14 October 2026 counted open Data and AI listings on one site; it is a single-site snapshot, not a market survey [S22].
- City-level hub data (London versus other cities) was not found in the results [U].
- Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. Recruiter or HR screen first, covering background, motivation and timeline. This comes from a general role guide, not a UK-specific one [S5][G].
2. A take-home or case study is common in UK candidate reports: Featurespace (after a call with the hiring manager), Gener8 UK (a long project with analysis and model building), BT Group (take-home then a full technical interview) [S1][S2][S3]. These are single anecdotes each.
3. Online tests also appear: GSK reports mention a HireVue video step and an online test with behavioural and some SQL questions, then a final interview with the line manager; a longer GSK loop mentions a take-home case study and a panel presentation on it (few reports) [S4]. Flatiron Health London: a HackerRank test, a technical interview, then four interviews in one day [S6].
4. Startup processes can be short: Wayve reports (three reviews) list a phone interview, a skills test and a one-to-one interview [S8]. A general ML-interview text says big companies have standardised processes while startups make up the process as they go [S7].
5. Timeline: one Graphcore graduate ML report (January 2026) says the process took four weeks, anecdotal [S10]. No UK-wide timeline was found [U].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| Recruiter / hiring-manager screen | Reported as the usual first step | Background, motivation, fit | [S5][S1] general guide |
| Take-home or case study | Common in the named UK examples, not proven as a norm | Analysis, modelling, write-up; one report calls it tedious rather than hard | [S1][S2][S3][S9] anecdotal |
| Online assessment (HackerRank, HireVue, online test) | Appears in several reports | Basic coding or ML questions; behavioural and SQL questions | [S4][S6][S10] anecdotal |
| Live coding with ML questions | Reported at Graphcore and Thought Machine | Coding plus ML concepts | [S10][S9] anecdotal |
| Panel or presentation on the case study | Reported for one longer GSK loop | Communicating findings to a panel | [S4] few reports |
| Competency (behavioural) interview | Described as the most common UK interview type in careers guides | Past examples, your own actions and results | [S17][S18] |
| Research or deep-dive rounds | Reported for DeepMind-style tracks | Research depth or engineering, with different rubrics per track | [S19] third-party guide |

**Culture and communication style in interviews:**
- UK careers guides describe competency-based interviews with STAR-style answers; large employers' interviewers score against them and probe with follow-ups on what you personally did and the outcome [S17][S18].
- For senior candidates, one guide suggests giving the action step more weight (decisions, alternatives, stakeholders) [S17].
- Claims about British understatement or modesty were not found in the results, so none are made here [U].

**CV and application format:**
- Length: guides put a UK CV at two A4 pages [S11][S12].
- Photo: guides say leave it off [S11][S12].
- References: sources differ; leaving them off or a short "available on request" line are both described as acceptable [S11][S12].
- Cover letter: one university guide says one page unless the application says otherwise [S13].
- Data roles: linking GitHub or a portfolio in the CV header is a common suggestion, not a verified norm [S12][G].

**Language and location notes:**
- English is the working language of the interviews seen in these reports; no local-language expectation appeared [U].
- No source compared locations within the UK, so check each posting for on-site, hybrid or remote terms [U].

**Work authorisation: where to check:**
- Official source to check: the UK government (GOV.UK) pages for the Skilled Worker route, for example the "Your job" page [S20].
- Verify there: which route fits your case, what the employer must hold or do, what the job itself must meet, the current rules and timelines. Rules change often, so read the live pages; this book states no rule [U].

**Process differences for candidates coming from India's process:**
- Expect a CV of about two pages without a photo, and a tailored cover letter in many applications; check the posting [S11][S12][S13].
- Expect competency-style behavioural rounds written up against structured criteria at large employers, so prepare personal examples with outcomes [S17][S18].
- Expect a take-home or case study before or between interviews at some employers, which is uncommon as a fixed step in many Indian campus-style loops [S1][S2][S3][G].
- Expect online assessment steps (HackerRank, HireVue-style) in some processes [S4][S6][S10].
- Offer and notice timelines in the UK were not found in the results; do not assume either way [U].

**How to use Books 1-7 for this market:**
- Book 3 Part 12 (company-style mixed mock sets) and Book 3 Part 4 (window functions: ranking, top-N per group) for SQL screens that GSK-style online tests mention [S4].
- Book 1 Part 12 (NumPy/pandas/sklearn live-coding & AI-code-review rounds) for live coding with ML questions [S10][S9].
- Book 1 Part 11 (ML system design) and Book 4 Part 12 (cost, scaling, security, MLOps system design) for ML engineer and research-engineer deep dives [S19][G].
- Book 6 Part 5 (business case studies) and Book 6 Part 10 ("design a solution end-to-end" open scenarios) for take-home and case-study rounds [S2][S4].
- Book 6 Part 6 (stakeholder conflicts & trade-off decisions) and Book 9 Part 1 (behavioural interviews and the STAR/CARL framework) for competency interviews [S17][S18].
- Book 2 Part 12 (GenAI system design + coding) for GenAI roles [G].
- Book 7 Part 4 (Europe/global company processes) for company-level detail, not repeated here [G].

**Preparation checklist (2 weeks):**
- Days 1-3: build six or so personal stories with situation, action, result, for competency rounds [S17][S18].
- Days 4-6: do two timed case-study or take-home mocks and write a short summary a manager could read [S1][S2][S9].
- Days 7-9: SQL, statistics and basic ML refresher for online tests [S4][S6].
- Days 10-11: live coding practice in a plain editor with ML questions [S10][S9].
- Day 12: trim the CV to two pages, drop the photo, and check the cover-letter ask [S11][S12][S13].
- Days 13-14: mock panel, presenting the case study in about ten minutes [S4].
- Throughout: read the target employer's recent reviews, since stage counts vary by company [S5].

**Common mistakes:**
- Treating one Glassdoor report as the standard process [G].
- Sending a long or photo-led CV [S11][S12].
- Giving "we" answers in competency rounds with no personal action or outcome [S17][S18].
- Over-engineering a take-home when the reviewer called the task long; stay within the stated time and explain trade-offs [S2][S9][G].

**Recent changes and AI-era notes:**
- Survey reports (vendor or media sources): almost half of UK job seekers use AI for applications [S14]; a Greenhouse survey reported around May 2026 found 47% of UK candidates had sat through an AI interview and 30% had withdrawn from a process that required one [S15].
- A recruiter survey reports that 55% of UK employers had not adopted AI in hiring, and that UK HR decision-makers view candidates' AI use more negatively than the global share [S16].
- Opinion pieces argue live coding is replacing take-homes; this is not UK data [S23].
- No UK source on rule changes for AI use inside technical rounds was found [U].
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://www.glassdoor.co.uk/Interview/Featurespace-Interview-E840365-RVW41009595.htm . Supports: one candidate got a take-home task after an initial call with the hiring manager. Seen 2026-10-31. Snippet only.
- S2: https://www.glassdoor.co.uk/Interview/Gener8-UK-Interview-E4060907-RVW95015842.htm . Supports: Gener8 UK take-home was a long project including analysis and model building. Seen 2026-10-31. Snippet only.
- S3: https://static.glassdoor.co.in/Interview/BT-Group-Data-Scientist-Interview-Questions-EI_IE3463.0,8_KO9,23.htm . Supports: BT Group data scientist reviewer describes a take-home then a full technical interview. Seen 2026-10-31. Snippet only.
- S4: https://www.glassdoor.co.uk/Interview/GSK-Interview-E3477-RVW105022883.htm . Supports: GSK reports of HireVue, online test with SQL, line-manager interview, and a longer loop with a case study and panel (few reports). Seen 2026-10-31. Snippet only.
- S5: https://dataford.io/roles/data-scientist . Supports: general (not UK-specific) data scientist role guide; recruiter or HR screen at the start of most processes; stage counts vary. Seen 2026-10-31. Snippet only.
- S6: https://www.jointaro.com/interviews/companies/flatiron-health/experiences/ml-engineer-london-england-october-15-2025-no-offer-positive-6d4cd0c0/ . Supports: Flatiron Health London ML engineer report, HackerRank, technical interview, four interviews in a day (one anecdote). Seen 2026-10-31. Snippet only.
- S7: https://huyenchip.com/ml-interviews-book/contents/appendix.html . Supports: big companies standardise hiring while startups improvise; startups need generalists (general, not UK-specific). Seen 2026-10-31. Snippet only.
- S8: https://www.glassdoor.co.uk/Interview/Wayve-Interview-E2225260-RVW93246415.htm . Supports: Wayve stages phone interview, skills test, one-to-one, from three reviews. Seen 2026-10-31. Snippet only.
- S9: https://static.glassdoor.co.uk/Interview/Thought-Machine-Interview-E1637848-RVW81417922.htm . Supports: Thought Machine take-home called tedious rather than complicated, live coding more complex (one anecdote). Seen 2026-10-31. Snippet only.
- S10: https://api.glassdoor.com/Interview/Graphcore-Graduate-Machine-Learning-Engineer-Interview-Questions-EI_IE2500374.0,9_KO10,44.htm . Supports: Graphcore Bristol graduate ML report, January 2026, four weeks, HackerRank ML question, Teams interview with ML questions and live coding (one anecdote). Seen 2026-10-31. Snippet only.
- S11: https://cdn-images.livecareer.co.uk/cv/how-long-should-a-cv-be . Supports: UK CV length guidance of two pages. Seen 2026-10-31. Snippet only.
- S12: https://visualcv.com/international/uk-cv . Supports: UK CV norms (two pages, no photo, references optional, portfolio links). Seen 2026-10-31. Snippet only.
- S13: https://ble.lshtm.ac.uk/pluginfile.php/298474/mod_page/content/50/US%20resume%20v%20UK%20CV.pdf . Supports: university guidance that UK cover letters are one page unless the application specifies longer. Seen 2026-10-31. Snippet only.
- S14: https://www.staffingindustry.com/news/global-daily-news/almost-half-of-uk-job-seekers-now-use-ai-for-job-applications . Supports: survey of UK candidates, 47% use AI for applications (survey summarised in a search answer). Seen 2026-10-31. Snippet only.
- S15: https://www.resultsense.com/news/2026-05-01-uk-job-seekers-ai-interview-frustration/ . Supports: 47% of UK job seekers have had an AI interview; 30% walked away from one (media summary of a vendor survey). Seen 2026-10-31. Snippet only.
- S16: https://thenextweb.com/news/uk-employers-ai-hiring-morgan-mckinley-survey . Supports: Morgan McKinley survey, 55% of UK employers not using AI in hiring, UK wariness of candidate AI use. Seen 2026-10-31. Snippet only.
- S17: https://www.staffline.co.uk/job-seekers/hub/competency-based-interview-questions . Supports: competency interviews use real past examples; described as common in UK hiring; senior candidates weight the action step. Seen 2026-10-31. Snippet only.
- S18: https://www.scottishpower.com/userfiles/file/competency-based-interview-guidelines.pdf . Supports: an employer's guidelines; outcome of your actions is central; interviewers probe with follow-ups. Seen 2026-10-31. Snippet only.
- S19: https://www.techinterview.org/post/3233474918/deepmind-interview-process-2026/ . Supports: third-party DeepMind guide; recruiter screen, technical or research screens, multi-round virtual onsite; research and engineering tracks use different rubrics. Seen 2026-10-31. Snippet only.
- S20: https://www.gov.uk/skilled-worker-visa/your-job . Supports: official GOV.UK page for the Skilled Worker route, naming job and employer checks; named only as a place to check. Seen 2026-10-31. Snippet only.
- S21: https://nationalcareers.service.gov.uk/job-profiles/data-scientist . Supports: official National Careers Service data scientist profile, entry routes and alternative titles. Seen 2026-10-31. Snippet only.
- S22: https://jobrise.io/en/blog/data-ai-jobs-in-the-uk-whos-hiring-right-now-oct-2026/ . Supports: single-site count of open UK Data and AI listings on 14 October 2026. Seen 2026-10-31. Snippet only.
- S23: https://www.techinterview.org/post/3233476830/live-coding-vs-take-home-2026/ . Supports: opinion piece that live coding rounds are beating take-homes in 2026 (not UK-specific). Seen 2026-10-31. Snippet only.

**Confidence and what to verify:** Medium-Thin. Verify the actual stages with the recruiter, whether a take-home is paid or time-capped, what AI tools are allowed in each round, and the current official rules on GOV.UK. All named-company stage lists are small anecdotal samples.

### R6 Switzerland (Europe)

**Evidence level:** Thin. No Swiss data-science or ML interview process page appeared. Process detail rests on a few old or small candidate reports (several for software or ML-team engineering roles, not data science), prep-site guides that are not Switzerland-specific, and expat or recruiter guides for CV, language and culture. Those guides are consistent on format but are commercial and partly disagree [S1][S2][S3][S6][S18][S19].

**Market snapshot for data and ML roles (as reported):**
- Employer types named in listings or reports: global tech (Google Zurich), banks and asset managers (UBS, Julius Baer, Zurcher Kantonalbank, Pictet), insurers and reinsurers (Zurich Insurance, Swiss Re), pharma and life sciences (Roche, Debiopharm, dsm-firmenich), trading and finance firms in Zug, and an ML firm in Lausanne [S1][S3][S4][S11][S12][S20].
- Hubs: a datacareer.ch post lists Zurich, Basel and Geneva as big centres and Bern and Lausanne as smaller, but it uses June 2017 postings and is dated; a later snapshot shows postings mostly in Zurich, then Geneva and Lausanne [S10][S11].
- ETH Zurich and EPFL as talent pipelines were not found in the results [U].
- Late 2026 reporting is mixed: some large firms plan cuts for 2027 while others hire, including an AI lab enlarging its Zurich office [S25].
- Pay is out of scope in this book.

**Hiring process norms (as reported):**
1. A general 2026 guide says Swiss data scientist processes usually run three to four rounds; it is not a first-hand account [S6].
2. Another guide says two to three rounds for mid-level roles and three to five for senior ones, often with a case study or technical test; international organisations in Geneva may use more [S14].
3. Google Zurich/Munich reports (2020 and later, software-engineering and ML-team roles): recruiter-led phone screen, then a virtual onsite with graph coding, an ML round on deploying models and writing a train-test split, a design round, and a Googleyness round. Each is one anecdote [S1][S2].
4. Data scientist reports for Zurich employers: one Swiss Re report mentions statistics, coding and a question on calibrating ML models; one Zalando Zurich report (2024) describes a one-hour interview with a data scientist and a senior data scientist; each is one anecdote [S4][S5].
5. Timeline: Glassdoor data on Zurich Insurance data scientist gives an average of 56 days to hire from a small sample [S3]. No Swiss-wide timeline was found [U].
6. Guides for banks, reinsurers and pharma describe a take-home case study, cognitive or personality tests, or presenting a past project; these are prep-site descriptions and not Switzerland-specific [S18][S19][S20].

**Round formats:**

| Format | How common as reported | What is tested | Evidence |
|---|---|---|---|
| Recruiter phone screen | Reported at Google Zurich | Fit, background | [S1][S2] anecdotal |
| Coding (graphs, algorithms) | Reported for engineering and ML-team roles | Data structures and algorithms | [S1][S2] anecdotal |
| ML round | Reported at Google and Swiss Re | Deploying models, train-test split, calibration | [S1][S4] anecdotal |
| Statistics and coding for data scientist | One Swiss Re report | Statistics, coding | [S4] anecdotal |
| Take-home case study | Described in prep guides for banks and reinsurers | Problem solving, ML concepts | [S18][S19] prep-site, not Swiss-specific |
| Present a project or case | Described for Roche | Communication of your own work | [S20] prep-site |
| Cognitive and personality tests | Described for Swiss Re | General aptitude | [S18] prep-site |
| Behavioural round | Reported at Google (Googleyness) | Collaboration, values | [S1][S2] |

**Culture and communication style in interviews:**
- Guides describe Swiss interviews as punctual and formal, with arriving a few minutes early expected; one says business-formal dress remains standard in finance hubs [S14].
- Values commonly cited in the guides are precision and humility; these are generalisations from a recruiter guide, so treat them as a prompt to prepare rather than a rule [S14][G].
- A thank-you email within a day is described as well received [S14].

**CV and application format:**
- Length: most guides say about two pages [S7][S9].
- Photo: sources disagree. Some treat a professional photo as expected for German- or French-speaking employers, others as common but not mandatory; check the employer and the language region [S7][S8][S9].
- Cover letter: widely described as expected, one page, even if the advert does not ask [S7][S9].
- References and certificates: sources diverge on whether to attach employer certificates (Arbeitszeugnisse), diplomas and references, or offer them on request [S7][S8][S9].
- Dates: one guide says the numeric style (04.2022) is the local convention [S9].
- Write the application in the language of the job advert [S7][S9].

**Language and location notes:**
- Large international employers are described as working in English with German not a hiring filter for engineering roles; at smaller Swiss firms and client-facing roles German can be the working language, and mid-senior roles may ask for it. This comes from blogs and recruiter guides, not data-science data [S13][S6].
- German matters more in Zurich than in Geneva according to one guide, which also says English-only professionals can build careers in Geneva's international circle [S13].
- Candidate reports and the datacareer.ch snapshot place roles mainly in Zurich, Geneva and Lausanne, with Basel, Bern and Zug also appearing [S11][S12].

**Work authorisation: where to check:**
- Official source to check: the State Secretariat for Migration (SEM), which says it determines the conditions under which a person may enter Switzerland to live and work; it also has a work-topic page of links [S16][S17].
- Verify there: which route applies to your case, who applies (you or the employer), what the canton and federal offices each handle, what the employer must show, and current timelines. A vendor blog says the employer usually applies via the cantonal office; confirm that on the official pages. This book states no rule [U].
- Job-Room (job-room.ch) is named in cantonal pages as the federal online platform of the unemployment-insurance service; whether it suits your situation is for you to check there [S24][U].

**Process differences for candidates coming from India's process:**
- Expect a cover letter, a roughly two-page CV, a photo question to settle by employer, and supporting documents such as certificates in many applications; the paperwork is heavier than a typical one-page Indian resume plus form [S7][S8][S9][G].
- Expect a language-region question: the advert's language sets the application language [S7][S9].
- Expect two to five rounds depending on seniority, with a written case or technical test in some processes [S14][S6][S19].
- Expect presenting a past project or a case study in some processes [S20].
- Expect a formal, punctual setting [S14].
- Notice-period and offer timing norms were not found in the results [U].

**How to use Books 1-7 for this market:**
- Book 5 Part 9 (graphs) for the graph problems reported at Google Zurich [S1][S2].
- Book 1 Part 1 (stats, probability, ML fundamentals, from-scratch code) and Book 1 Part 13 (statistics deep dive I) for statistics and coding questions [S4].
- Book 1 Part 3 (classification metrics, imbalance, calibration, thresholding) for calibration questions [S4].
- Book 1 Part 11 (ML system design) and Book 4 Part 6 (serving: FastAPI, batch vs real-time, Triton, BentoML) for deploying-models questions [S1][S2].
- Book 6 Part 5 (business case studies) and Book 6 Part 9 (domain sets: fintech, e-commerce, healthcare, ads) for take-home case studies at banks and pharma [S18][S19].
- Book 6 Part 6 (stakeholder conflicts & trade-off decisions) and Book 9 Part 1 (behavioural interviews and the STAR/CARL framework) for behavioural rounds [S1][S2].
- Book 7 Part 4 (Europe/global company processes) for company-level detail [G].

**Preparation checklist (2 weeks):**
- Days 1-2: choose a language region and employer type, then check each advert for its language and its German or French ask [S7][S13].
- Days 3-4: build a two-page CV and a one-page cover letter; gather certificates and diplomas to hand [S7][S8][S9].
- Days 5-6: graph and algorithm practice [S1][S2].
- Days 7-8: statistics and calibration refresh [S4].
- Days 9-10: ML deployment and train-test split coding from scratch [S1].
- Days 11-12: one timed case study and a ten-minute project presentation [S18][S20].
- Days 13-14: formal mock interviews, with punctuality and a follow-up note planned [S14].

**Common mistakes:**
- Treating one 2020 report from Google as the Swiss norm [G].
- Applying in the wrong language for the advert [S7][S9].
- Leaving out the cover letter because the advert does not request one [S7].
- Assuming the photo rule without checking the employer, since sources disagree [S7][S8][S9].
- Arriving late or unprepared for a formal setting [S14].

**Recent changes and AI-era notes:**
- Michael Page Switzerland (Talent Trends 2026, 1,220 professionals) reports candidates adopting AI faster than employers; one summary quotes 86% of job seekers using AI in their search against 69% of employers using it in recruitment [S21].
- PwC's 2026 AI Jobs Barometer Swiss cut says AI skills are increasingly a hiring criterion in Switzerland [S22].
- Older: AlgorithmWatch research (2021-2022) found most large Swiss employers were not using AI recruitment tools, with Roche and Novartis the exceptions [S23].
- No Swiss source on AI inside technical interviews was found [U].
- Several large employers changed interview AI-use and on-site rules in 2025-2026: ask whether AI tools are allowed in each round and whether any round is on site [G].

**Sources:**
- S1: https://leetcode.com/discuss/interview-experience/656923/google-l3-zurichmunich-may-2020-reject . Supports: Google Zurich/Munich 2020 report for an ML-team engineering role: phone screen, virtual onsite with graph coding, ML round, behavioural (one anecdote, older). Seen 2026-10-31. Snippet only.
- S2: https://leetcode.com/discuss/interview-experience/1315530/google-zurich-interview-experience-selection-chances . Supports: Google Zurich onsite report with a design round, coding rounds and a Googleyness round (one anecdote). Seen 2026-10-31. Snippet only.
- S3: https://static.glassdoor.sg/Interview/Zurich-Insurance-Data-Scientist-Interview-Questions-EI_IE582526.0,16_KO17,31.htm . Supports: Zurich Insurance data scientist Glassdoor summary, about 56 days average time to hire, small sample. Seen 2026-10-31. Snippet only.
- S4: https://www.glassdoor.co.uk/Interview/Swiss-Re-Interview-E4716-RVW85515324.htm . Supports: one Swiss Re candidate reported statistics and coding questions and a question on calibrating ML models. Seen 2026-10-31. Snippet only.
- S5: https://www.glassdoor.fr/Entretien/Zalando-Entretien-E613421-RVW19822513.htm . Supports: Zalando Zurich 2024 report of a one-hour interview with a data scientist and a senior data scientist. Seen 2026-10-31. Snippet only.
- S6: https://jobrise.io/en/blog/switzerland-data-scientist-application-guide-2026/ . Supports: general 2026 guide saying Swiss data scientist interviews usually have three to four rounds (not first-hand). Seen 2026-10-31. Snippet only.
- S7: https://www.iamexpat.ch/career/finding-job-switzerland/swiss-cv . Supports: Swiss CV and application guidance as summarised across results (two pages, photo, cover letter, certificates, language of the advert). Seen 2026-10-31. Snippet only.
- S8: https://www.hays.ch/en/applicants/career-tips/application . Supports: recruiter application-document guidance; photo and certificate practice as summarised across results. Seen 2026-10-31. Snippet only.
- S9: https://upreer.ch/en/guides/applying-for-jobs-switzerland/ . Supports: commercial guide on Swiss application package, cover letter, numeric dates and references; sources differ on photo and references. Seen 2026-10-31. Snippet only.
- S10: https://www.datacareer.ch/blog/7/mapping-the-data-science-hotspots-in-switzerland/ . Supports: Zurich, Basel and Geneva as big data-science centres, Bern and Lausanne smaller, from June 2017 postings (dated). Seen 2026-10-31. Snippet only.
- S11: https://www.datacareer.ch/jobs/data-science-jobs/ . Supports: point-in-time listing snapshot, postings mostly in Zurich, Geneva and Lausanne. Seen 2026-10-31. Snippet only.
- S12: https://www.efinancialcareers.com/jobs/data-science-summer-analyst/in-suisse . Supports: finance-sector data science listings in Switzerland, with Zug appearing repeatedly across eFinancialCareers listings; employers named in results include UBS, Julius Baer, Zurcher Kantonalbank, Pictet. Seen 2026-10-31. Snippet only.
- S13: https://blog.lingoda.com/?p=76076 . Supports: guide to Swiss jobs for English speakers; international firms often work in English, German matters more at Swiss firms and in Zurich than Geneva (blog, with similar claims across other results). Seen 2026-10-31. Snippet only.
- S14: https://upreer.ch/en/interview/ . Supports: Swiss interviews punctual and formal, two to three rounds mid-level and three to five senior, case study or technical test, thank-you note. Seen 2026-10-31. Snippet only.
- S16: https://www.sem.admin.ch/sem/en/home/sem/sem.html . Supports: official SEM site; says it determines the conditions for entering Switzerland to live and work. Seen 2026-10-31. Snippet only.
- S17: https://www.sem.admin.ch/sem/en/home/themen/arbeit/links.html . Supports: SEM work-topic page of general resource links (title only; content not seen). Seen 2026-10-31. Snippet only.
- S18: https://interviewquery.com/interview-guides/swiss-re-machine-learning-engineer . Supports: prep-site guide; Swiss Re ML engineer process may include a take-home or case study, cognitive and personality tests, and can be long (not Swiss-location-specific). Seen 2026-10-31. Snippet only.
- S19: https://www.cleverprep.com/companies/ubs/data-scientist . Supports: prep-site guide describing a four-round UBS data scientist process including a take-home case study (proxy only). Seen 2026-10-31. Snippet only.
- S20: https://www.interviewquery.com/interview-guides/roche-machine-learning-engineer . Supports: prep-site guide; Roche ML candidates may present a case study or a past project (not Swiss-specific). Seen 2026-10-31. Snippet only.
- S21: https://www.michaelpage.ch/news/media-releases/ai-reshaping-swiss-recruitment-%E2%80%93-faster-candidates-employers . Supports: Michael Page Switzerland Talent Trends 2026, candidates adopting AI faster than employers. Seen 2026-10-31. Snippet only.
- S22: https://www.pwc.ch/en/insights/transformation/2026-ai-global-jobs-barometer-swiss-cut.html . Supports: PwC 2026 AI Jobs Barometer Swiss cut, AI skills becoming a hiring criterion. Seen 2026-10-31. Snippet only.
- S23: https://algorithmwatch.org/en/ai-in-recruiting/ . Supports: older AlgorithmWatch work (2021-2022) on AI in recruiting at large Swiss employers (older, snippet summary only). Seen 2026-10-31. Snippet only.
- S24: https://www.ge.ch/actualite/vous-etes-inscrit-au-chomage-utilisez-services-ligne-job-room-16-01-2025 . Supports: Geneva cantonal page naming Job-Room as the federal online platform for unemployment-insurance services (named only as a place to check). Seen 2026-10-31. Snippet only.
- S25: https://thelocal.ch/20261209/in-which-sectors-are-you-most-likely-to-find-a-job-in-switzerland-in-2027 . Supports: December 2026 hiring and cuts outlook. Seen 2026-12-24. Snippet only.

**Confidence and what to verify:** Thin. Verify the stages and language with the recruiter, whether a photo and certificates are wanted for that employer, and the current official rules on the SEM pages. Candidate reports are small, partly old and mostly for engineering roles.

