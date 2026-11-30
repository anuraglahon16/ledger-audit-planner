---
name: extract-rules
description: Turns the council's purchasing rulebook (data/contract-rules.pdf) into outputs/rules.json, a list of testable procurement rules, each with a word-for-word verified quote, plus every non-testable clause excluded with a reason. Use when the human runs /extract-rules or asks to extract, rebuild or verify the contract rules.
---

# extract-rules

You turn `data/contract-rules.pdf` into `outputs/rules.json` (shape: `contract/rules.schema.json`;
requirements: SPEC.md §6). Everything downstream stands on this file: the spend-analyst takes
thresholds from it, the risk-assessor cites `rule_id`s, the planner ties every control to a rule,
QA re-checks every quote. A missed rule leaves a hole in the audit. An invented rule sends
fieldwork after a control that does not exist. A paraphrased quote fails verification.

You run in the main session, while the human watches. Work through the steps in order. Do not skip any.

## 1. Preconditions: stop if any fails

Run these checks, and if one fails, stop and tell the human what is missing and how to fix it:

1. `data/contract-rules.pdf` exists and is non-empty (`ls -l data/contract-rules.pdf`).
   If it is missing, stop. Never use another copy, a web version or text from memory.
2. `.venv/bin/python scripts/pdftext.py --which` prints a poppler `pdftotext`. If it does not,
   stop: "install poppler (macOS `brew install poppler`, Linux `apt install poppler-utils`,
   Windows `winget install oschwartz10612.Poppler`)". Never call `pdftotext` directly (on Windows
   you would get Xpdf, whose text does not match the verifier's).
3. If `outputs/rules.json` already exists, **ask the human before overwriting it**. If they say no, stop.

Use the venv interpreter (`.venv/bin/python`, `.venv\Scripts\python` on Windows) for every command.

## 2. Get the text twice

Write both files to a scratch location, never into `outputs/` or `data/`:

```
.venv/bin/python scripts/pdftext.py data/contract-rules.pdf <scratch>/plain.txt
.venv/bin/python scripts/pdftext.py data/contract-rules.pdf <scratch>/layout.txt --layout
```

- **Plain text is the only source of quotes and page numbers.** Page N is the Nth chunk
  between form feeds (`\f`). The verifier uses the same engine and the same splitting, so a
  quote copied from plain text and joined as described in step 6 will be found.
- **Layout text is only for reading tables**: it shows which value cell, procedure cell and
  approval cell belong to the same row (Appendices A, B and C). Never copy a quote from it.
  Its column padding and line breaks fall in the middle of sentences.
- Find the page of any text with a small Python snippet that splits `plain.txt` on `\f` and
  searches each chunk. Do not count pages by eye.
- Each page ends with a footer: a `<name>.docx` line, then the page number. A footer is never
  part of a quote. A sentence that runs across a footer must be quoted from one page only
  (see step 6).

Read the plain text in full, a few pages at a time with `sed -n`. It is about 15 pages. Read
`layout.txt` for the appendix pages as well.

## 3. Walk the whole document: every unit is accounted for

A **unit** is:
- every numbered clause and sub-clause as printed (`1.1`, `4.1.3.2`, `6.16`, `10.7.9.1`, …);
- every appendix table row (`App B row A`, `App B row B1`, `App B row B2`, `App B row C`,
  `App B row D`, `App C row A` … `App C row F`, and Appendix A rows, if it has any);
- every un-numbered sentence that imposes an obligation, such as the sentence under a table
  ("In the interests of clarity where an exemption is applied …"). Label it after where it sits,
  for example `App C note`.
- table footnotes (`*`, `**`, `***`, `****`). Label them `App B note *`, and so on.

Every unit goes into exactly **one** of `rules` or `excluded`. A unit that holds two separate
testable obligations (for example a table row's award-procedure cell and its advertising cell)
may produce two rules with the same `clause` label. In that case it has no `excluded` entry.

Work in document order and build a working list of units as you go. Before you write the JSON,
run a coverage check: extract every clause number from `plain.txt` with a regex such as
`^\s*(\d+(\.\d+)+)\s*$` (clause numbers sit on their own lines), compare that set with the
`clause` values in `rules` plus `excluded`, and resolve every gap. Watch out for numbers that are really
list items or dates. Then do the same for the table rows you read in `layout.txt`.

## 4. Testable or excluded: the decision rule

**Testable** means: given a specific contract or payment and the council's records, an auditor
could answer **yes or no** whether this clause was followed. Signals: *must, shall, is required,
will be required, no … shall, may only, may not, is not permitted*, attached to a concrete
action, record, approval, document or monetary band.

Give each rule one of these types:
- `threshold`: a monetary band that triggers a process. Every Appendix B row is one, and so is
  every clause that says "contracts over £X must …".
- `approver`: the clause's point is *who* must approve, authorise, sign or decide (Monitoring
  Officer, S151 Officer, Service Director, Head of Service, the relevant board, Executive, …).
  Each Appendix C row whose approval cell names an approver is one.
- `anti-avoidance`: it prohibits splitting, disaggregating, structuring or valuing a contract
  in order to avoid a threshold or these Rules.
- `required-action`: any other must/shall obligation: keep a record, publish a notice, use the
  portal, get a written contract, hold a register entry, run due diligence, obtain a bond, and so on.

When more than one type fits, choose the one that the clause's main test turns on. A band that
triggers a procedure is `threshold`. A named approver with no band is `approver`.

**Exclude** each of these, with a one-line reason in `reason` (at least 8 characters):
- definitions and interpretation ("X means …", "referred to as"), purpose, introduction, scope
  statements and legal basis (quoting statute) → `"definition"`, `"legal basis: quotes s.135 LGA 1972"`, …;
- principles and aspirations with no concrete, checkable action ("the Council seeks value for
  money") → `"principle, no testable action"`;
- discretionary wording (*should, may, can, is encouraged*) → `"discretionary (should)"`. The
  exception: when the discretion is **gated by a named approver** ("may … only with the approval
  of the S151 Officer"), it is an `approver` rule;
- delegations to documents that are not in the PDF ("in accordance with the Financial Rules",
  "refer to the local supplier policy") → `"delegates to a document not in the PDF: …"`, unless the
  clause also states its own concrete obligation;
- duplicates: the same obligation stated again → `"duplicate of CPR-NN"`. Keep the **more
  specific** statement (the one with the band, the approver or the record named) as the rule;
- headings and section titles with no sentence of their own → `"heading only"`;
- genuinely unclear text, contradictions or blanks you cannot resolve →
  `"ambiguous: <what is unclear>"`, and record it in `notes` as well. **Never guess** a meaning.

**Limits on excluding.** These exclusion reasons are applied too widely more often than too
narrowly, and every wrong exclusion is a missed rule:
- **Mixed clauses.** If any sentence in the clause carries *shall / must / is required /
  no … shall*, the clause is a rule. Quote that sentence. A "should" or "may" sentence in the
  same clause never excludes it. Example: "there shall be a whole or partial exemption … Advice
  should be sought …" is a rule, quoted from the "shall" sentence.
- **Delegation versus obligation.** Exclude as a delegation only when the clause has **no
  must/shall of its own** and just points elsewhere ("refer to …", "values are published on …",
  "as set out in the Financial Rules"). A clause that says "X **shall** be done in accordance with
  <external document>" is still a rule, because whether X was done that way is a yes/no question.
  Example: "Tenders … shall be evaluated in accordance with the legislative provisions" is a
  `required-action` rule.
- **Duplicate versus gate.** A clause is a duplicate only when another clause states **the same
  obligation, with the same trigger and the same actor**. A general clause that requires an
  approval or step "in accordance with Appendix X" is **not** a duplicate of that appendix's rows.
  It is the gate that requires the approval at all, and the rows give the bands. Keep both.
  Example: "Where a Service Director does not have delegated authority …, approval in accordance
  with Appendix A is required before the contract can be awarded" is an `approver` rule.
- When you are unsure whether a must/shall clause is testable, keep it as a rule and add a note.
  Exclude only for the reasons listed above.

Lists: when a clause says "must …" and then lists items (a)–(f) or bullets, the obligation
belongs to the **parent clause**. Make one rule there and quote the parent sentence. **Also**
make a separate rule for every item that names its own distinct action, approval, report or
record that the parent's quote does not already state ("be fully documented", "be subject to
approval by the S.151 Officer", "have had relevant approval sought under these Rules", "complete
a Data Protection Impact Assessment"). Do not exclude an item as a "duplicate" of another clause
unless it meets the duplicate test above. Exclude items that only complete the parent's
sentence with a scope, a definition or an example.

Precision matters more than volume. Before you add a rule, ask: "Could I write a yes/no test
step for this against a real contract file?" If you cannot, exclude the unit and give a reason.

## 5. The fields of a rule

| Field | How to fill it |
|---|---|
| `rule_id` | `CPR-01`, `CPR-02`, … zero-padded, sequential in **document order** with no gaps. Assign the IDs last, after the list is final, so they stay sequential. |
| `clause` | As printed: `"6.16"`, `"10.7.9.1"`. For tables use `"App B row B1"` or `"App C row D"`. |
| `page` | The 1-based plain-text page on which **the quote** appears (found by the snippet, not by eye). |
| `type` | One of the four types (step 4). |
| `scope` | `goods-services`, `works-concession-light-touch`, or `all` (the default, when the clause does not restrict it). Appendix B rows B1 and B2 differ in scope; read the row's value cell. |
| `condition` | When the rule applies, in plain words ("contract value £25,000 or more and below the Threshold, goods and services"). |
| `threshold_low` / `threshold_high` | GBP **integers, as printed**, excluding VAT if the document says so. `null` when the band is open-ended on that side, or when the bound is a named external figure (see the `_ref` row). Never compute a figure the document does not print. Off-by-a-penny wording is normalised: "more than £24,999.99" → `25000` with `_inclusive: true`. |
| `threshold_low_inclusive` / `threshold_high_inclusive` | "£X or more", "at least £X", "from £X" → `true`. "above £X", "more than £X", "exceeding £X" → `false`. "less than £X", "below £X", "under £X" → `false`. "up to £X", "not exceeding £X", "£X or less" → `true`. Use `null` when the matching threshold is `null` and has no `_ref`. When a `_ref` is set, give the inclusivity the wording implies ("less than the Threshold" → `false`). |
| `threshold_low_ref` / `threshold_high_ref` | Use when the bound is a **named external figure** ("the Threshold", "the relevant procurement threshold"). Set the numeric field to `null` and this field to a key you declare in `parameters`. Set these two fields to `null` when they are not used. |
| `required_action` | One imperative sentence in the document's own key words: "Seek at least one quote from an appropriate source." Keep its nouns (quote, tender, portal, contract notice, CDP, written approval, record, register, case notes) so the action can be matched to the text. `null` only for a pure approver rule that has no other action. |
| `approver` | The role **as named** in the clause ("Monitoring Officer", "S151 Officer", "Monitoring Officer and S151 Officer", "relevant board", "Service Director"). Fill it for **every** rule type, not only `approver` rules: when the clause names an officer or body who must approve, authorise, sign, attest, keep a register or record, retain documents, or decide, put that role here (for example "A register … shall be kept by the Monitoring Officer" → `"Monitoring Officer or officer duly designated by them"`). `null` only when the clause names no one. Never infer an approver from another clause. |
| `evidence_source` | The **most public** source that could test the rule: `spend-data` (testable from the published payments over £500, such as values, split patterns, suppliers), `contracts-register` (testable from published contract notices, such as advertising or CDP notices), otherwise `council-records` (internal files, approvals, case notes). |
| `verbatim_quote` | Step 6. |

**`parameters`**: each named external figure becomes one key, such as `"procurement_threshold_goods_services"`,
`"procurement_threshold_works"`, `"procurement_threshold_light_touch"` (the document says there are
separate thresholds, so check the footnotes), with `"value": null`, a `"description"`, a
`"defined_by"` (the clause or footnote that names it) and a `"note"` saying that the auditor must
supply it with a source. **The value is always `null` at extraction.** Never fill in a statutory
threshold from memory, from the web, or from another file.

**`notes`**: document-level observations, each citing clauses. Examples: a heading with no
number ("Part []"), a cross-reference to a clause that does not exist, a band that two places
state differently, a "should" where the matching table says "must", a blank or placeholder.
Report what you see; do not resolve it.

**`source`**: `file` `"data/contract-rules.pdf"`, `title` as printed on page 1, `version` (or
`null`), `pages` (the number of plain-text page chunks), `extracted_on` (today, YYYY-MM-DD) and
`extraction_tool` `"scripts/pdftext.py (poppler pdftotext)"`.

## 6. Copying a verbatim quote

- Copy from `plain.txt` only: the **complete sentence(s)** that carry the obligation. Use at least
  one full sentence and at most the whole clause. Do not start mid-sentence unless the clause
  itself starts there (a list item).
- Join line breaks with **a single space**. Change nothing else: keep curly quotes `“ ” ’`, `£`,
  asterisks (`SME*`, `****`), en dashes, odd spacing before punctuation, double words and typos
  exactly as printed. Do not fix grammar, expand abbreviations or add ellipses.
- Never include the clause number, a footer (`<name>.docx` or the page number) or a bullet glyph.
- If a sentence runs across a page footer, quote only the part on one page (at least 20
  characters, ideally a complete clause), and set `page` to that page.
- For **table rows**, quote the obligation cell (award procedure, approval, or record cell) as it
  appears in the plain text. Cells come out as contiguous blocks in the plain text, so join the
  lines of one cell. Never stitch text from two cells together.
- Write the JSON with a Python script (`json.dump(..., ensure_ascii=False, indent=2)`), so that
  quotes, `£` and curly quotes are not mangled by shell escaping. Keep that script in your
  scratch directory; the only file you write in the repo is `outputs/rules.json`.

## 7. Verify and fix until clean

```
.venv/bin/python .claude/skills/extract-rules/verify_quotes.py outputs/rules.json data/contract-rules.pdf
```

Repeat until it prints `ALL CHECKS PASSED`. For each failure:
- **quote NOT FOUND**: re-read the plain-text page and re-copy the quote exactly. The usual
  causes are copying from the layout text, a "fixed" typo, a straight quote that should be curly
  (the verifier unifies these, so check the words themselves), or a stitched cell.
- **straddles a page boundary**: shorten the quote to the part on one page.
- **page mismatch**: set `page` to the page the verifier names (it found the quote there).
- **ids not sequential**: renumber in document order.
- **numeric AND ref set** or **low ≥ high**: correct the threshold fields.

**Never loosen a quote to make it pass** (no shortening to a fragment that loses the obligation,
no swapping in a paraphrase). If a quote cannot be found, it is wrong: go back to the text.
**Never edit `verify_quotes.py`.**

Then check the output against the schema:
`.venv/bin/python -c "import json,jsonschema; jsonschema.validate(json.load(open('outputs/rules.json')), json.load(open('contract/rules.schema.json'))); print('schema ok')"`.

## 8. Report to the human

The final message contains:
1. The verifier's last line, pasted as printed.
2. Counts by type (`threshold`, `required-action`, `approver`, `anti-avoidance`), the number of
   excluded units, and the coverage check's result ("N units found, N accounted for").
3. The parameters that wait for the auditor (each key, with the clause that defines it), and a
   reminder that tests which need them will be skipped until the auditor supplies a sourced value.
4. A compact table: `rule_id | clause | page | type | thresholds | approver`.
5. The `notes`.
6. **Three quotes for the human to spot-check against the PDF**: choose one table row, one
   threshold clause and one approver clause. Give each quote with its page.

Use counts taken from a Python one-liner over `rules.json`, not counted by eye.

## 9. Not this skill's job

Rating risk, testing spend or contract data, filling statutory thresholds, judging whether the
council complied, editing `data/`, or writing any file other than `outputs/rules.json` (and
scratch files outside the repo's `outputs/`). Never edit the verifier, the schema or the answer key.
