# Search Queries for Job Scraper

## Installed portal CLIs (primary for `/scrape`)

`/scrape` discovers every portal skill under `.agents/skills/*/SKILL.md` and runs its CLI first. Shipped country-agnostic CLIs include `linkedin-search` and `freehire-search`; Danish demos and any skill you add with `/add-portal` are included the same way. You do **not** need a matching `site:` line below for those CLIs to run.

**Active for this profile:** `linkedin-search` and `freehire-search`. The four Danish portals (Jobindex, Jobbank, Jobdanmark, Jobnet) remain **disabled** — the target market is Brazil (BR-local + cross-border remote), not Denmark. They cost nothing while disabled; flip `enabled: true` in their `SKILL.md` frontmatter if that ever changes.

`freehire-search` is a strong fit here: it is tech-focused, multi-market, and supports `--remote remote` plus `--region` facets directly.

The `site:` query templates in this file are the **WebSearch fallback** — for portals without a CLI, company career pages, or when a CLI fails.

**Language scope:** Working languages are English (C1) and Portuguese (native). English is the primary query language for the cross-border track; Portuguese queries cover the BR-local track (Priority 0) and international employers posting LATAM-eligible roles in Portuguese. **Spanish is not spoken**: a Spanish-required posting is a gate-3a skip. A posting requiring a language not declared in CLAUDE.md, as a job condition, is excluded before scoring — see `04-job-evaluation.md`'s Language Gate.

## Search Sites

Primary:
- **linkedin.com/jobs** — covered by the `linkedin-search` CLI. Use `--location "Remote"` and country-level locations (United States, United Kingdom, Germany, Spain, Portugal, Canada, Brazil), plus `--remote remote`.
- **freehire.me** — covered by the `freehire-search` CLI. Use `--remote remote` with `--region us,eu,latam,global`.
- **Open remote boards** (added 2026-10-20) — covered by `tools/remote_boards.py` (Python, no bun needed): **Remotive**, **Remote OK**, **Himalayas** (`country=BR`), **Working Nomads**, **Jobicy** (`industry=data-science`, plus `geo=latam`), **We Work Remotely** (all-jobs + management/finance RSS). Each is used under its published terms: credit the board and link back to its URL in every shortlist row; run once per `/scrape` (Remotive asks for at most 4 calls a day); no republishing. Results carry an `eligibility_hint` (`BR-listed` / `restricted` / `unstated`) from the board's location field. That is a lead, not a verdict: the posting body still decides gates 3c/3d.
- **RemoteHunter** (added 2026-10-20) — covered by `tools/remotehunter_session.py` in Tarik's own logged-in session (his decision; triage only, applications go through RemoteHunter's URL). Default title searches: analytics manager, business intelligence manager, analytics lead, head of analytics, senior data analyst. The site's location filter is US-oriented, so location gating happens in triage on each job's `employer_url`.
- **CODERS member board** (added 2026-10-20) — `app.coders.com.br/vagas`, Tarik's paid membership, read by `tools/coders_session.py` in his own logged-in session. Default searches: analytics manager, business intelligence, data analyst, analytics lead, head of data, analytics. Rows carry `location_scope` (brazil / latam / worldwide / unknown) and an `employer_url` to the original posting.
- **wellfound.com** — WebSearch fallback below.
Secondary (company career pages via Google):
- Direct Google searches with `site:` filters for known target companies

## Query Categories

**Organize by function, not job title.** The same work carries different titles across companies and markets. Each category below lists several plausible title variants rather than betting a whole tier on one string.

> ## ⛔ TWO RULES THAT OVERRIDE EVERYTHING BELOW
>
> **Rule A — "Remote" in a search filter is not evidence.** Both portals' remote flags return
> jobs that are not remote. Verified on 2026-08-25: a LinkedIn `--remote remote` search returned
> Range (McLean, VA), whose posting reads *"All of our positions follow an in-office schedule
> Monday through Friday"*; StoneX returned as remote but is *"Híbrido (4x/semana presencial)"*;
> Wise returned as remote but requires *"in office at least 3 days per week"*.
> **Never present a job as remote on the strength of the filter. Always fetch the posting with
> `detail` and quote the sentence that establishes the work arrangement.** If no such sentence
> exists, label it `remote: UNSTATED`, never `remote: yes`.
>
> **Rule B — channel priority (superseded 2026-10-16 by `job_filter_rules.md` §2).**
> Two tracks. Rank by *channel*, not by posting location.
>
> - **HIGH — BR-local at top payers.** Big-tech with a São Paulo office hiring locally
>   (Amazon/AWS, Google, Microsoft, Meta) and top fintechs/banks (Nubank, Itaú, BTG,
>   Mercado Libre, Inter, Stone). On-site/hybrid in SP is ACCEPTABLE here; do not block
>   on presence. Also HIGH: roles posted directly by the employer, and postings by
>   recruiters specialized in data/analytics/BI.
> - **Referral targets — always flag:** AWS/Amazon SP (contact Jaime; DATA roles only,
>   never SDE/FDE), 99/DiDi (Daniella), bp SP (UT Austin alumni; analytics/BI roles only).
> - **MEDIUM — cross-border remote.** International contract/PJ (LATAM/US) data roles and
>   genuinely global-remote companies hiring from Brazil. Verify US-listed all-remote
>   companies before rejecting (GitLab pattern).
> - **LOW / do not search actively:** the general LinkedIn feed, staffing reposts, dev
>   talent platforms (Strider, Revelo, Toptal: their buyer is software engineering),
>   US full-time at traditional companies (zero-effort shots only).
> - **Brazilian employers outside the top-payer list:** keep, but flag `comp: likely below
>   floor`. **Brazilian employer + PJ contract:** skip unless exceptional.
>
> The 2026-08-25 version excluded Brazilian-domestic employers outright. That is
> reversed: BR-local at top payers is now the highest-priority track.
>
> **Rule C — pagination, but LinkedIn must stay gentle.** A single page is a sample, not
> a search, so paginate, but per source:
> - **freehire-search / company ATS pages:** sweep pages until a page returns nothing new,
>   then dedupe by job id.
> - **linkedin-search (rebuilt account, ban risk):** at most **3 pages per query**, a pause
>   of **at least 20 seconds between calls**, and no more than **~15 LinkedIn calls per
>   `/scrape` run**. Prefer `--jobage 7` or `14` over deep pages. If a 429 appears, stop
>   LinkedIn for the run and continue on other sources.
>
> **Rule D — eligibility is a hard BLOCK, not a warning.** Fetch the posting body and **discard**
> anything that restricts residence or work authorisation to a region excluding Brazil. Block on:
> - "remote **within** the US / UK / Canada / EU / country"
> - "must reside in", "must be based in", "must be located in"
> - "authorized/authorised to work in", "eligible to work in", "right to work in", work permit
> - "no visa sponsorship", "not able to sponsor"
> - "only accepting candidates located in …", "US-based candidates only"
> - **any explicit list of accepted countries that does not include Brazil**
> - security clearance requirements
>
> For the **BR-local track**, a São Paulo / Brazil location from a Brazilian entity
> (CLT or local hire) is itself the positive evidence; on-site/hybrid is not a block.
>
> A cross-border posting passes **only on positive evidence**: "work from anywhere", "anywhere in the world",
> "globally distributed", "worldwide", "any country", an employer-of-record/contractor
> arrangement, or Brazil/LATAM named as an accepted location. Quote the sentence that cleared it.
>
> A posting with **no eligibility statement at all** is `UNSTATED` — hold it in a separate list.
> Never present UNSTATED as eligible; silence is not permission. Blocked postings are not shown
> at all, but record the blocking phrase in `seen_jobs.json` so they are never re-surfaced.

**Do NOT search the title "Analytics Engineer" as a primary term.** It is on Tarik's LinkedIn
headline, but in the current market it is a term of art for the dbt/Snowflake/Airflow stack —
the one area his CV does not cover. Searching it selects against him. Use it only in Priority 4.

### Priority 0: BR-local at top payers (São Paulo, on-site/hybrid OK) — added 2026-10-16

Highest-priority track per Rule B. **No `--remote` filter here** — presence in SP is acceptable.
Leadership level only on this track (no Associate/Junior Manager, no mid levels).
Data roles only: never SDE / Forward Deployed Engineer at big-tech.

**Company career pages first (direct employer postings, no LinkedIn cost):**
```
site:amazon.jobs "São Paulo" ("business intelligence" OR "data analyst" OR "analytics")
site:careers.google.com OR site:google.com/about/careers "São Paulo" analytics
site:jobs.careers.microsoft.com "São Paulo" ("data" OR "analytics" OR "business intelligence")
site:metacareers.com "São Paulo" analytics
site:nubank.com.br/carreiras OR site:boards.greenhouse.io/nubank analytics manager
"Itaú" OR "BTG Pactual" OR "Banco Inter" OR "Stone" "gerente" ("analytics" OR "dados" OR "BI") São Paulo
site:careers-meli.mercadolibre.com "São Paulo" analytics
site:bp.com careers "São Paulo" ("analytics" OR "business intelligence" OR "data")   # referral: UT Austin alumni
site:99app.com OR DiDi careers "São Paulo" data                       # referral: Daniella
```

**LinkedIn (gentle, Rule C caps):**
```
linkedin-search:  search -q "analytics manager" -l "São Paulo, Brazil" --jobage 14
linkedin-search:  search -q "business intelligence manager" -l "São Paulo, Brazil" --jobage 14
linkedin-search:  search -q "gerente de dados" -l "São Paulo, Brazil" --jobage 14
linkedin-search:  search -q "financial services analytics" -l "São Paulo, Brazil" --jobage 14   # risk-core roles are §4 skips
linkedin-search:  search -q "CRM analytics lead" -l "São Paulo, Brazil" --jobage 14
```

### Priority 1: Senior Data Analyst / Insights Analyst

Closest match to the actual toolkit: hands-on SQL, Python, Power BI/Tableau, senior IC.

**CLI (preferred) — Brazil/LATAM scoped, per Rule B:**
```
linkedin-search:  search -q "senior data analyst" -l "Brazil" --remote remote --jobage 21 --format table
linkedin-search:  search -q "insights analyst" -l "Brazil" --remote remote --jobage 21
linkedin-search:  search -q "senior data analyst" -l "Latin America" --remote remote --jobage 21
freehire-search:  search -q "senior data analyst" --country BR --remote remote --jobage 21 --format table
freehire-search:  search -q "data analyst" --region latam --remote remote --seniority senior,lead --jobage 21
freehire-search:  search -q "data analyst" --remote remote --seniority senior --region global --jobage 21
```

**WebSearch fallback — target the employment mechanics, not the word "remote":**
```
"senior data analyst" remote "hiring in Brazil"
"senior data analyst" remote "LATAM" -recruiter
"data analyst" remote "employer of record" Brazil
site:weworkremotely.com "data analyst" "worldwide"
site:remoteok.com "data analyst" "anywhere"
```

### Priority 2: BI Manager / BI Lead / BI Developer

Directly matches Power BI, Tableau, SSRS, the 1,600-user Tableau rollout and the BI Manager title history. This is the strongest *title* match on the CV and was under-searched in the first run.

```
linkedin-search:  search -q "business intelligence manager" -l "Brazil" --remote remote --jobage 21
linkedin-search:  search -q "business intelligence lead" -l "Latin America" --remote remote --jobage 21
linkedin-search:  search -q "business intelligence developer" -l "Brazil" --remote remote --jobage 21
freehire-search:  search -q "business intelligence" --country BR --remote remote --jobage 21
freehire-search:  search -q "business intelligence" --region latam --remote remote --seniority senior,lead --jobage 21

"business intelligence manager" remote "Latin America"
"power bi" "remote" "Brazil" senior -recruiter
```

### Priority 3: Analytics Manager / Senior Manager Analytics

Matches the current Afiniti scope. **Caveat to apply when scoring:** most of these require direct people-management, which Tarik deprioritized — flag the reports-vs-IC balance explicitly rather than scoring on title alone.

```
linkedin-search:  search -q "analytics manager" -l "Brazil" --remote remote --jobage 21
linkedin-search:  search -q "data analytics manager" -l "Latin America" --remote remote --jobage 21
freehire-search:  search -q "analytics manager" --country BR --remote remote --jobage 21
freehire-search:  search -q "data analytics manager" --region latam --remote remote --seniority senior,lead --jobage 21
```

### Priority 3b: Analytics Consulting / Solutions Engineering

Client-facing engagement work and building analytics capability from zero — the Evolve Analytics and Vancity pattern.

```
linkedin-search:  search -q "analytics consultant" -l "Brazil" --remote remote --jobage 21
freehire-search:  search -q "analytics consultant" --region latam --remote remote --jobage 21
freehire-search:  search -q "solutions engineer" --country BR --remote remote --seniority senior --jobage 21

"data consultant" remote contract "SQL" "Python" LATAM
```

### Known Brazil-friendly foreign employers (watchlist)

Confirmed on 2026-08-25 to post roles open to people resident in Brazil. Check their career pages directly — this is higher-yield than keyword search:

**brightwheel** (US, distributed) · **Coinbase** (posts explicit "Remote – Brazil") · **Alpaca** (team spans Brazil) · **Experian** (32 countries, Brazil ops) · **AB InBev** (Remote, Brazil) · **phData** (Brazil–Uruguay) · **Customer.io** ("Americas Remote") · **Ciklum** · **Nimble Gravity** · **AgileEngine** · **Nortal** ("Latin America – Remote") · **Farmers Insurance** (posts Brazil) · **Canonical** ("Home Based – Americas")

Employers verified as **hybrid/onsite despite appearing in remote searches**: **StoneX** (4 days/week office, São Paulo) · **Wise** (3 days/week office after 6 months, São Paulo) · **Range** (5 days/week office, McLean VA). Since 2026-10-16, SP hybrid is acceptable on the BR-local track, so StoneX and Wise SP roles are back in scope (still check level and comp floor); Range stays out (US on-site).

### Priority 4: Applied AI / LLM Pipeline Work (growth direction)

Wider net toward the FII Guia / Afiniti Intelligence line of work. Weaker title match today, strong and growing evidence — worth watching even if the hit rate is lower.

**Gate 3f warning:** "AI engineer" searches return mostly software engineering roles (production-grade software, React/TS/Go, Forward Deployed Engineer). Those are SKIP. Keep only analysis-automation / LLM-in-production roles whose buyer is analytics or the business.

```
linkedin-search:  search -q "AI engineer LLM" -l "Remote" --remote remote --jobage 14
linkedin-search:  search -q "applied AI analytics" -l "Remote" --remote remote --jobage 14
freehire-search:  search -q "LLM" --remote remote --category ml_ai --seniority senior --jobage 14
freehire-search:  search --category ml_ai --remote remote --region us,eu --jobage 14

site:linkedin.com/jobs "LLM" "evaluation" remote analyst
site:wellfound.com "AI engineer" remote
```

### Portuguese-language set (international employers hiring LATAM)

```
linkedin-search:  search -q "analista de dados sênior" -l "Brazil" --remote remote --jobage 14
linkedin-search:  search -q "engenheiro de analytics" -l "Brazil" --remote remote --jobage 14

site:linkedin.com/jobs "analista de dados sênior" remoto internacional
```

## Location Filter

**Two tracks (updated 2026-10-16).** Work authorization is Brazil only.

- **PASS (BR-local)** — São Paulo on-site, hybrid or remote from a Brazilian entity (CLT or local hire). Travel is fine. Weigh presence against challenge + comp; never block on it.
- **SKIP (BR-local)** — Brazilian employer on a **PJ** contract, unless exceptional (top payer, clearly above the R$29k/month floor).
- **PASS (cross-border)** — fully remote and explicitly hires from Brazil, LATAM, "anywhere" or globally, via contractor / PJ / EOR.
- **FAIL** — "Remote" restricted to a country or region other than Brazil. **The single most common false positive on LinkedIn.** Always read the eligibility line, never just the word "Remote".
- **FAIL** — on-site or hybrid outside São Paulo, or relocation required.
- **Time zone** — Americas (EST through PST) PASS; West Coast hours are a positive. **European core hours: SKIP unless a premium is stated.** APAC: FLAG.
- **NOTE** — always record the contract type (CLT / PJ / contractor / EOR). It drives the comp check.

## Gate Filters (from `job_filter_rules.md` §3 — apply on the posting body)

Do not search data science titles (Data Scientist, DS Manager/Lead): gate 3k skips them.

Skip with a one-line reason when the body shows: data science role (ML model development as the core) · Spanish required · exclusive/affirmative PcD posting · software-engineering role (SDE, FDE, React/TS/Go) · CPG trade/FMCG execution, US healthcare or deep pharma as the core · gambling/casino/betting, tobacco, defense/government · huge external form (TOTVS, Gupy, long Workday) for only a moderate fit.

## Language Filter

Working languages and levels are in CLAUDE.md's Languages table (Portuguese native, English C1 / IELTS 7.5). Apply `04-job-evaluation.md`'s Language Gate: a posting requiring a language not declared at all is excluded; a posting requiring a higher level in a declared language is flagged rather than excluded. Postings merely *written* in another language, that don't require it on the job, are fine. In practice Spanish-required roles are the likeliest exclusion — Spanish is not declared.

## Date Filter

Only include jobs posted within the last 14 days, or with an application deadline that has not yet passed. If a posting date cannot be determined, include it but flag as "date unknown".

## Seniority Filter

~20 years of experience. Track-dependent (updated 2026-10-16):
- **BR-local track:** leadership level, no step-down. Exclude Associate Manager, Junior Manager, mid levels and postings asking for 3–4-year minimums.
- **Cross-border remote track:** senior IC titles (Senior Data Analyst, Analytics Engineer, Analytics Lead, Staff) are expected and score normally. Exclude junior and mid-level.

## Adapting Queries

If the user specifies a focus area, select queries from the matching category and also generate 2-3 custom queries for that focus. For example:
- "/scrape fintech" -> Priority 2 queries + custom fintech-specific queries
- "/scrape llm" -> Priority 4 queries + custom AI-specific queries
