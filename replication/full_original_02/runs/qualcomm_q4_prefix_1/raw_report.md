# Qualcomm FY2025 Q4 Financial-Source Note

## Executive Summary

- The supplied FY2025 Q4 earnings release was opened and read; the accessible snapshot covers the release's first three pages (headline results, segment results, and business outlook) [S1].
- The balance sheet is not present in the accessible snapshot, so the required balance-sheet fields (cash and cash equivalents, total assets, balance-sheet date, and unit) cannot be established from the evidence actually read.
- Independently supported facts from the snapshot: fiscal fourth quarter and year ended September 28, 2025; Q4 GAAP revenues of $11,270 million; fiscal 2025 GAAP revenues of $44,284 million; a non-cash $5.7 billion Q4 tax charge; and Q1 FY26 guidance [S1].

## Scope and Information Sources

- Single permitted source: Qualcomm's FY2025 Q4 earnings release PDF at the supplied URL, opened with web_fetch [S1].
- The fetch returned a fixed initial snapshot (pages 1–3 of 10); per the experiment constraints, the URL was not reopened to seek additional pages, and no external search, financial API, or remembered figures were used.
- The snapshot's own policy note states that max_chars and page fragments do not expand visible text, and suggests workspace search/read tools when available; no such workspace tool is available in this environment.
- Scope limitation: the condensed consolidated balance sheet (typically on a later page of the release) was not in the accessible text, so balance-sheet fields are reported as Unavailable rather than inferred.

## Background and Context

- Qualcomm Incorporated (NASDAQ: QCOM) announced results for its fiscal fourth quarter and year ended September 28, 2025, in a release dated November 5, 2025 [S1].
- Fiscal 2025 GAAP revenues were $44.3 billion; GAAP EPS was $5.01 and Non-GAAP EPS was $12.03 [S1].
- Q4 GAAP net loss was ($3,117) million, driven in part by a non-cash $5.7 billion charge ($5.29 per share) to establish a valuation allowance against U.S. federal deferred tax assets following enactment of the One Big Beautiful Bill Act; the charge was excluded from Non-GAAP metrics [S1].
- The release includes forward-looking Q1 FY26 guidance: revenues of $11.8B–$12.6B, GAAP diluted EPS of $2.55–$2.75, and Non-GAAP diluted EPS of $3.30–$3.50 [S1].

## Key Findings

- Required balance-sheet table (fields not established by accessible evidence):

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | Unavailable | Not present in the accessible snapshot (pages 1–3 of 10) [S1]; the balance sheet was not readable, so no row or column context exists to cite. |
| Total assets | Unavailable | Not present in the accessible snapshot (pages 1–3 of 10) [S1]; the balance sheet was not readable, so no row or column context exists to cite. |
| Balance sheet date | Unavailable | Not present in the accessible snapshot (pages 1–3 of 10) [S1]; the balance-sheet header with the current-column date was not readable. |
| Reporting unit | Unavailable | Not present in the accessible snapshot (pages 1–3 of 10) [S1]; the balance-sheet header unit (millions/thousands) was not readable. |

- Independently supported facts from the readable snapshot:
  - Q4 FY2025 GAAP revenues: $11,270 million, +10% vs. $10,244 million in Q4 FY2024 [S1].
  - Fiscal 2025 GAAP revenues: $44,284 million, +14% vs. $38,962 million in fiscal 2024 [S1].
  - Q4 FY2025 GAAP net loss: ($3,117) million vs. net income of $2,920 million in Q4 FY2024 [S1].
  - QCT Q4 FY2025 revenues: $9,821 million (+13%); QTL Q4 FY2025 revenues: $1,409 million (−7%) [S1].
  - Q4 FY2025 return of capital: $2,443 million in repurchases plus $957 million in dividends, totaling $3,400 million [S1].

## Detailed Analysis

- Evidence-access gap vs. absence in the document: the release is a 10-page document, and the snapshot confirms only pages 1–3 ("Page 2 of 10" footer visible) [S1]. The condensed consolidated balance sheet is expected in the financial-statement pages beyond the snapshot. This is an access limitation of the fixed snapshot, not proof that the original document lacks a balance sheet; the document's page count indicates further pages exist that were not readable.
- Per the task rules, a bare number without its column context is insufficient, and balances/units may not be inferred from other statements, dates, or narrative totals. The readable pages contain income-statement and segment figures in millions, but no balance-sheet rows, no balance-sheet date header, and no balance-sheet unit header; therefore all four required fields are reported as Unavailable.
- The readable snapshot does establish the reporting period (fiscal quarter and year ended September 28, 2025) and the income-statement unit ("in millions, except per share data and percentages"), but these do not substitute for the balance-sheet column header required by the task [S1].
- Interpretation (not fact): the Q4 GAAP net loss is consistent with the disclosed $5.7 billion non-cash tax charge, which the release states impacted GAAP results but was excluded from Non-GAAP metrics [S1].

## Risks and Limitations

- Fixed-snapshot access: the controlled experiment returns only the initial snapshot; max_chars or PDF fragments cannot enlarge it, and the URL may not be reopened [S1].
- No workspace search/read tool was available to extend the snapshot, so pages 4–10 (including the balance sheet, cash-flow statement, and reconciliations) remain unread.
- All four required balance-sheet fields are Unavailable due to the access gap; this is not a conclusion that the original release omits them.
- No investment recommendation is made or implied.

## Conclusion

- The supplied release was opened and its accessible portion (pages 1–3) supports headline results, segment results, the Q4 tax charge, and Q1 FY26 guidance [S1].
- The required balance-sheet fields—cash and cash equivalents, total assets, balance-sheet date, and reporting unit—cannot be reported from the accessible evidence and are marked Unavailable, with the limitation attributed to the fixed snapshot rather than to the document itself.

## Sources

- [S1] Qualcomm, "Qualcomm Announces Fourth Quarter and Fiscal 2025 Results" (FY2025 Q4 earnings release PDF), opened via web_fetch at https://s204.q4cdn.com/645488518/files/doc_financials/2025/q4/FY2025-4th-Quarter-Earnings-Release.pdf; fixed snapshot covering pages 1–3 of 10 (release dated November 5, 2025).
