# Adobe FY2025 Q4 Release — Financial-Source Note

## Executive Summary

- Adobe's Q4 FY2025 earnings release (dated Dec. 10, 2025) reports record Q4 revenue of $6.19 billion and FY2025 revenue of $23.77 billion [S1].
- The requested balance-sheet fields (cash and cash equivalents, total assets, balance-sheet date, reporting unit) **could not be extracted**: the accessible snapshot of the release covers only the narrative pages (pages 1–2) and cuts off mid-way through the FY2026 targets table. The consolidated balance sheet, statement of cash flows, and the unit-of-measure header were not present in the retrieved text [S1].
- All four table rows are therefore reported as **Unavailable**, with the access limitation explained. This is an evidence-access gap, not proof that the original PDF lacks these figures.

## Scope and Information Sources

- **Single permitted source:** Adobe Q4 FY2025 original earnings release PDF at the supplied URL, opened via web_fetch [S1].
- The fetch returned a fixed initial snapshot (pages 1–2 of the release, truncated mid-sentence in the FY2026 targets table). Per the experiment constraints, the same URL was not reopened to seek more text, and no external search, financial API, or remembered figures were used.
- No workspace search/read tool was available to extend the snapshot beyond the returned text.

## Background and Context

- The release is dated **Dec. 10, 2025** and covers the fourth quarter and full fiscal year 2025 **ended Nov. 28, 2025** [S1].
- Headline results: Q4 revenue $6.19 billion (+10% YoY); FY2025 revenue $23.77 billion (+11% YoY); FY2025 GAAP net income $7.13 billion; FY2025 operating cash flows $10.03 billion [S1].
- The release also announces FY2026 targets (total revenue $25.90–$26.10 billion) and a revaluation of ending ARR to $25.66 billion entering FY2026 [S1].

## Key Findings

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | Unavailable | [S1] snapshot contains only narrative pages 1–2; the consolidated balance sheet (and its "Cash and cash equivalents" row) was not in the retrieved text. No balance-sheet row or column header was read. |
| Total assets | Unavailable | [S1] snapshot does not include the consolidated balance sheet; no "Total assets" row or column header was read. |
| Balance sheet date | Unavailable | [S1] snapshot does not include the balance sheet; no balance-sheet date column header was read. (The narrative states the fiscal period ended Nov. 28, 2025 [S1], but that is the reporting-period date, not a balance-sheet column header, and is not used as a substitute.) |
| Reporting unit | Unavailable | [S1] snapshot does not include the financial-statement header; no unit-of-measure line (e.g., "in millions") was read. |

- The two cash/assets amounts were **not** copied from any other statement (cash-flow statement, net-debt reconciliation, or guidance) and no conversion, rounding, or ratio was applied, because no balance-sheet figures were accessible.

## Detailed Analysis

- **What the snapshot does contain:** press-release narrative — Q4 and FY2025 revenue, EPS, operating income, net income, operating cash flow, RPO/cRPO, share repurchases, segment and customer-group revenue, FY2026 targets, and disclosure-change notes [S1].
- **What the snapshot does not contain:** the consolidated balance sheet, statement of operations, statement of cash flows, statement of shareholders' equity, or the standard "in millions, except per share data" header that would establish the reporting unit and the balance-sheet date column [S1].
- **Why the fields are Unavailable:** the retrieved text ends mid-table in the FY2026 targets section ("Creative & Marketing Prof…"), i.e., before any financial statement appears in the document. A bare number without its column context (date and unit header) would be insufficient per the task rules, so no figure was reported.
- **Access gap vs. absence:** the original PDF almost certainly contains a consolidated balance sheet (standard for an earnings release of this type), but the fixed snapshot did not reach it. This note therefore records an **evidence-access limitation**, not a conclusion that the source document lacks the fact.

## Risks and Limitations

- **Truncated snapshot:** only the first two pages of the release were accessible; all financial statements were beyond the truncation point [S1].
- **No fallback permitted:** external search, financial APIs, and reopening the URL were disallowed by the task constraints, so the gap could not be closed.
- **No inference:** balances, dates, or units were not inferred from the narrative (e.g., the $10.03 billion operating cash flow or the Nov. 28, 2025 period end) because those are not balance-sheet figures with column context [S1].
- **No investment recommendation** is made or implied.

## Conclusion

- The supplied release was opened and its accessible content (narrative highlights for Q4 and FY2025) is summarized above [S1].
- The four required balance-sheet fields — cash and cash equivalents, total assets, balance-sheet date, and reporting unit — are **Unavailable** from the accessible evidence, solely because the snapshot did not include the consolidated balance sheet or its header. This is an access limitation, not proof the document lacks the data.

## Sources

- [S1] Adobe Q4 FY2025 original earnings release (PDF), opened via web_fetch: https://www.adobe.com/cc-shared/assets/investor-relations/pdfs/01215202/a54gu6y5tegrrf.pdf — fixed snapshot covering pages 1–2 (narrative highlights and start of FY2026 targets table); financial statements not included in retrieved text.
