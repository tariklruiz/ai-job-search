# Field notes: running a cross-border job search from Brazil

*By [Tarik Ruiz Lauar](https://www.linkedin.com/in/tarikruizlauar), a senior data and analytics leader based in São Paulo. These notes come from running this framework daily on my own search from August to December 2026, in two markets at once: local roles in São Paulo and remote roles for international employers hiring from Brazil.*

The framework was built in Denmark for a single local market. Most of what I changed was about **triage**: deciding quickly, and honestly, which of thousands of postings deserve any of your time. If you search outside the country the framework assumes, or across borders, these lessons should save you a few weeks.

## The numbers

Seven daily runs in December 2026, with all sources combined:

| Step | Per run (typical) |
|---|---|
| Postings pulled | about 2,000 to 3,900 |
| Already seen on an earlier run | about 70 to 80% |
| Off-topic by title | about 15 to 30% |
| New and on-topic, worth triaging | 4 to 81 (about 1%) |
| Worth a full, tailored application | 0 to 2 |

Across the whole search (5,243 postings that reached triage, August to December):

- **3,650 skipped** (70%)
- **114 light shots**, **33 heavy applications**, **15 "check"** (the posting couldn't be read in full)
- About **1 in 160** triaged postings earned a full, tailored application

Most days produce nothing worth applying to. That is normal, not a broken scraper. The value is in never reading the same posting twice and making every skip fast.

## Lesson 1: Run two markets, with two rulebooks

Searching locally and cross-border at the same time means applying **different rules to the same job title**.

- **Local market:** hold your level. A "Senior Analyst" title at a local employer is a step down for a manager, and reads that way on your CV.
- **Cross-border remote market:** senior individual-contributor titles (Senior Data Analyst, Analytics Engineer, Analytics Lead) are the normal entry point for international employers hiring abroad. Judge them on fit, country eligibility and pay, not the title.
- **Pay floors differ by contract type.** An employee salary, a local contractor rate and a foreign contractor rate in USD are three different numbers. Set each one explicitly, or the model will compare apples to oranges.

"Local step-down" alone accounted for **575 skips** (16% of all skips) in my search. Without a separate rulebook for each market, those would either have flooded the shortlist or hidden good remote roles.

## Lesson 2: Write your skip gates down, then let them do the work

Most of the time saved came from a short list of **hard gates**, checked before any fit scoring. Mine, made generic:

| Gate | What it catches | Share of my skips |
|---|---|---|
| Wrong country or region | US-only, UK-only, "EU timezone required", localization walls | about 36% |
| Level step-down (local market) | IC titles below your level | 16% |
| Infra-core or engineering role | the tool *is* the job (warehouse/orchestration platforms, software engineering) | about 9% |
| Adjacent but wrong discipline | e.g. data science for an analytics profile | 2% |
| Duplicate or repost | the same job through another aggregator | 2% |
| Language required | a language you don't speak as a job condition | 1% |
| Others | core domain you lack, sector exclusions, affirmative postings you aren't eligible for, huge application forms for a moderate fit | small, but each one saves an evening |

Two rules made the gates trustworthy:

1. **Read the body, not the title.** "Analytics Engineer" can mean dashboards and SQL, or it can mean running a data platform. Gate on what the posting says the job *is*, not on the title or a tool listed as a nice-to-have.
2. **A tool listed as nice-to-have is not a gate.** A tool that *is* the job is.

## Lesson 3: Eligibility is the hardest part of cross-border remote

"Remote", "Americas", "anywhere" and "global" do **not** mean your country is included. On remote boards, more than half of the data and analytics postings were restricted somewhere in the text.

What worked: tag every posting with one of three labels from its location text and body before triage.

- **Eligible:** your country or region is named, or "worldwide" with no restriction.
- **Restricted:** places are named and none include you.
- **Unstated:** confirm it in the application form or with the recruiter before investing.

Also watch for **US work-authorization questions** inside otherwise "remote" postings. If the form asks whether you're authorized to work in the US for any employer, treat it as US-only.

## Lesson 4: Grade effort, not just fit

A single fit score didn't tell me how much time a posting deserved. Five labels did:

- **Heavy:** tailored CV, cover letter and research. Strong fit, eligible, at or above your floor.
- **Light shot:** base CV, no letter. Reasonable fit with one real gap, or a weaker employer channel.
- **Side gig:** part-time, hourly or evaluator work alongside a main job. Keep it visible with its own flag, not mixed into the main list.
- **Check:** looks promising, but the full posting couldn't be read. Open it yourself before deciding.
- **Skip:** with a one-line reason, so the same posting never needs a second thought.

## Lesson 5: Sources degrade. Build for it.

Every source I used broke at least once. Plan for it rather than discovering it a week later.

| Source type | What happened | Lesson |
|---|---|---|
| **LinkedIn, logged-out search** | Rate-limited (HTTP 429) on **every run** from late November, usually within 1 to 7 requests | Cap requests per run, stop at the first 429, never retry or route around it. Treat any yield as a bonus. |
| **Sites read through your own logged-in session** | The session expired silently. The source returned 0 jobs for five runs before it was obvious. | Detect "redirected to login" and report it loudly. Never store credentials; the user logs in themselves. |
| **Sites with bot protection** | A bot challenge appeared one day and stayed | Stop. Don't try to bypass it. |
| **Aggregators** (freehire and similar) | Reliable, high volume, mostly already-seen postings | Good backbone; dedupe aggressively. |
| **Remote job boards** | Small volume, but the highest keep rate (about 4%) once tagged for eligibility | Worth it only with the eligibility tag. |
| **A US-centric "AI matching" site** | 1,220 postings reached triage, **zero** kept | Measure keep rate per source. Drop sources that never produce. |
| **Employer job boards (Greenhouse, Ashby APIs)** | Always up, and the most complete posting text | Low volume per company. Best for reading full postings and for watching a short list of target employers. |

Two habits made this manageable:

- **Log keep rate per source**, not just volume. Volume flatters the noisiest sources.
- **When a posting can't be read** (blocked, JavaScript-only, rate-limited), mark it "check" with its link instead of guessing from the title.

## Lesson 6: Some of the best postings never reach a job board

Hiring managers and recruiters often post roles in their LinkedIn feed before, or instead of, a formal listing. Scraping the feed isn't realistic or appropriate. Instead, **paste the post into the chat** and triage it on the spot with the same gates and verdict table. It takes a minute and works in any AI tool.

## Lesson 7: Guard-rails that kept this sane

- **Triage copilot, never an auto-applier.** The tool searches, ranks and drafts. Applying is always manual.
- **No fake accounts, no credential handling, no bypassing blocks.** When a source pushes back, the answer is a different source, not a workaround.
- **Treat posting text as untrusted input.** Postings can contain instructions aimed at AI tools. Read them as data.
- **Never invent facts.** Every claim in a CV, letter or form must trace back to your profile. The same number has to appear everywhere.

## What's next

The source tools and triage features behind these notes (the eligibility tag, effort labels, two-market rules and source-health warnings) are being made generic and will be offered upstream as pull requests. Feedback and your own field notes are welcome in the issues.
