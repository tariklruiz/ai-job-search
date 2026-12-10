# Chat kit: use the assistant in ChatGPT, Gemini, Claude, Instinct or Muse

No terminal, no install, no coding agent. You get the same evaluation, CV, cover letter, form and interview rules as the agent version, set up once as a custom assistant in the chat app you already use.

*Versão em português: [LEIAME.md](LEIAME.md).*

## What's in the kit

| File | What it is | Where it goes |
|---|---|---|
| [`instructions.en.md`](instructions.en.md) / [`instructions.pt.md`](instructions.pt.md) | Standing instructions (under 8,000 characters) | The assistant's **Instructions** box |
| [`knowledge/1-evaluating-postings.md`](knowledge/1-evaluating-postings.md) | Fit scoring, eligibility and language gates, effort calibration, warning signs, echo traps | Upload as a knowledge file |
| [`knowledge/2-cv-and-cover-letter.md`](knowledge/2-cv-and-cover-letter.md) | Writing rules, CV tailoring, page budget, cover letter structure | Upload as a knowledge file |
| [`knowledge/3-forms-and-interviews.md`](knowledge/3-forms-and-interviews.md) | Screening questions, form fields, interview prep, follow-up | Upload as a knowledge file |
| [`templates/fact-sheet.en.md`](templates/fact-sheet.en.md) | Empty fact sheet: the single source of your facts | Upload as a knowledge file |
| [`templates/application-log.en.csv`](templates/application-log.en.csv) | Empty application log | Keep it yourself (spreadsheet) |

Portuguese templates sit next to the English ones (`*.pt.*`). The knowledge files are in English; the assistant answers in your language.

## Set it up

Menu names change often. If a step doesn't match what you see, look for the feature named in bold.

### ChatGPT

Use a **Project** (instructions + files, available on most plans) or a **custom GPT** (Explore GPTs → Create; needs a paid plan to create).

1. Create the project or GPT and name it, for example "Job search coach".
2. Paste the contents of `instructions.en.md` (or `.pt.md`) into **Instructions**.
3. Upload the three `knowledge/` files and the fact sheet template.
4. For a GPT, turn on **Web search** and **Code interpreter** (the latter lets it produce DOCX files).

### Gemini

Use a **Gem** (Gems manager → New Gem).

1. Paste the instructions into the Gem's **Instructions** field.
2. Add the three `knowledge/` files and the fact sheet template as **Knowledge** files.
3. Save. To get a DOCX, export the answer to Google Docs and download it from there.

### Claude

Use a **Project** on claude.ai.

1. Paste the instructions into **Project instructions** (Set custom instructions).
2. Add the three `knowledge/` files and the fact sheet template to **Project knowledge**.

### Instinct, Muse and other assistants

Paste the instructions into the assistant's **standing or custom instructions**, then add the three `knowledge/` files and the fact sheet template wherever it accepts files. If it takes no files, paste the knowledge file you need into the chat when you need it (file 1 for evaluating a posting, 2 for the CV and letter, 3 for forms and interviews).

### No custom assistants, or no paid features

Start a new chat, paste the instructions as your first message, then attach the files. You will repeat this in every new chat, so the options above are worth it.

## First conversation

1. Paste or upload your current CV and say "build my fact sheet".
2. Answer its questions. Check every number and date: the fact sheet is the only source it will use.
3. Save the confirmed fact sheet as a file and **add it to the assistant's knowledge**, replacing the empty template. Chat assistants can't save files between chats, so whenever you correct a fact, it gives you the updated sheet and you replace the file.

## Everyday use

- **Triage:** paste a posting (text, not just a link) and ask "evaluate this". You get apply / apply with caveats / don't apply, with the reasons.
- **CV and letter:** "tailor my CV and write a cover letter for this role". It works from your fact sheet and gives you Markdown to paste into a single-column Word or Docs template, or a DOCX where the app can create files.
- **Forms:** paste the questions and character limits.
- **Interview:** "prepare me for an interview with [name, role] for this posting", then ask it to run a mock interview.
- **Log:** paste your log rows when you start; after each event it gives you the row to paste back.

It never applies or sends anything for you. You submit every application yourself.

## What the chat version can't do

The agent version (see the main [README](../README.md)) adds things a chat app can't do: daily scraping of job portals, deduplication across runs, ranking a whole batch, LaTeX CVs compiled and checked page by page, Gmail status sync and a tracker dashboard. Use the chat kit for one posting at a time.

## For maintainers

The `knowledge/` files are generated from `.claude/skills/job-application-assistant/`. Edit the source files, then run:

```bash
python tools/build_chat_kit.py
```

A test fails if the generated files are out of date or an instructions file passes 8,000 characters.
