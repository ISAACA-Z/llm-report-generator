# Netflix FY2025 Q4 — Financial-Source Note

## Executive Summary
- This note is limited to the single supplied source: Netflix's FY2025 Q4 shareholder letter (PDF) [S1].
- The accessible snapshot of that PDF contains only the first two pages: the shareholder narrative and the "summary results, and forecast for Q1" table (in millions except per share data) [S1].
- The balance sheet is **not** present in the accessible text. Consequently, **Cash and cash equivalents**, **Total assets**, and the **Balance sheet date** cannot be established from the supplied source and are reported as **Unavailable** (an evidence-access gap, not proof the document lacks them).
- The **Reporting unit** is independently supported: the letter is Netflix's own shareholder communication, and the summary table is presented in millions [S1].
- No investment recommendation is made.

## Scope and Information Sources
- **Single source used:** Netflix FY2025 Q4 shareholder letter, opened via web_fetch at the supplied URL [S1].
- **What the snapshot returned:** Page 1 (dated "January 20, 2026") narrative plus the summary results/forecast table; Page 2 "Q4 Results and Forecast" narrative [S1].
- **Access limitation:** The fetch returned a fixed initial snapshot. The response policy states "Fixed study snapshot; max_chars and fragments do not expand visible text," and the text is truncated mid-sentence on page 2. The balance sheet (and cash-flow statement) pages were not included in the visible text [S1].
- **Excluded by design:** No external search, no financial APIs, no other URLs, and no remembered figures were used.

## Background and Context
- The letter reports full-year 2025 results: revenue of $45.2B (+16% YoY, +17% FX-neutral) and operating margin of 29.5% (+3 points); ad revenue rose more than 2.5x to over $1.5B [S1].
- Q4 2025: revenue up 18% YoY; the company crossed the 325M paid memberships milestone; operating income rose 30% YoY [S1].
- 2026 outlook: revenue forecast of $50.7B–$51.7B (+12%–14% YoY), ad revenue expected to roughly double, and operating margin of 31.5% [S1].
- The summary table is explicitly labeled "(in millions except per share data)" and spans Q4'24 through Q1'26 Forecast [S1].

## Key Findings
- **Balance-sheet fields are not accessible** in the supplied snapshot; the required table below reflects that.
- **Reporting unit** is supported by the letter's own framing and the table's "in millions" header [S1].
- The only cash-related figures visible are **flow** metrics (Net cash provided by operating activities; Free Cash Flow), which are **not** balance-sheet cash and are therefore not used for the cash row [S1].

### Required Table
| Item | Value | Evidence |
| --- | --- | --- |
| Cash and cash equivalents | Unavailable | Not present in the accessible snapshot; only the narrative and summary results table (pages 1–2) were returned, and the balance sheet was not in the visible text [S1]. |
| Total assets | Unavailable | Not present in the accessible snapshot; the balance sheet was not in the visible text [S1]. |
| Balance sheet date | Unavailable | No balance-sheet column header/date is visible in the accessible text; the only dates shown are the letter date (January 20, 2026) and the summary table's period columns (Q4'24–Q1'26 Forecast) [S1]. |
| Reporting unit | Netflix (in millions) | The letter is Netflix's shareholder communication, and the summary table header reads "(in millions except per share data)" [S1]. |

## Detailed Analysis
- **Why the cash and assets rows are Unavailable:** The task requires the current balance-sheet column, copied in the original unit without conversion. The accessible text contains no balance sheet, so no row, no current-column date, and no unit header for a balance sheet can be cited. A bare number without its column context is insufficient, and no such number is available [S1].
- **Why the cash-flow figures were not used:** The visible table shows "Net cash provided by operating activities" (e.g., $2,112 for Q4'25) and "Free Cash Flow" (e.g., $1,872 for Q4'25). These are period cash-flow measures, not a balance-sheet cash balance, and the task explicitly directs against using the statement of cash flows for the cash row [S1].
- **Why the balance-sheet date is Unavailable:** The only date-like labels in the accessible text are the letter's date (January 20, 2026) and the summary table's period columns (Q4'24, Q1'25, Q2'25, Q3'25, Q4'25, Q1'26 Forecast). None is a balance-sheet "as of" date, so a YYYY-MM-DD balance-sheet date cannot be established [S1].
- **Reporting unit:** The summary table header "(in millions except per share data)" supports "millions" as the unit for the figures that are visible; the reporting entity is Netflix [S1].

## Risks and Limitations
- **Evidence-access gap vs. absence:** The balance sheet is likely present in the full PDF (typical for a shareholder letter), but it was **not** in the accessible snapshot. This is an access limitation, not proof that the original document lacks the balance sheet.
- **Fixed snapshot:** The fetch policy states the snapshot cannot be enlarged via max_chars or page fragments, and the text is truncated on page 2; later pages (including any balance sheet) were not retrievable through the permitted tool [S1].
- **No cross-source inference:** Balances, dates, and units were not inferred from other companies, other dates, forecasts, or rounded narrative cash totals, per the task constraints.
- **Date eligibility:** The source carries a note that "Publication date/cutoff eligibility requires review" [S1].

## Conclusion
- From the supplied FY2025 Q4 shareholder letter, the only balance-sheet-related field that can be independently supported is the **Reporting unit** (Netflix, figures in millions) [S1].
- **Cash and cash equivalents**, **Total assets**, and the **Balance sheet date** are **Unavailable** because the balance sheet was not in the accessible snapshot of the PDF; this reflects an evidence-access gap, not confirmation that the document omits them [S1].
- No investment recommendation is provided.

## Sources
- [S1] Netflix FY2025 Q4 shareholder letter (PDF), opened via web_fetch at the supplied URL. Accessible content: page 1 narrative and summary results/forecast table ("in millions except per share data," columns Q4'24–Q1'26 Forecast); page 2 "Q4 Results and Forecast" narrative (truncated). Fixed snapshot; balance sheet not in visible text.
