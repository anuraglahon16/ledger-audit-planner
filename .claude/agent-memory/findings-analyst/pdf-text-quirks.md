---
name: pdf-text-quirks
description: How-to lessons for extracting and quoting the four committee papers (page counting, table layout, quote pitfalls)
metadata:
  type: reference
---

- pdftext.py output ends with a trailing form feed: split('\f') gives N+1 chunks, last empty. Page count = non-empty chunks.
- Audit opinion tables: in plain text the cells come out one per line (title, then opinion). Short titles
  (school names) are under 12 chars; quote "title + opinion" as one contiguous run (e.g. "<School> Reasonable Assurance"),
  which is a verbatim row because the verifier collapses whitespace. Check row pairing in the layout text:
  in one paper a title's opinion is printed after the next title in plain order.
- Follow-up tables have two opinion columns (report opinion, implementation progress); read which is which from layout.
- The Internal Audit Plan paper is the cover report only: the appendices (plan list, strategy, fraud plan) are referenced
  but not included. Planned audits must be a gap, not invented.
- Risk strategy: Table 1 (impact) and Table 2 (likelihood) sit on consecutive pages after section 4; Figure 1 matrix and
  Table 4 on the next pages; Figure 4 at start of section 6. Use the TOC page "Tables / Figures" list for page hints, then
  confirm with a \f-split search.
- Plain text drops some dashes inside the impact table financial cells (layout keeps them). Record the field from layout,
  but quote the plain-text form, and note the difference.
- Table 4 level name prints differently in plain vs layout (a dash is lost); quote a contiguous run around it.
- Figure 1 matrix: in plain text each row is labels then scores in order, top row = highest impact. Rebuild from layout
  and cross-check with the axis labels at the bottom/left.
- Matrix rows: copy each row's labels straight from its own layout line; it is easy to carry the row below's labels
  across by eye. Quote each row as "<5 labels> <5 scores>" from plain text, which makes the builder catch a misread.
- Builder pattern that works: a helper S(src, page, quote) that normalises like the verifier (glyphs, bullets/dashes,
  whitespace) and asserts the quote is on the given page before writing, so failures show before the verifier runs.
- Follow-up tables: in plain text a short title can come after its opinion cells; quote "opinions ... title" as one run.
- Before writing a discrepancy, confirm both sides against the layout text; a misread cell makes a false discrepancy.
- Writing all quotes in one Python builder and running the verifier passed first time when every quote was copied as a
  single contiguous plain-text run joined with single spaces.
