# Salesforce FY2025 Q4 Financial-Source Note

## Executive Summary

- Salesforce reported fourth-quarter and full fiscal-year 2025 results for the period ended January 31, 2025, in its Q4 FY25 earnings press release [S1].
- From the Condensed Consolidated Balance Sheets (in millions), the current-column figures are: Cash and cash equivalents of $8,848 and Total assets of $102,928, as of January 31, 2025 [S2].
- The comparative prior-year column (January 31, 2024: $8,472 cash; $99,823 total assets) was not used, per the task's current-column requirement [S2].
- All four required table fields are established by the accessible evidence; no field required an "Unavailable" designation.

## Scope and Information Sources

- Single permitted source: Salesforce Q4 FY2025 earnings press release with financials (PDF), opened via web fetch [S1].
- The fetch returned a fixed 30,000-character snapshot; the archive is flagged as upstream-truncated, so text beyond the snapshot was not observable [S1].
- Workspace search/read tools were used to locate the balance-sheet pages within the archived text [S2][S4].
- No external searches, financial APIs, or remembered figures were used.

## Background and Context

- The release covers the fourth quarter and full fiscal year ended January 31, 2025, and was dated February 26, 2025 [S1].
- Headline results: Q4 revenue of $10.0 billion (up 8% Y/Y); FY25 revenue of $37.9 billion (up 9% Y/Y); FY25 operating cash flow of $13.1 billion (up 28% Y/Y) [S1].
- The release includes condensed consolidated balance sheets, statements of cash flows, and FY26 guidance [S1][S4].

## Key Findings

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | $8,848 | [S2] — "Condensed Consolidated Balance Sheets (in millions) January 31, 2025 January 31, 2024 ... Cash and cash equivalents $ 8,848 $ 8,472" (current column, January 31, 2025) |
| Total assets | $102,928 | [S2] — same balance-sheet header; "Total assets $ 102,928 $ 99,823" (current column, January 31, 2025); corroborated by [S4] |
| Balance sheet date | 2025-01-31 | [S2] — column header "January 31, 2025" for the current column |
| Reporting unit | millions | [S2] — statement header "Condensed Consolidated Balance Sheets (in millions)" |

- Amounts are copied verbatim in the original balance-sheet unit (millions), with no conversion, rounding, or ratio [S2].
- The cash figure is the balance-sheet "Cash and cash equivalents" line, not the statement-of-cash-flows ending cash (which coincidentally equals $8,848 for the quarter and year ended January 31, 2025) [S3].

## Detailed Analysis

### Balance-sheet column selection
- The balance sheet presents two columns: January 31, 2025 (current) and January 31, 2024 (comparative) [S2]. Only the current column was used.
- The statement header establishes the unit as "(in millions)" [S2].

### Cross-checks within the release
- The statement of cash flows (in millions) shows "Cash and cash equivalents, end of period $ 8,848" for both the three months and fiscal year ended January 31, 2025, consistent with the balance-sheet figure [S3].
- Total liabilities and stockholders' equity of $102,928 ties to total assets in the current column [S2][S4].
- FY26 guidance (revenue $40.5–$40.9 billion; GAAP operating margin 21.6%; non-GAAP operating margin 34.0%) is forward-looking and was not used for any balance-sheet field [S1].

## Risks and Limitations

- The fetched snapshot is truncated upstream at 30,000 characters; pages beyond the archived text could not be inspected. This is an evidence-access limitation, not proof that any fact is absent from the original PDF [S1].
- All four required fields were established within the accessible text, so no "Unavailable" entries were needed.
- Publication-date/cutoff eligibility of the source was not independently verified beyond the release's own dateline [S1].
- This note is a source-verification exercise, not an investment recommendation.

## Conclusion

- The Q4 FY25 release's Condensed Consolidated Balance Sheets (in millions) support, in the current column dated January 31, 2025: Cash and cash equivalents of $8,848 and Total assets of $102,928 [S2].
- The reporting unit is millions, per the statement header [S2].
- Evidence is internally consistent across the balance sheet and cash-flow statement [S2][S3]; the only limitation is the truncated snapshot, which did not affect the required fields.

## Sources

- [S1] Salesforce Q4 FY2025 earnings press release with financials (PDF), opened via web fetch; initial snapshot (pages 1–3: results summary, FY26 guidance) — https://s205.q4cdn.com/626266368/files/doc_financials/2025/q4/CRM-Q4-FY25-Earnings-Press-Release-w-financials.pdf
- [S2] Archived excerpt, Condensed Consolidated Balance Sheets (in millions), columns January 31, 2025 and January 31, 2024 (workspace document, offsets ~20402–22402)
- [S3] Archived excerpt, Consolidated Statements of Cash Flows (in millions), ending cash lines (workspace document, offsets ~24291–26291)
- [S4] Archived excerpt, balance-sheet asset/liability detail and cash-flow statement header (workspace document, offsets ~21102–23102)
