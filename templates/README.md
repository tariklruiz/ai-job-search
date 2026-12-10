# Custom Templates

This folder holds user-registered templates (LaTeX, Typst, or any other toolchain with a declared compile command), managed by the `/add-template` command. The framework works out of the box with its stock templates (moderncv for CVs, `cover.cls` for cover letters).

One example ships here: [`cv/single-column-ats/`](cv/single-column-ats/), a single-column CV ported from a Word document. It is registered but not active; `/add-template --use single-column-ats` switches to it.

## Layout

```
templates/
├── cv/
│   └── <template-name>/
│       ├── template.<ext>  # Profile-agnostic skeleton ([PLACEHOLDER] tokens), e.g. template.tex or template.typ
│       ├── TEMPLATE.md      # Manifest: source extension, compile command, fonts, page limit, style rules, pitfalls
│       ├── *.cls / *.sty    # Custom class/style files, or Typst packages (if the template needs them)
│       └── fonts/           # Bundled font files (if not using system fonts)
└── cover_letters/
    └── <template-name>/
        └── (same layout)
```

## How it works

- `/add-template` interviews you for the template's instructions (source extension, compile command, fonts, style rules, page limit), stores the files here, and runs a mandatory test compile before registering anything.
- Activating a template adds a managed block to `05-cv-templates.md` or `06-cover-letter-templates.md`, which is what `/apply` reads when drafting and compiling — no other wiring needed.
- `/add-template --list` shows registered templates; `/add-template --use <name>` switches; `/add-template --use default` reverts to the stock templates.

Templates are stored with `[PLACEHOLDER]` tokens instead of personal data, so they are safe to commit and share.

## Porting your own CV's layout

When your CV has its own design (fonts, colours, heading rules, a headline line, a page size other than A4), `/setup` offers to keep it instead of switching you to the stock template. Keeping it means porting the layout to LaTeX once and registering the port here. The steps, which [`cv/single-column-ats/`](cv/single-column-ats/) followed:

1. **Keep the original.** The source document stays in `documents/cv/`, which git ignores, so the design is always recoverable and never published by a public fork.
2. **Read the design from the file, don't guess it.** For a `.docx`, the page size and margins are in `word/document.xml` (`w:pgSz`, `w:pgMar`, in twips: 1440 per inch), and fonts, sizes (half-points) and colours are on the runs and styles. Check which font the runs actually use: the theme font is often unused.
3. **Use a metric-compatible font** so lines break where they did in Word: Calibri → Carlito, Cambria → Caladea, Arial → Liberation Sans, Times New Roman → Liberation Serif, Helvetica → TeX Gyre Heros. All are free.
4. **Split LAYOUT from CONTENT.** Geometry, fonts, colours and a small set of macros (`\cvname`, `\cvsection`, `\cvjob`, ...) go above a `%% CONTENT` banner comment; the CV itself goes below it, one macro call per line. `/apply` then rewrites only the content, and `tools/check_template_layout.py` fails any tailored CV whose layout part changed.
5. **Keep it ATS-safe:** one column, real text (no text in images or icon glyphs), contact details as literal text, ASCII date ranges with a single hyphen (`Jun 2021 - Present`), real bullets.
6. **Verify against the source before registering.** Render the original (for example `soffice --headless --convert-to pdf CV.docx`), compile the port, and compare the two page by page. Report the page count of both, the number of `Overfull \hbox` warnings in the LaTeX log (target 0), and the text-block left and right edges of both (from `pdftotext -bbox`). List the differences you accepted, such as a page break one line later. A port that was not compared with the rendered source is not verified.
7. **Register it** with `/add-template`, which test-compiles it and makes it the active CV template. That managed block is what records your choice: `/apply` reads it on every run, so it never drifts back to the stock template.
