# Template: single-column-ats

- **Type:** CV
- **Source extension:** .tex
- **Engine/toolchain:** lualatex
- **Page limit:** 2 page(s)
- **Fonts:** Carlito, metric-compatible with Calibri (system font - must be installed; TeX Live package `carlito`, or `fonts-crosextra-carlito` on Debian/Ubuntu)
- **Class/packages:** article, geometry, fontspec, xcolor, enumitem, hyperref, needspace

## Compile command

    cd cv && rm -f <file>.pdf && mkdir -p build && lualatex -interaction=nonstopmode -output-directory=build <file>.tex && mv build/<file>.pdf ./

## Style rules

- A reference port of a Word CV: US Letter, margins top 0.78cm, left and right 1.45cm, bottom 0.64cm; 9.5pt body in #222222.
- Name 17pt bold uppercase in #1F3864, then a headline line, then one contact line with links in #0563C1.
- Section headings 11pt bold uppercase in #1F3864 with a 0.75pt rule below.
- Order: Summary, Skills (bold category label, inline list), Experience (title line, then company, city and dates on one line, bullets, a per-role `Skills:` line), Projects, Education & Certifications.
- **The file has a LAYOUT part and a CONTENT part.** Edit only the lines below the `%% CONTENT` banner; never touch the preamble or macros. `python3 tools/check_template_layout.py templates/cv/single-column-ats/template.tex cv/<file>.tex` fails if the layout part changed.
- Date ranges are ASCII with a single hyphen (`Jun 2021 - Present`), never an en dash, for ATS date parsing.
- Wrap each bullet's text in braces (`\item {...}`), so text starting with `[` is not read as an item label.

## Known pitfalls

- No page number (`\pagestyle{empty}`) and a 0.64cm bottom margin, on purpose. `tools/verify_layout.py` reads the footer from each page, so this layout is not reported as a footer collision.
- Hyphenation is off to match Word; a long unbreakable token (a URL) can overflow. Shorten it or let it wrap at a `/`.
- If `Carlito` is not found by name, use the `Path=` form shown in the template's comment.
