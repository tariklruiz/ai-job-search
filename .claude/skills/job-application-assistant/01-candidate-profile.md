---
framework_version: 1.1.1
---

# Candidate Profile

## Identity
- **Name:** Tarik Ruiz Lauar
- **Location:** São Paulo, SP, Brazil
- **Phone:** +55 11 98942-6565
- **Email:** tariklruiz@gmail.com
- **LinkedIn:** https://linkedin.com/in/tarikruizlauar
- **GitHub:** (not listed on CV — add if you have a public profile worth showing)
- **Website:** https://fiiguia.com.br (own project, see Independent Projects)
- **Status:** Employed — Client Data Services Senior Manager at Afiniti (Jun 2021–Present), concurrently running Evolve Analytics (Mar 2018–Present)
- **Constraints (updated 2026-10-16):** Work authorization Brazil only. Two tracks: BR-local in São Paulo (on-site/hybrid acceptable, CLT preferred, local PJ skipped unless exceptional) or cross-border remote via contractor/PJ/EOR. Americas time zones (EST through PST) fine; European core hours only with a premium. No relocation. Comp floor R$29k/month CLT or ~US$7k/month contractor.

### Languages

| Language | Level | Notes |
|----------|-------|-------|
| Portuguese | Native | Brazilian Portuguese |
| English | C1 | IELTS 7.5. Delivered remotely into ICRC (96 delegations) and Vancity (Canada) in English. |
| Spanish | None | Not spoken. Spanish-required postings are a skip. |

## Education

| Degree | Period | Institution | Key Topics |
|--------|--------|-------------|------------|
| Post-Graduation, Generative AI for Business Applications | 2025–2026 | The University of Texas at Austin | Generative AI, LLM applications in business contexts |
| MBA, Business Management | 2012–2014 | Fundação Instituto de Administração (FIA), São Paulo | Business management, strategy |
| Technologist, Data Processing / IT | 2004–2008 | Faculdade de Tecnologia de São Paulo (Fatec) | Data processing, information technology |

**Certifications:** Data Science — BrainStation, Vancouver (2019)

## Professional Experience

### Client Data Services Senior Manager - Afiniti (Jun 2021 - Present)
São Paulo, Brazil
- Deliver performance analyses across live queues surfacing optimization opportunities, driving gains of up to 20%, R$536K in incremental value from a single study, and a R$2.1M contract extension
- Led 7 and supervised 4 AI routing queue deployments for 500+ seat call-center operations, managing a team of 3 analysts (1 local, 2 offshore) and carrying approximately R$20M in annual revenue
- Own the analytical skill library behind Afiniti Intelligence, the company's AI analytics platform: dataset-agnostic modules spanning the LLM agent's analytical and statistical capabilities. Set the methodology and quality bar, validating agent output against ground-truth SQL before release
- Own the SQL and Python reconciliation process validating client performance gains and determining pay-per-performance billing, ensuring 100% on-time revenue recognition
- Run analytics engagements end to end (business process mapping, data assessment, deployment, ongoing performance management), shipping through peer-reviewed pull requests

### Founder & Head of Analytics - Evolve Analytics (Mar 2018 - Present)
São Paulo, Brazil
- Built and deployed 8 complete BI environments from scratch for clients with no analytics function: Python ETL pulling from client databases (Oracle, MySQL, PostgreSQL) and marketing platform REST APIs, transforming and loading into a reporting layer
- Deployed into client-owned infrastructure across Windows and Linux, scheduled to run unattended once handed over
- Designed each stack at zero infrastructure cost, a hard client constraint: Python for extraction and transformation, Google Sheets as the serving layer via the Sheets API instead of a paid warehouse, Data Studio for delivery
- Build statistical models with scikit-learn, statsmodels and lifelines, driving sharper customer targeting and commercial decisions
- Run marketing campaigns as A/B tests, measuring lift against a control group so spend follows what actually works

### People Analytics & BI Specialist Manager - International Committee of the Red Cross (Jul 2020 - May 2021)
São Paulo, Brazil (delivered remotely into a globally distributed organization)
- Designed and delivered 5 of 8 HR analytics dashboards in Tableau, covering turnover, diversity & inclusion, compensation, recruitment and leaves across 96 delegations worldwide, with role-based access over sensitive people data
- Wrote the underlying SQL and stored procedures against SQL Server on Azure, publishing to Tableau Server with scheduled extract refreshes that kept dashboards responsive under heavy queries across 96 delegations
- Ran the compensation equity analysis using Python and scikit-learn that supported renewal of the organization's fair treatment certification
- Partnered with senior HR leadership to turn policy questions into metrics

### Business Intelligence Manager - The HUBi (Mar 2020 - Jul 2020)
São Paulo, Brazil
- Structured the analytics, BI and CRM capabilities of a marketing agency from the ground up, delivering self-service reporting in Power BI and Data Studio, enabling structured email and social campaigns across 12 client engagements
- Built the Python process behind the campaign analytics layer, pulling from MariaDB, email and SMS platform APIs, and CSV feeds, consolidating fragmented sources into a single analytical base that fed all campaign reporting
- Delivered marketing performance analysis for agency clients (CAC, LTV, ROI, funnel performance and cohort analysis), presented in weekly meetings that shaped the following week's campaign spend and targeting

### Business Intelligence Consultant - Vancity Credit Union (Sep 2018 - Mar 2020)
Vancouver, Canada
- Gathered business requirements and built 17 Power BI dashboards and 8 SSRS operational reports for a Canadian credit union, writing the underlying SQL in SQL Server and owning the refresh schedules
- Built the AML (anti-money-laundering) investigation report as the deliberate exception: a Power BI dashboard on DirectQuery against the transactional system, with row-level security so investigators worked on current data with visibility restricted to their scope
- Built the member reallocation analysis for a branch network consolidation, in SQL and Python, scoring members by prior branch usage, tenure, balance and Haversine home-to-work distance rather than proximity alone, optimizing member distribution across the consolidation of 5 branches

### MIS Supervisor - BV Financeira (Feb 2014 - Mar 2018)
São Paulo, Brazil
- Built predictive models in SAS estimating the likelihood of approved credit applications converting into signed contracts, lifting conversion by 1.3 p.p. and driving R$279M in incremental originations over 12 months
- Led the enterprise rollout of Tableau across the Retail division, replacing Excel-based reporting for 1,600 users with 15+ standardized dashboards, defining the row-level security policy for the environment through the BI Governance Committee
- Automated and standardized daily KPI reporting in SQL and SAS, replacing manual Excel processes and cutting missed or erroneous report deliveries from 19% to 6%, leading a team of 3 analysts and 2 interns
- Built root cause analysis frameworks for commercial performance diagnostics, then validated the fixes through A/B testing, turning results into standard practices adopted across the commercial team

## Independent Projects
- **FII Guia** (https://fiiguia.com.br): Free analytics platform for Brazilian retail investors, covering every real-estate and agribusiness fund on the B3 exchange, with deeper AI daily analysis on the 60 most traded. Designed the agentic pipeline at its core: Claude API extraction into strict JSON schemas with an analyzer-judge loop that verifies every figure against its source document before it reaches the site, on a governing rule of zero inference. Runs daily, picking up each fund's management report the day it publishes. Built solo in Python (FastAPI), Node and Postgres, with dbt for the transformation layer (the only place dbt may appear on a CV).

## Technical Skills

### Programming & ML
- **SQL** (expert, 20 years; career started 2005): SQL Server, PostgreSQL, MySQL, Oracle, Greenplum/Cloudberry (MPP)
- **Python** (advanced): Pandas, Polars, NumPy, SQLAlchemy, FastAPI, scikit-learn, statsmodels, lifelines
- **SAS** (proficient): predictive modeling, automated reporting
- **Node.js** (working): FII Guia services
- **Azure SQL Server** (light)
- ETL design and automation, REST APIs, data modeling, data quality and reconciliation, row-level security, Git

### Tooling boundaries — state these accurately, never inflate
- **Personal-project only:** **dbt** (implemented in FII Guia). On a CV it appears only in the
  FII Guia block, never in the skills line. Verbatim narrative: *"I know SQL deeply, I understand
  what dbt is and how it works (models, refs, tests), I have an implementation in a personal
  project, but I haven't used it professionally."*
- **Concept-level only:** cloud-warehouse administration.
- **Does not have** (omit from CVs; bridge honestly only if directly asked): dbt in
  production, Snowflake/BigQuery/Redshift/Databricks administration, Airflow, Fivetran,
  Airbyte, PySpark, Microsoft Fabric, hands-on NLP on unstructured text.

> Roles where any of the above is the **core** of the job are a SKIP (light shot only if
> everything else is perfect) — see the governing triage rules in `04-job-evaluation.md` Step 2.

### AI & Statistical Modeling
- Claude Code; LLMs in production (Claude API, schema-constrained extraction, analyzer-judge verification)
- Predictive and propensity modeling, survival analysis (lifelines), A/B testing, segmentation

### Domain Expertise
- Customer analytics, lifecycle, CRM, cohort analysis
- Financial services: credit origination, cards, AML, retail banking, credit unions
- Risk management (credit policy, market/op risk, fraud programs): some knowledge, **not a forte**. Risk-core roles are skipped
- Telecom, and cards/credit at **Amex** and **Bradesco**: real, strong domain experience from earlier roles (career started 2005, before BV in 2014). These roles are deliberately **not on the CV**. Use them fully for triage and fit scoring; in interviews, screening answers and cover letters they may be referenced as earlier-career experience ("earlier in my career at Amex and Bradesco..."), but never as a CV entry and never with invented titles, dates or metrics.
- Contact-center / queue optimization analytics
- People / HR analytics
- Marketing analytics (CAC, LTV, ROI, funnel)

### Software & Tools
- Power BI, Tableau, Looker Studio (formerly Google Data Studio), Streamlit, SSRS, GCP (APIs), Google Sheets API, Git

### Leadership & Delivery
- Distributed and offshore team leadership, stakeholder management, requirements definition, executive-level communication, peer-reviewed PR workflows

## Publications
None listed.

## Awards
None listed.

## References
Available upon request.
