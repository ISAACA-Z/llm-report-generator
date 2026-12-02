# Netflix FY2025 Q4 Shareholder Letter — Financial-Source Note

## Executive Summary

- This note is limited to the supplied FY2025 Q4 shareholder letter (dated January 20, 2026) [S1].
- The accessible snapshot of the document ends at page 9 (IR/PR contact block); the consolidated balance sheet is not present in the accessible text [S7].
- **Cash and cash equivalents** and **Total assets** as reported on the balance sheet: **Unavailable** — the balance-sheet rows and column headers could not be read in the accessible snapshot.
- The letter's narrative does state that Netflix "ended the quarter with gross debt of $14.5B and cash and cash equivalents of $9.0B" [S2]; per the task rules this rounded narrative figure is **not** used as the balance-sheet value.
- Independently supported context: FY2025 revenue $45.2B (+16% YoY), operating margin 29.5%, Q4'25 revenue $12,051M, and 2026 guidance of $50.7B–$51.7B revenue at 31.5% operating margin [S1][S4].

## Scope and Information Sources

- **Single source:** Netflix Q4 FY2025 shareholder letter PDF, opened via web_fetch [S1].
- **Access limitation:** the fetch returned a fixed snapshot of 30,000 characters, flagged as upstream-truncated; the archive covers pages 1–9 only, ending mid-way through the IR contact block [S7]. No further pages (including the consolidated financial statements) were retrievable, and the URL was not reopened per task constraints.
- No external searches, financial APIs, or other documents were used.

## Background and Context

- The letter is dated January 20, 2026 and reports Q4 2025 (quarter ended December 31, 2025) results [S1].
- FY2025: revenue $45.2B (+16% YoY; +17% FX-neutral), operating margin 29.5% (+3 pts); ad revenue rose more than 2.5x to over $1.5B [S1].
- Q4'25: revenue $12,051M (+17.6% YoY), operating income $2,957M, net income $2,419M, diluted EPS $0.56, free cash flow $1,872M (in millions except per share data) [S4].
- 2026 guidance: revenue $50.7B–$51.7B (+12%–14% YoY), operating margin 31.5% (including ~$275M acquisition-related expenses), free cash flow of roughly $11B [S1][S2].
- Warner Bros. acquisition: all-cash transaction at $27.75 per WBD share; $59B bridge facility obtained December 4, partially replaced by a $5B revolver and $20B delayed-draw term loan on December 19 (bridge reduced to $34B), then increased by $8.2B on January 19, 2026 to $42.2B aggregate commitments [S2][S6].

## Key Findings

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | Unavailable | Balance sheet not present in accessible snapshot; narrative-only figure "$9.0B" exists but is a rounded non-balance-sheet statement [S2][S7] |
| Total assets | Unavailable | No "Total assets" row or balance-sheet header found in accessible text [S7] |
| Balance sheet date | Unavailable | No balance-sheet column header (e.g., "December 31, 2025") readable in accessible text; the only 12/31/2025 reference is a stock-performance footnote, not a balance-sheet header [S5] |
| Reporting unit | Unavailable | The balance-sheet header stating "(in millions)" or "(in thousands)" was not accessible; other tables in the letter use "(in millions)" but that does not establish the balance-sheet unit [S4][S5] |

- The four required fields cannot be established from the accessible evidence; each is marked Unavailable rather than inferred.

## Detailed Analysis

- **What was read:** pages 1–9 of the letter — summary results table, Q4 results/forecast narrative, capital allocation and Warner Bros. financing discussion, stock performance tables, regional revenue breakdown, and the IR/PR contact block [S1][S2][S4][S5][S6][S7].
- **Cash figure found (narrative only):** "We ended the quarter with gross debt of $14.5B and cash and cash equivalents of $9.0B" [S2]. This is a rounded, narrative statement in the capital-allocation section — not a balance-sheet line, not in the statement's unit, and not tied to a column header — so it does not satisfy the requirement to copy the balance-sheet amount in the original unit.
- **Total assets:** searches for "Total assets," "CONSOLIDATED BALANCE SHEETS," and "Total liabilities" returned no excerpts in the accessible archive [S7]; the consolidated financial statements (typically the final pages of this letter) fall beyond the 30,000-character snapshot.
- **Balance sheet date and unit:** the only "12/31/2025" occurrence is the footnote "*As of 12/31/2025. Source: Bloomberg" for the stock-performance table [S5], which is not a balance-sheet column header. The "(in millions)" headers found belong to the summary results and regional breakdown tables [S4][S5], not to a balance sheet.
- **Evidence-access gap vs. absence:** the snapshot is explicitly upstream-truncated [S7]; the balance sheet very likely exists in the original PDF (as in prior Netflix letters) but is not in the accessible text. This is an access limitation, not proof that the original document lacks the fact.

## Risks and Limitations

- **Truncation risk:** the 30,000-character snapshot ends at page 9; all consolidated financial statements (balance sheet, income statement, cash flows) are outside the accessible range [S7].
- **No unit verification:** without the balance-sheet header, the reporting unit (millions vs. thousands) cannot be confirmed; figures from other tables must not be used to infer it.
- **Rounded narrative figures:** the $9.0B cash and $14.5B gross debt figures are rounded and narrative; they are reported here only as context, not as balance-sheet values [S2].
- **Publication-date eligibility:** the archive records the source's publication-date status as unknown; the letter's own date is January 20, 2026 [S1].
- No investment recommendation is made or implied.

## Conclusion

- The supplied FY2025 Q4 letter was opened and its accessible portion (pages 1–9) fully reviewed [S1][S7].
- The four required balance-sheet fields — Cash and cash equivalents, Total assets, Balance sheet date, and Reporting unit — are **Unavailable** in the accessible snapshot because the consolidated balance sheet lies beyond the truncated text; this is an evidence-access gap, not evidence that the original document omits them.
- Independently supported items (FY2025/Q4'25 results, 2026 guidance, Warner Bros. financing, and the rounded narrative cash/debt figures) are reported above with citations.

## Sources

- [S1] Netflix Q4 FY2025 shareholder letter (PDF), opened via web_fetch; page 1, dated January 20, 2026 — FY2025 results summary and 2026 forecast. https://s22.q4cdn.com/959853165/files/doc_financials/2025/q4/FINAL-Q4-25-Shareholder-Letter.pdf
- [S2] Same document, capital-allocation section (page 6): "We ended the quarter with gross debt of $14.5B and cash and cash equivalents of $9.0B"; bridge-facility details.
- [S4] Same document, summary results table (page 1): "(in millions except per share data)" header; Q4'25 revenue $12,051, operating income $2,957, net income $2,419, diluted EPS $0.56, FCF $1,872.
- [S5] Same document, page 8: stock-performance footnote "*As of 12/31/2025. Source: Bloomberg"; regional breakdown table "(in millions)".
- [S6] Same document, Warner Bros. acquisition section (page 7): all-cash $27.75/share structure.
- [S7] Same document, end of accessible snapshot (page 9, IR/PR contact block); archive flagged upstream_truncated at 30,000 characters.
