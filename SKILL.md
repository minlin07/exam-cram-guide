---
name: exam-cram-guide
description: Create a compact 14–17-page last-minute exam PDF from a full study guide, lecture materials, or transcripts for learners starting from zero. Use for 벼락치기, 시험 직전, 개념 스피드 1회독, 3쪽 키워드 정리, or compressing a long exam reference book without practice questions.
---
# Exam Cram Guide

Create a single A4 PDF for a learner with little or no prior knowledge. This is a fast teaching guide, not a full workbook or an index of facts. Default language follows the user. Preserve source terminology and lecturer-specific examples. Use this skill independently from the full-length `exam-study-guide` skill.

## Non-negotiable page budget

- 14–17 total PDF pages, default 15. Count the cover and every printed page.
- Page 1: cover; page 2: learning route, overall conceptual map, real page ranges and suggested reading time.
- Next 9–12 pages: **concept speed first pass** (default 10). One coherent topic per page, not one lecture per page.
- Exactly the final 3 pages: **last-minute keywords and relationships**. Each page groups related topics and contains definitions, differentiators, chronology/process or comparison as applicable.
- No practice questions, quizzes, answer keys, separate appendices, or additional source pages. Put concise provenance in page footnotes and the scope/limitations on page 2. Do not omit the cover.
- If the user explicitly changes this contract, follow that request. Otherwise do not exceed the page budget or silently generate overflow pages.

## Production workflow

1. Reopen the exact source(s). If a completed reference book exists, inspect its concept chapters, keyword tables and any practice/answer sections for exam signals. Do not transfer practice questions themselves. If original handouts/transcripts are supplied, inventory and compare them; do not claim to reread unavailable originals. Record missing files, uncertain exam scope and transcript errors. Use external research only when requested/authorized; label it, distinguish fact/hypothesis and lecturer statements. Never invent details or exam probabilities.
2. Make a coverage ledger using `references/editorial.md`: term, source locator, priority, prerequisite, relationship, lecturer example, destination and omission rationale. Protect exact blank-answer terms, required sequences, defining distinctions, repeated/explicitly emphasized lecture details, important examples and numbers. Prioritize concept connectivity, not the original chapter order. Do not treat all source topics as equally important; allocate space by exam relevance and conceptual complexity.
3. Select 9–12 teaching pages before writing. Group concepts by dependency, chronology or theme. Choose three final review clusters by content, not arbitrary equal division. Plan a cover and navigation page. Default page map: 1 cover, 2 route, 3–12 concept, 13–15 review. Derive all page references from the actual plan.
4. Write each concept page in 3–4 short explanatory passages: first explain background and prerequisite, introduce terms in context, explain why/how, then give representative evidence or example and transition. Define unfamiliar terms on first use. Use `**keyword**` markup for testable names and phrases; bold selectively, not whole paragraphs. Add a one-line relationship strip and a brief memory connection. A flow is not automatically causality; identify time/order, cause, comparison or influence. Never present parallel/overlapping events as strictly sequential.
5. Make the final 3 pages directly usable without reopening the full guide: each has 2–4 thematic groups, short relationship strips, two-column keyword/meaning rows and a final confusion note. Each term must have a short explanation or clear distinguishing feature; no bare term dumps. Include dates, steps and paired comparisons where source supports them. Every review item must be taught in the concept pages unless self-contained and explicitly justified. Use brief source locators.
6. Review the entire manuscript before layout: can a novice follow every sentence? Are names introduced before use? Are sources and uncertainty preserved? Are essential test terms and lecturer-specific cases visible? If space is tight, cut repeated phrases and peripheral examples first; combine related concepts rather than omit prerequisites. Do not compress away necessary explanations. Document unavoidable omissions.
7. Read `references/design-and-layout.md` and create manuscript JSON following `examples/sample.json`. Use `python scripts/render.py manuscript.json output.pdf`. Default design reproduces the previous 15-page cram guide: navy titles, teal inline terms, muted topic accents, aligned flow strips, consistent margins, footer numbering, compact final review rows. Do not add full-page decorative dividers or huge blank areas. No font files are bundled; install a Korean-capable font if needed.
8. Render all pages, inspect actual page images, and run `python scripts/check_pdf.py output.pdf`. Fix overflow, clipped glyphs, awkward breaks, inaccurate TOC, weak hierarchy, or excessive white space. If 15 pages cannot fit cleanly, redistribute to 16–17; 14 is appropriate for narrower scopes. Do not shrink below readability floors merely to fit. Re-render after edits. Automated checks are not content validation or a substitute for visual inspection.
9. Deliver the PDF and actual page map, identify omitted detail and source limitations, and give a short recommended first-pass and final-review routine. No claims of complete coverage or predicted score unless supported. Do not publish original course files or personal data.

## Commands

From this directory, install dependencies with `python -m pip install -r requirements.txt`. WeasyPrint also needs system rendering libraries; see README. Run the renderer and checker as above. The included sample is a fictional layout demonstration, not a course resource. Use another PDF tool if needed but preserve the page contract and all verification gates.
