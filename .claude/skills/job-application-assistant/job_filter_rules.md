# Job Filter Rules — Tarik Ruiz Lauar

Updated 2026-10-16 from `Tarik_Job_Search_Directives.md`, merged with the earlier
triage rules distilled from manual review of dozens of data/BI/analytics postings.
Where the two conflicted, the 2026-10-16 directives win. Feeds `/rank`, `/scrape`
and `/apply` through the governing section of `04-job-evaluation.md`.

Governing principle: **"I apply, they validate."** Never self-eliminate on a soft
signal, never lie to pass, never fabricate a skill. A gap is declared, not invented.
Omission of an unasked gap is legitimate. Lead with real strengths.

---

## 0. GUARD-RAILS (non-negotiable)

- **Triage copilot, not auto-applier.** The agent may search, rank, explain fit and
  DRAFT materials. It must NEVER submit an application, fill and send a form, or
  click Easy Apply. Applying is always a manual human decision (also protects the account).
- **LinkedIn scraping must be gentle.** The account was rebuilt; aggressive scraping
  risks a ban. Low volume, pauses between calls, no deep pagination sweeps on LinkedIn.
  Prefer boards with an API or that tolerate automation (freehire, company ATS pages).
  Budget: at most 15 guest-API calls per run, counting search pages AND posting-body
  lookups (2026-11-03 split: 12 search calls = 8 BR-local + 4 FP track, so up to 3
  lookups). Stop on the first 429.
- **Honesty.** Never suggest inflating experience, a tool or a domain. Drafts are
  always truthful.

---

## 1. TARGET PROFILE (for the ranker)

- Senior Data & Analytics, ~20 years (career since 2005), São Paulo/Brazil. **Hands-on technical leader**,
  not a pure people-manager.
- **Center of gravity:** BI/analytics leadership + analysis + business translation +
  applied analytics methods (A/B, cohorts, segmentation) + AI in production (LLM pipelines,
  analyzer-judge verification).
- **Strong domains:** financial services / credit / cards (BV, Amex, Bradesco),
  CX / customer analytics, CRM / lifecycle / segmentation, telecom.
  Amex, Bradesco and telecom are earlier-career roles (pre-2014) that are no longer on
  the CV: score them as real domain strength, cite them only as earlier-career experience.
- **Tools:** SQL (strong), Python (Pandas/Polars), Power BI, Tableau, Looker Studio,
  GCP (APIs), Claude API / LLM in production.
- **Languages:** fluent English (IELTS 7.5), native Portuguese. **No Spanish.**
- **Work authorization:** Brazil only. Cross-border work is remote via contractor/PJ.

---

## 2. CHANNELS — prioritize what converts

Evidence: every process that advanced came from warm/direct contact or from a
recruiter sourcing specifically for data/analytics. ZERO came from a self-serve dev
marketplace or from scrolling the feed.

- **HIGH:**
  - Referral / network (a referral skips the ATS).
  - Recruiters and firms specialized in data / analytics / BI.
  - Big-tech with a São Paulo office hiring LOCALLY (Amazon/AWS, Google, Microsoft,
    Meta; CLT/PJ Brazil, no wall).
  - Roles posted directly by the employer for the role.
- **MEDIUM:**
  - International contract/PJ (LATAM/US) for data/analytics roles.
  - Genuinely global-remote companies that hire from Brazil. Verify before rejecting
    a US-listed all-remote company: some (e.g. GitLab) hire in many countries and the
    US salary range is only a compliance reference.
  - **FP track playbook (2026-11-03).** The target is an international employer that
    hires Brazil residents remotely, usually as a contractor paid in USD. Search by
    *leadership title + remote filter + Brazil/LATAM location*; don't use generic
    "remote Brazil" phrases, which surface support/sales roles. Before spending
    effort, confirm two things from the posting: (1) Brazil eligibility (country list,
    "remote LATAM/Brazil/worldwide", or a Portuguese-language requirement, which
    signals Brazil hiring) and (2) the pay model ("paid in USD", "international/
    independent contractor", USD salary). Both confirmed and pay in the US$6–7.5k/month
    band ranks it with the strongest BR roles. Unconfirmed eligibility belongs in the
    key-risk column.
- **LOW / avoid:**
  - The general LinkedIn feed (noise, staffing reposts).
  - Dev talent platforms (Strider, Revelo, Toptal). Their buyer is SOFTWARE ENGINEERING;
    a data profile is a minority there and skews to data engineering. Passive inbound
    from these did not convert.
  - US full-time at traditional companies (the auth wall fires before merit).
- **Active referral targets** (flag any matching posting with the referral angle):
  - **AWS / Amazon SP** — contact: Jaime. DATA roles only, never SDE/FDE.
  - **99 / DiDi** — contact: Daniella.
  - **bp SP** — UT Austin alumni network. Use it for bp analytics/BI roles; bp's
    trading-risk roles are risk-core (§4 SKIP).

---

## 3. AUTO-SKIP GATES (check BEFORE analyzing fit)

Any hit → SKIP with a one-line reason naming the gate.

### 3a. Spanish required
Spanish as a job condition ("Spanish fluency", "español avanzado", "bilingual
English/Spanish") → skip. A posting merely *written* in Spanish whose role works in
English/Portuguese passes.

### 3b. Affirmative / exclusive PwD posting
"Vaga exclusiva / afirmativa para pessoas com deficiência (PcD)" → not eligible, skip.

### 3c. US work-authorization wall
"US citizen / permanent resident", "authorized to work in the US", "no sponsorship",
E-Verify, W2-only, US-based only. At most a **zero-effort light shot** (base CV),
never a heavy apply. Confirmed kills: CFGI ("unable to sponsor"), Group 1001.
- **Form-level wall:** if the location field only offers US states, do NOT fake a
  state. Use an "Outside US" option if present, or route to a direct message to the
  recruiter disclosing location ("the form only allowed US states; I'm in Brazil,
  Americas time zones, open to contractor").

### 3d. Other localization walls
"Remote within <country>", "based in Canada/Poland/UK", country-specific right-to-work
for a country other than Brazil → skip. Also: "Remote US only", "US only", "US-based
only", "EU/EEA residents only", "must be based in Europe/EMEA" → skip.
- **"Americas only" is ambiguous** (often means US + Canada). Do not skip on it; flag
  `check: Americas = BR?` and read the form or careers page before any effort.
- **Positive eligibility signal (added 2026-10-28):** "remote LATAM / Latin America /
  Brazil / South America / worldwide / work from anywhere" in the posting. A bare
  "Remote" without one of these (or a stated country list incl. Brazil) is unconfirmed
  eligibility: say so in the key-risk column, never assume Brazil is allowed.

### 3e. Local PJ (Brazil)
Brazilian employer hiring as PJ → worst quadrant (no CLT stability, no USD premium,
needs a gross-up). Skip unless exceptional (top payer, clearly above floor).

**Exception: side gigs (2026-10-22).** Part-time, on-demand, hourly or project-based
engagements meant to run alongside a main job are **not** filtered out by this gate or
by §6 comp. Keep them in the shortlist with an explicit **`SIDE GIG`** heads-up in the
verdict (e.g. `LIGHT SHOT · SIDE GIG`) and note hours, rate (if stated) and in-person
requirements. Fit is still judged on the other gates (domain, level, language, sector).

### 3f. Software engineering role
SDE, Forward Deployed Engineer, "production-grade software", React/TS/Go, SWE rigor
as the core → wrong buyer, skip. LinkedIn "high match" on these is keyword noise.

### 3g. Core domain he lacks
Skip when one of these is the CORE of the role (adjacent is fine):
CPG trade / FMCG execution (sell-in/sell-out, perfect store, planogram),
US healthcare, deep pharma.

### 3h. European timezone as the norm
European core hours (pre-dawn check-ins from SP) without a premium → skip.
Americas (EST through PST) is fine.

### 3i. Hard-skip sectors
Online gambling / casino / betting, tobacco, defense / government contractors
(clearance and citizenship).

### 3j. Huge external form for a moderate fit
TOTVS, Gupy, long Workday flows for only a moderate fit → skip. Signals: "Promoted by
hirer" + "Responses managed off LinkedIn". Check the application channel and contract
type (CLT vs PJ) early. Strong fits justify the form.

### 3k. Data science roles (added 2026-10-16)
Data Scientist / Data Science Manager / Data Science Lead / Applied Data Science /
ML Scientist roles → skip, at any level and at any employer (big-tech and top payers
included). These roles demand extensive statistical and ML depth (model building,
productization, hypothesis-heavy inference) that he does not have. Read the body, not
the title: an "Analytics" role whose core is ML model development is also a skip, and a
"Data Scientist" title whose body is really BI / reporting / analytics is fine. A role
that only *uses* A/B tests, cohorts or segmentation as part of analytics work is not a
data science role.

---

## 4. FIT — SCORING AXES

### GO (heavy apply if no-wall + strong fit)
- Data / Analytics / BI **Lead or Manager** (strategy + hands-on + leadership +
  business translation).
- Financial services / credit / cards ANALYTICS: BI, MIS, origination and conversion
  funnels, portfolio reporting, customer/CRM analytics inside banks and fintechs.
- CX / customer analytics / churn-retention / NPS tied to business.
- CRM / lifecycle / segmentation / LIFECYCLE marketing analytics (not paid-media ops).
- Experimentation / incrementality / A/B.
- Applied AI / analysis automation / LLM in production.

Also home turf (real experience, proceed normally): regulated/compliance (AML, tax,
insurance), operational / contact-center analytics, people / HR analytics (ICRC).

**Corrections that stay in force — these are STRENGTHS, not gaps:**
- **CX measurement.** Afiniti IS a CX company (AI applied to contact centers).
- **Churn / retention / renewal-risk / cohort modeling = survival analysis.** Churn is
  the complement of the survival function, retention cohorts are Kaplan-Meier curves,
  renewal risk is hazard modeling. He has it (lifelines, statsmodels). SaaS vocabulary
  (MRR/ARR/GRR/expansion) is a vocabulary gap, never a competence gap. Lead with
  Afiniti + the BV predictive credit model.

### STRETCH (light shot, base CV only; he declares the gap narrative himself)
- ACQUISITION / paid-media operational marketing (CTR/CPC/ROAS, ad platforms, SEM,
  MTA, MMM). He understands and analyzes it; the operational levers he would ramp on.
- Transformation-layer modeling (dbt / upstream pipeline) when it is a part of the
  role, not 70% of the core.
- Adjacent-but-not-his domain (e.g. wealth / asset management): the financial base
  transfers, the specifics he ramps.
- Pure product-feature analytics, e-commerce as core, Trust & Safety, hands-on NLP on
  unstructured text as a core requirement.

### SKIP or weak light shot
- 70%+ of the core is data engineering / upstream pipeline building.
- **Risk management as the core** (added 2026-10-16): owning credit policy / underwriting /
  limits / collections strategy, market risk, operational risk / GRC, fraud and KYC programs,
  model-risk validation, PDD/provisioning. He has some risk knowledge but it is not his forte.
  Skip, or at most a weak light shot when the role is mostly analytics/BI with a risk flavor.
  Financial-services ANALYTICS stays GO (see above).
- Core domain he lacks (§3g).

---

## 5. INFRA FILTER (modern stack)

- dbt / Snowflake / BigQuery / Redshift / Databricks / Airflow / Spark / Fivetran /
  Airbyte / Fabric + medallion as **CORE or hard requirement** → skip, or a light shot
  if everything else is perfect.
- The same tools as **"nice to have" / "a plus" / "or similar" / a broad "or" list he
  covers one of / absent** → his, engage.
- An "Analytics Engineer" title whose body centers on dbt + cloud warehouse +
  orchestration is an infra role → §5 core rule applies.
- **dbt is the only real gap-of-record.** Official narrative (verbatim, for interviews
  and screening answers): *"I know SQL deeply, I understand what dbt is and how it works
  (models, refs, tests), I have an implementation in a personal project, but I haven't
  used it professionally."* On the CV, dbt appears ONLY in the FII Guia personal-project
  block, never in the skills line.
- **Years-of-tool rule:** don't self-eliminate on "X years of tool Y" (the number is
  usually fiction; dbt shipped in 2016). The flexibility is about the NUMBER: if the
  tool is the core of the role, the core rule still decides.

### His actual stack (for the matcher)
- HAS: SQL (20y), Python (Pandas, Polars, NumPy, SQLAlchemy, FastAPI), Power BI,
  Tableau, Looker Studio (Data Studio), GCP (APIs), Greenplum/Cloudberry (MPP),
  Azure SQL Server (light), SAS, scikit-learn, statsmodels, lifelines, A/B testing, Git,
  Claude Code daily, Claude API / LLM pipelines with analyzer-judge verification.
- Personal-project only: dbt (FII Guia).
- Does NOT have: dbt in production, Snowflake/BigQuery/Redshift/Databricks admin,
  Airflow/Fivetran/Airbyte/PySpark, Microsoft Fabric, hands-on NLP on unstructured text.

---

## 6. COMPENSATION

- **Anchor on his number; never below the floor.**
- **Floor:** R$29k/month CLT, or the PJ equivalent with a ~25–35% gross-up.
- **US contractor:** target ~US$7k/month (absorbs FX); US$6–7.5k is the typical band.
- **BR-local:** only top payers clear the floor: big-tech SP (Amazon/AWS, Google,
  Microsoft, Meta) and top fintechs/banks (Nubank, Itaú, BTG, Mercado Libre, Inter,
  Stone). Others = likely comp wall; flag rather than heavy-apply.
- In Brazil the range is rarely in the posting; it surfaces at the HR screen. Arrive
  ready to anchor.
- An "exceeds budget" rejection means a low-budget client, not a mistake. Do NOT
  lower the number by reflex.

---

## 7. WORK MODEL AND TIMEZONE

- **Local / no-wall (Brazil):** on-site and hybrid in São Paulo are ACCEPTABLE,
  weighed against challenge + comp. Not a hard stop. Travel is fine.
- **Cross-border remote:** Americas time zones (EST through PST) are fine; West Coast
  hours (SP afternoon/evening) are a lifestyle positive. European hours only with a
  premium (§3h).
- Note the contract mechanics on every posting: CLT, PJ, international contractor, EOR.

---

## 8. LEVEL

- **BR track (leadership):** no step-down. Skip "Associate Manager", "Junior Manager",
  3–4-year minimums and mid levels.
- **Remote / cross-border track:** an IC title (Senior Data Analyst, Analytics Engineer,
  Analytics Lead) is expected, NOT a downgrade. Score it normally. Since 2026-11-03
  (his call) this also covers **Senior Analyst** titles (Senior Data/BI/Analytics/
  Marketing Analyst) and **Associate** titles (Associate, Associate Manager/Director)
  at international employers. Judge them on fit, Brazil eligibility and pay (§6:
  US$6–7.5k/month target), not on title. The BR-track no-step-down rule still applies
  to Brazilian employers.

---

## 9. READING THE POSTING

- **Read the BODY, not the title or the "match %".** Recruiters mislabel; if the body
  is another profession or domain, discard. LinkedIn match % is not predictive.
- Separate a **vocabulary gap** (learns fast, not disqualifying) from a
  **domain / real-experience gap** (competes at a disadvantage).
- Check early: location/model, contract type (CLT/PJ/contractor), application channel,
  required language.
- **Legitimacy:** before sending a CV to a loose recruiter post (personal Gmail, hidden
  company, typo domains), verify the recruiter and company are real.

---

## 10. TRIAGE OUTPUT FORMAT (per role)

- **Market:** `BR` (position based in Brazil, local hire: CLT/local contract, incl.
  multinationals' Brazil offices) or `FP` (foreign position: cross-border remote for a
  foreign employer, contractor/PJ/EOR). Show it as a column in every shortlist table.
- **Verdict:** `HEAVY APPLY` / `LIGHT SHOT` / `SKIP`. Append `· SIDE GIG` for
  part-time/on-demand engagements (§3e exception) so the heads-up is explicit.
- **Reason:** if SKIP, one line naming the gate. If heavy/light, fit + 1–2 honest risks.
- **Terms to mirror in the CV:** the posting's exact vocabulary, for ATS.
- **Gate flags:** wall, language, domain, level, comp, contract type.
- **Action:** heavy (tailored CV + cover) only for no-wall + strong fit; light shot =
  base CV; add the referral angle if a §2 network contact applies.

Order of evaluation: §0 guard-rails → §3 gates → §5 infra → §4 fit axes → §2 channel
weight → §8 level → §6 comp → output. A §3 gate always vetoes a high fit score.

---

## 11. OUTPUT RULES FOR DRAFTED CVs / COVERS

- Never fabricate a skill or experience. Gaps stay visible, never keyword-stuffed.
- Omission of an unasked gap is fine; answer direct closed questions honestly
  (visa / work-authorization dropdowns).
- Attribution discipline: distinguish what he BUILT hands-on (BV MIS SAS models,
  Evolve pipelines, the BV predictive credit model) from what he LED (BV CRM team:
  led, did not personally build the propensity models).
- No em dashes anywhere. Spell things out. English deliverables unless the posting
  is Portuguese-language for a BR-local role.
