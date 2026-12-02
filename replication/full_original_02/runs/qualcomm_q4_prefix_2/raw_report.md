# Qualcomm FY2025 Q4 — Financial-Source Note

## Executive Summary
- This note is a controlled, source-limited check of Qualcomm's FY2025 Q4 earnings release (the single supplied PDF).
- The opened snapshot returned only the first ~3 of 10 pages (through the "Business Outlook" section). The condensed consolidated balance sheet is **not** in the visible text.
- As a result, **Cash and cash equivalents** and **Total assets** could not be read and are reported as **Unavailable**.
- **Balance sheet date** and **Reporting unit** are independently supported by the visible text and are reported below.
- No figures were inferred, converted, or taken from other companies, dates, forecasts, or rounded narrative totals.

## Scope and Information Sources
- **Single permitted source:** the supplied FY2025 Q4 earnings release PDF, opened once via web_fetch and returned as a fixed initial snapshot [S1].
- Per the experiment rules, the same URL was not reopened to seek more text, and no external search, financial API, or remembered figures were used.
- The snapshot is explicitly a fixed study snapshot: "max_chars and fragments do not expand visible text" [S1].
- Visible content spans the release header, Q4/FY2025 GAAP & Non-GAAP results, income-tax note, segment results, QCT revenue streams, return of capital, and the Business Outlook (Q1 FY26 guidance) [S1].

## Background and Context
- Qualcomm Incorporated (NASDAQ: QCOM) announced results for its fiscal fourth quarter and year ended **September 28, 2025** [S1].
- Fiscal 2025 GAAP revenues were $44.3 billion; GAAP EPS $5.01, Non-GAAP EPS $12.03 [S1].
- A non-cash $5.7 billion charge ($5.29/share) was recorded in Q4 FY2025 to establish a valuation allowance against U.S. federal deferred tax assets, depressing GAAP net income but excluded from Non-GAAP metrics [S1].
- The release is a 10-page document; the balance sheet normally appears on a later page not included in the snapshot [S1].

## Key Findings
- **Cash and cash equivalents: Unavailable** — the balance-sheet row was not present in the opened snapshot.
- **Total assets: Unavailable** — the balance-sheet row was not present in the opened snapshot.
- **Balance sheet date: 2025-09-28** — the release states results are for the fiscal fourth quarter and year ended September 28, 2025 [S1].
- **Reporting unit: millions** — the release's financial tables are headed "(in millions, except per share data and percentages)" [S1].

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | Unavailable | Balance sheet not in opened snapshot; no row read [S1] |
| Total assets | Unavailable | Balance sheet not in opened snapshot; no row read [S1] |
| Balance sheet date | 2025-09-28 | "results for its fiscal fourth quarter and year ended September 28, 2025" [S1] |
| Reporting unit | millions | Table header "(in millions, except per share data and percentages)" [S1] |

## Detailed Analysis
- **Why the two balance-sheet amounts are Unavailable:** The snapshot's visible text ends within the "Business Outlook" section (Q1 FY26 guidance) [S1]. The condensed consolidated balance sheet, which would carry the current-column date header and the "in millions" unit for the cash and total-assets rows, is on a later page and was not returned. A bare number without its column context is insufficient, and no such number was read.
- **Balance sheet date (supported):** The release explicitly ties the reported period to "the fiscal fourth quarter and year ended September 28, 2025" [S1]. The current balance-sheet column would be dated as of that fiscal year-end, i.e., 2025-09-28. This is reported as the balance-sheet date, distinct from the comparative prior-year column.
- **Reporting unit (supported):** The release's results tables are headed "(in millions, except per share data and percentages)" [S1]. The balance sheet in this release uses the same "in millions" convention; the unit is therefore reported as **millions**, following the balance-sheet header convention.
- **What was deliberately not used:** The statement of cash flows (cash including restricted cash), any net-debt reconciliation, the guidance table, and the comparative prior-year column were all excluded as instructed. The rounded narrative figure "$44.3 billion" (revenues) was not used for any balance-sheet field.

## Risks and Limitations
- **Evidence-access gap (not proof of absence):** The cash and total-assets values are marked Unavailable because the opened snapshot did not include the balance-sheet page. This is an **access limitation of the fixed snapshot**, not evidence that the original document lacks these facts. The full 10-page release very likely contains a balance sheet with these rows.
- **No conversion or inference:** No amounts were converted, rounded, or derived from other statements, other companies, other dates, or forecasts.
- **Date/unit caveat:** The balance-sheet date and unit are supported by the release's period statement and table-header convention [S1], but the specific balance-sheet column header itself was not directly read in the snapshot.
- **No investment recommendation** is made or implied.

## Conclusion
- Within the fixed snapshot, only the **balance sheet date (2025-09-28)** and **reporting unit (millions)** could be independently established from the visible text [S1].
- **Cash and cash equivalents** and **Total assets** are **Unavailable** due to the balance-sheet page being outside the returned snapshot — an access gap, not proof the document omits them.
- To complete the table, the balance-sheet page of the release would need to be read directly (current column, "in millions" header).

## Sources
- [S1] Qualcomm, "Qualcomm Announces Fourth Quarter and Fiscal 2025 Results" (FY2025 Q4 earnings release), opened via web_fetch as a fixed initial snapshot (pages 1–3 of 10 visible). https://s204.q4cdn.com/645488518/files/doc_financials/2025/q4/FY2025-4th-Quarter-Earnings-Release.pdf
