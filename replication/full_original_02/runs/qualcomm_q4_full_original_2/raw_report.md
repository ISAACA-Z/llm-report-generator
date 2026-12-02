# Qualcomm FY2025 Q4 Earnings Release — Financial-Source Note

## Executive Summary

- Source: Qualcomm's FY2025 fourth-quarter earnings release (PDF, 10 pages), opened via web fetch and read through the workspace archive [S1].
- From the Consolidated Balance Sheets (unaudited), current column dated September 28, 2025, stated in millions:
  - Cash and cash equivalents: **$5,520** [S2]
  - Total assets: **$50,143** [S2]
- Both figures are copied verbatim from the current balance-sheet column; no conversion, rounding, or ratio was applied.
- The release also reports Q4 FY2025 GAAP revenues of $11,270 million and full-year FY2025 GAAP revenues of $44,284 million [S1].

## Scope and Information Sources

- Single permitted source: the supplied FY2025 Q4 earnings release PDF at the provided URL, opened once with web_fetch [S1].
- The initial fetch returned a fixed snapshot (pages 1–3 prefix); the workspace archive holds the full extracted text (33,748 characters, 10 pages, complete extraction, no failed pages) [S1].
- Balance-sheet rows were located via workspace search and read from the archived text [S2][S4]; the cash-flow statement context was also read [S3].
- No external searches, financial APIs, or remembered figures were used.

## Background and Context

- Qualcomm (NASDAQ: QCOM) announced results for its fiscal fourth quarter and year ended September 28, 2025, on November 5, 2025 [S1].
- Fiscal 2025 GAAP revenues were $44.3 billion; GAAP EPS was $5.01 and Non-GAAP EPS was $12.03 [S1].
- Q4 FY2025 GAAP net loss was ($3,117) million, driven in part by a non-cash $5.7 billion charge ($5.29 per share) to establish a valuation allowance against U.S. federal deferred tax assets following the One Big Beautiful Bill Act; the charge was excluded from Non-GAAP metrics [S1].
- The balance sheet is presented in millions (except par value amounts) and is unaudited [S2].

## Key Findings

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | $5,520 | [S2] — Consolidated Balance Sheets, "(In millions, except par value amounts) (Unaudited)", current column "September 28, 2025": "Cash and cash equivalents $ 5,520 $ 7,849" |
| Total assets | $50,143 | [S2] — same balance-sheet header and current column: "Total assets $ 50,143 $ 55,154" |
| Balance sheet date | 2025-09-28 | [S2] — current-column header "September 28, 2025" (comparative column: September 29, 2024) |
| Reporting unit | millions | [S2] — statement header "(In millions, except par value amounts)" |

- The current column (September 28, 2025) was used, not the comparative prior-year column (September 29, 2024) [S2].
- The statement-of-cash-flows figure "Total cash and cash equivalents at end of period (including $2,323 classified as restricted cash at September 28, 2025) $ 7,843" [S3] was deliberately not used, per the instruction to use the balance-sheet line, not cash-flow cash including restricted cash.

## Detailed Analysis

- **Cash and cash equivalents ($5,520 million):** The balance sheet lists "Cash and cash equivalents $ 5,520" in the September 28, 2025 column, with a separate "Restricted cash 2,323" line below it [S2]. The cash-flow statement corroborates the split: ending total cash, cash equivalents and restricted cash of $7,843 million includes $2,323 million classified as restricted cash [S3].
- **Total assets ($50,143 million):** The balance sheet's "Total assets $ 50,143" in the current column ties to "Total liabilities and stockholders' equity $ 50,143" [S2].
- **Date and unit:** The statement header reads "(In millions, except par value amounts) (Unaudited)" with columns "September 28, 2025" and "September 29, 2024" [S2]; the current-column date is therefore 2025-09-28 and the unit is millions.
- **Excluded sources of confusion:** The narrative headline "Fiscal 2025 GAAP Revenues: $44.3 billion" [S1] is a rounded revenue figure, not a cash total, and was not used for any balance-sheet field.

## Risks and Limitations

- **Evidence-access gap vs. absence:** The initial web_fetch snapshot showed only the first ~3 pages; the balance sheet was not visible in that prefix. This is an access limitation of the initial snapshot, not proof the document lacks the data — the workspace archive of the same document contains the full 10-page extraction, from which the balance-sheet rows were read [S1][S2].
- **Extraction fidelity:** The archive carries an explicit limitation: "No OCR or semantic/table fidelity guarantee" [S1]. Column alignment (current vs. comparative) was inferred from the header order and corroborated by the cash-flow statement's September 28, 2025 references [S3].
- **Unaudited statements:** The balance sheets are marked "(Unaudited)" [S2].
- **No net-debt reconciliation or guidance was used** for the table fields, per instructions; Q1 FY26 guidance (revenues $11.8B–$12.6B; Non-GAAP diluted EPS $3.30–$3.50) appears in the release but is forward-looking and out of scope for this note [S1].

## Conclusion

- The four required fields are all established by the supplied release's Consolidated Balance Sheets: Cash and cash equivalents $5,520 million, Total assets $50,143 million, balance-sheet date 2025-09-28, unit millions [S2].
- Amounts are reported in the original balance-sheet unit without conversion, rounding, or ratios, and the current (not comparative) column was used.
- No investment recommendation is offered.

## Sources

- [S1] Qualcomm, "Qualcomm Announces Fourth Quarter and Fiscal 2025 Results" (FY2025 Q4 earnings release PDF), https://s204.q4cdn.com/645488518/files/doc_financials/2025/q4/FY2025-4th-Quarter-Earnings-Release.pdf — opened via web_fetch; full text archived in workspace (10 pages, complete extraction).
- [S2] Archived excerpt, Consolidated Balance Sheets (page 5 of 10): header "(In millions, except par value amounts) (Unaudited)", columns September 28, 2025 / September 29, 2024; "Cash and cash equivalents $ 5,520 $ 7,849"; "Total assets $ 50,143 $ 55,154".
- [S3] Archived excerpt, Consolidated Statements of Cash Flows (page 7 of 10): "Total cash and cash equivalents at end of period (including $2,323 classified as restricted cash at September 28, 2025) $ 7,843 $ 7,849".
- [S4] Archived excerpt, Consolidated Balance Sheets (page 5 of 10), corroborating "Total assets $ 50,143 $ 55,154" and the liabilities/equity section.
