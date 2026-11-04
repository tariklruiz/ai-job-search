---
framework_version: 1.0.0
---

# Interview Preparation Guide

<!-- SETUP: STAR examples are personalized by running /setup based on your actual experience -->

## STAR Format

Structure answers as: **Situation** (context), **Task** (your responsibility), **Action** (what you did), **Result** (outcome).

Keep answers to 1-2 minutes. Be specific. End with what you learned or would do differently.

## STAR Candidates (Complete Manually)

> **6 stubs below.** Each Result is already quantified from your CV — those are facts, use them.
> What is missing is the texture only you have: what the constraint actually felt like, who
> pushed back, what you tried that failed first, what you would do differently. Fill the
> Situation / Task / Action lines in your own words before using these in an interview.

### 1. BV Financeira credit conversion model (predictive modeling at scale)
**Source:** CV — MIS Supervisor, BV Financeira (2014–2018)
**What happened:** Built SAS models predicting which approved credit applications would convert into signed contracts.
**Why it matters:** The single largest quantified business impact on your CV. Use for modeling depth, commercial impact, and "tell me about your most significant project".
**S/T/A/R stub:**
- Situation: *(What was wrong with conversion before? Who noticed?)*
- Task: *(Were you asked, or did you propose it?)*
- Action: SAS predictive modeling on approved-application data *(add: which features mattered, how you validated, how it reached the commercial team)*
- Result: **+1.3 p.p. conversion, R$279M incremental originations over 12 months**

### 2. FII Guia analyzer-judge pipeline (AI judgment, verification design)
**Source:** CV — Independent project, fiiguia.com.br
**What happened:** Built an agentic pipeline using Claude API extraction into strict JSON schemas, with an analyzer-judge loop verifying every figure against its source document under a governing rule of zero inference.
**Why it matters:** Your strongest technical-depth story and the best evidence for LLM roles. Use for system design, AI judgment, quality bars, and "tell me about something you built end to end".
**S/T/A/R stub:**
- Situation: *(Why did retail investors need this? What was wrong with existing sources?)*
- Task: *(Why did zero-inference become the governing rule? What went wrong without it?)*
- Action: Claude API + strict JSON schemas + analyzer-judge verification loop, Python/FastAPI, Node, Postgres, daily runs *(add: how the judge catches a bad extraction, what happens on disagreement)*
- Result: Covers every real-estate and agribusiness fund on B3, daily AI analysis on the 60 most traded, built solo *(add: users, accuracy, uptime if you track them)*

### 3. Evolve Analytics zero-cost BI stack (building under hard constraint)
**Source:** CV — Founder & Head of Analytics, Evolve Analytics
**What happened:** Built 8 complete BI environments for clients with no analytics function, at zero infrastructure cost as a hard client constraint — Google Sheets via the Sheets API as the serving layer instead of a paid warehouse.
**Why it matters:** Best "creative problem-solving under constraint" story, and your clearest 0-to-1 evidence. Use for resourcefulness, architecture trade-offs, and client management.
**S/T/A/R stub:**
- Situation: *(Why was the budget zero? Was that stated up front or discovered?)*
- Task: *(What would the "proper" solution have cost, and why was it off the table?)*
- Action: Python ETL from Oracle/MySQL/PostgreSQL and marketing REST APIs, Sheets API serving layer, Data Studio delivery, deployed to client infrastructure to run unattended *(add: what you traded away, where it strained)*
- Result: 8 environments deployed and handed over running unattended *(add: what happened after handover — did they last?)*

### 4. Vancity member reallocation (analytical rigor over the obvious answer)
**Source:** CV — BI Consultant, Vancity Credit Union
**What happened:** For a 5-branch consolidation, scored members by prior branch usage, tenure, balance and Haversine home-to-work distance rather than by proximity alone.
**Why it matters:** Shows you challenge the naive approach. Use for analytical judgment, stakeholder influence, and "tell me about a time you disagreed with the obvious solution".
**S/T/A/R stub:**
- Situation: *(Was proximity-only the default plan? Who proposed it?)*
- Task: *(How did you get permission to do it differently?)*
- Action: SQL + Python scoring on usage, tenure, balance, Haversine distance *(add: how you sold the more complex model)*
- Result: Optimized member distribution across a 5-branch consolidation *(add: retention or satisfaction outcome if known)*

### 5. Afiniti Intelligence quality bar (validating AI output, technical leadership)
**Source:** CV — Client Data Services Senior Manager, Afiniti
**What happened:** Own the analytical skill library behind Afiniti Intelligence; set the methodology and quality bar, validating LLM agent output against ground-truth SQL before release.
**Why it matters:** Directly relevant to any role deploying LLMs in production. Use for quality ownership, technical leadership, and "how do you know an AI system is right?".
**S/T/A/R stub:**
- Situation: *(What was at risk if the agent was wrong in front of a client?)*
- Task: *(Did you define the bar, or inherit it?)*
- Action: Dataset-agnostic analytical modules, ground-truth SQL validation before release *(add: a case where validation caught something real)*
- Result: *(add: release confidence, defect rate, scale across datasets and clients)*

### 6. ICRC people analytics across 96 delegations (sensitive data, remote delivery)
**Source:** CV — People Analytics & BI Specialist Manager, ICRC
**What happened:** Delivered 5 of 8 HR dashboards in Tableau covering turnover, D&I, compensation, recruitment and leaves across 96 delegations, with role-based access over sensitive people data. Ran the compensation equity analysis supporting renewal of the fair treatment certification.
**Why it matters:** Governance, sensitive data handling, and proof you deliver remotely into a distributed global org — directly relevant to remote-international roles.
**S/T/A/R stub:**
- Situation: *(Why did they need this? What was the certification at stake?)*
- Task: *(What made 96 delegations hard — data consistency? Access rules?)*
- Action: SQL + stored procedures on SQL Server/Azure, Tableau Server with scheduled extracts, role-based access, Python/scikit-learn equity analysis
- Result: 5 of 8 dashboards delivered; equity analysis supported renewal of the fair treatment certification

<!-- Aim to fully write out 4 of these before your first interview. Start with 1, 2 and 3. -->

## Common Tough Questions

> The answers below are **drafts built from your CV** — starting points, not scripts.
> Rewrite them in your own voice before an interview.

### "Why are you looking, given you're employed?" / "Why leave Afiniti?"
> Draft: "I'm not leaving something bad — I'm going after something specific. At Afiniti I've gone from running analytics engagements to owning the analytical skill library behind our AI platform, and that's the work I want more of: hands-on data and production LLM systems. I'm looking for a senior role where that's the core of the job rather than a portion of it, and where I'm working with an international team."
> **Avoid:** any criticism of Afiniti. You're moving *toward* something.

### "You don't have dbt / Snowflake / Airflow / Spark experience."
> Draft: "That's fair — I haven't worked in that stack. What I have is fifteen years of the fundamentals underneath it: SQL across five engines, ETL I've designed and deployed to run unattended in client infrastructure, and data reconciliation rigorous enough to determine pay-per-performance billing. I've picked up whatever tooling each engagement required. dbt is a modelling discipline I already practise, in a syntax I haven't used yet — I'd expect to be productive in weeks, not months."
> **This is your most likely objection.** Rehearse it until it's comfortable. Never claim experience you don't have. Consider `/upskill` to shrink the gap for real.

### "You're a Senior Manager — are you sure you want an IC role?"
> Draft: "Yes, and deliberately. I've managed — three analysts at Afiniti, a team plus interns at BV Financeira — and I'm good at it. But the work I'd choose is building and validating the systems themselves. I still ship SQL and Python through peer-reviewed pull requests at manager level because that's the part I don't want to give up. I'd rather be the senior person who builds than the one who reviews other people's builds."
> Expect this one often, given your titles. Have it ready.

### "Where do you see yourself in 5 years?"
> Draft: "Deeper in production AI systems, not further from the code. I'm doing the UT Austin GenAI post-grad through 2026 to formalize what I've been building anyway with FII Guia and Afiniti Intelligence. In five years I'd like to be the person a company trusts to design an AI analytics pipeline and prove it's correct — technical authority rather than headcount."

### "What's your biggest weakness?"
> Draft: "I over-invest in verification. On FII Guia I built an analyzer-judge loop that checks every extracted figure against its source document, on a zero-inference rule — that's genuinely more engineering than a hobby project needs. It comes from financial services, where a wrong number reaches a regulator. I've learned to ask what the cost of being wrong actually is, and to size the checking to that, instead of applying the maximum bar everywhere."
> Genuine, evidenced, with a real mitigation. Don't use a fake weakness.

### "How do you handle the time zone / working from Brazil?"
> Draft: "São Paulo is UTC−3, so I overlap a full morning with Europe and effectively a whole working day with the US. I delivered to Vancity in Vancouver and to the ICRC across 96 delegations, both remotely, so distributed work isn't new to me — I default to writing things down and being explicit rather than relying on being in the room."
> Also know your answer on **contract vs EOR vs direct employment** — it will come up.

### "Why this company specifically?"
> Customize per company. Must reference: specific projects, company values, market position, or team structure. Never give a generic answer.

## Questions You Should Ask Interviewers

### About the Role
- "What does a typical week look like in this role?"
- "What would success look like in the first 6 months?"
- "What's the biggest challenge the team is facing right now?"

### About the Team
- "How big is the team, and how do you divide work?"
- "What does the development/project lifecycle look like, from idea to production?"
- "How do you onboard new team members?"

### About Tech & Growth
- "What's your current tech stack for [relevant area]?"
- "Is there room to grow into more architectural or strategic decisions?"
- "How does the team stay current with new tools and methods?"

### About Culture (use these to prevent disappointment)
- "How would you describe the team culture?"
- "What does professional development look like here?"
- "Is there flexibility for remote/hybrid work?"
- "What's the balance between development/new projects and maintenance work?"
- "How would you describe the leadership style in this team?"
- "What do people who thrive here have in common?"

## Phone/Video Interview Tips
- Have STAR examples written out (use this file)
- Keep a glass of water nearby
- Smile when speaking (it changes your tone)
- Ask for clarification if a question is vague
- It's OK to take 5 seconds to think before answering
- End with: "Is there anything else you'd like to know about my background?"

## After the Application (Best Practice)

### Follow-Up Etiquette
- **Don't call to "stand out"** or to learn more about the role post-submission - this risks a negative impression
- If the employer specified a timeline, respect it and wait
- If no timeline was given and significant time has passed (2+ weeks), a brief call to ask about status is acceptable
- If you have genuinely new, relevant information to share, a short follow-up is fine

### Thank-You Notes
- When you receive any update (interview invitation, rejection, or status update), send a brief thank-you message
- Express appreciation for their time and the process
- Keep it short (2-3 sentences)

## Roleplay Guidelines
When the user asks for interview practice:
1. Ask which role/company to simulate
2. Start with easy warm-up questions ("Tell me about yourself")
3. Progress to role-specific technical questions
4. Include 1-2 behavioral questions using the competencies from the job posting
5. End with a tough question or curveball
6. After each answer, give brief feedback: what worked, what to sharpen
7. Suggest which STAR example would work best for each question
