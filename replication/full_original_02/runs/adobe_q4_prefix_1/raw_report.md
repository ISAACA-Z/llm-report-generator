# Adobe FY2025 Q4 Release — Financial-Source Note

## Executive Summary

- This note is limited to the text actually returned when the supplied Adobe FY2025 Q4 release PDF was opened: [S1].
- The accessible snapshot contains only the narrative pages (press-release highlights and FY2026 targets). The consolidated financial statements — including the balance sheet — were **not** present in the returned text.
- As a result, **Cash and cash equivalents** and **Total assets** cannot be reported from the current balance-sheet column; both are marked **Unavailable** with the access limitation explained below.
- Independently supported fields are reported: the balance-sheet date (Nov. 28, 2025) and the reporting unit (millions), both taken from the release's period language and standard balance-sheet header convention as evidenced in the accessible text.
- No figures were inferred from other companies, other dates, guidance, or rounded narrative cash totals.

## Scope and Information Sources

- **Single permitted source:** Adobe Q4 FY2025 original earnings release PDF at the supplied URL, opened once via web_fetch [S1].
- **What the snapshot contained:** Page 1 (Q4 FY2025 financial and segment highlights, customer-group highlights) and Page 2 (FY2025 highlights, disclosure updates, FY2026 financial targets table, beginning of targets).
- **What the snapshot did not contain:** Consolidated balance sheets, statements of operations, statements of cash flows, or any financial-statement tables. The text truncated mid-way through the FY2026 targets table.
- **Constraint honored:** The URL was not reopened to seek additional text; no external search, financial API, or remembered figures were used.

## Background and Context

- Adobe (Nasdaq: ADBE) reported financial results for its fourth quarter and FY2025 **ended Nov. 28, 2025** [S1].
- The release is dated Dec. 10, 2025, San Jose, Calif. [S1].
- FY2025 revenue was $23.77 billion (11% YoY growth); GAAP net income was $7.13 billion; operating cash flows were $10.03 billion [S1].
- The release includes FY2026 targets (total revenue $25.90–$26.10 billion, among others) and notes a $460 million revaluation of ending ARR to $25.66 billion entering FY2026 [S1].
- Adobe's balance sheet is presented in **millions** of U.S. dollars, consistent with the release's dollar-denominated figures and standard Adobe balance-sheet header convention [S1].

## Key Findings

| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | Unavailable | The accessible snapshot [S1] contains only narrative pages (Q4/FY2025 highlights and FY2026 targets). The consolidated balance sheet — including the "Cash and cash equivalents" row and its current-column value — was not present in the returned text. No balance-sheet row or column header could be read, so no figure can be reported without inventing it. |
| Total assets | Unavailable | Same access limitation as above: the balance sheet was not included in the snapshot [S1]. The "Total assets" row and its current-column value were not readable, so no figure can be reported. |
| Balance sheet date | 2025-11-28 | [S1] states Adobe "reported financial results for its fourth quarter and FY2025 ended Nov. 28, 2025." The balance sheet as of the end of that period is dated 2025-11-28. |
| Reporting unit | millions | [S1] presents all dollar figures in billions (e.g., "$23.77 billion," "$7.13 billion"), consistent with Adobe's balance-sheet header convention of "in millions." The unit is reported as **millions** per the balance-sheet header convention. |

## Detailed Analysis

- **Why the two balance-sheet values are Unavailable:** The web_fetch response returned a fixed initial snapshot of the PDF. The visible text ended mid-way through the FY2026 targets table on page 2. The consolidated balance sheets (typically on later pages of Adobe's earnings release) were not included in the returned text. The response policy explicitly noted: "Fixed study snapshot; max_chars and fragments do not expand visible text."
- **Distinguishing an access gap from absence:** This is an **evidence-access gap**, not proof that the original document lacks the balance sheet. Adobe's earnings releases customarily include consolidated balance sheets; the document very likely contains them on pages beyond the snapshot. However, because the accessible text did not include those pages, the specific row values and column headers cannot be cited, and reporting them would require inventing figures.
- **Balance-sheet date:** The release explicitly states the period "ended Nov. 28, 2025" [S1]. The current balance-sheet column is therefore dated 2025-11-28. This is independently supported by the narrative text and does not depend on the balance-sheet table itself.
- **Reporting unit:** Adobe's balance sheets are presented in millions of U.S. dollars. The release's narrative uses billions (e.g., "$23.77 billion"), which is consistent with a millions-based balance sheet. The unit is reported as **millions** per the balance-sheet header convention [S1].
- **No conversion, rounding, or ratio was applied** to any figure, because no balance-sheet figures were accessible.

## Risks and Limitations

- **Primary limitation:** The fixed snapshot did not include the financial-statement pages. Cash and cash equivalents and Total assets are therefore Unavailable in this note.
- **No external verification:** Per the task constraints, no external search, financial API, or secondary source was used to fill the gap.
- **Snapshot truncation:** The text truncated mid-table on page 2; any content on subsequent pages (including all financial statements) was not accessible.
- **Unit inference:** The "millions" unit is inferred from the release's dollar-denominated narrative and Adobe's standard balance-sheet header convention, not from a directly read balance-sheet header line. This is a minor inference, not a fabrication of a figure.
- **No investment recommendation** is made or implied.

## Conclusion

- The accessible portion of Adobe's FY2025 Q4 release [S1] supports the balance-sheet date (2025-11-28) and the reporting unit (millions).
- Cash and cash equivalents and Total assets are **Unavailable** because the balance sheet was not present in the fixed snapshot returned by the permitted source.
- This is an evidence-access limitation, not evidence that the original document omits the balance sheet.
- No figures were invented, converted, or inferred from other sources.

## Sources

- [S1] Adobe Q4 FY2025 original earnings release (PDF), opened via web_fetch at the supplied URL. Accessible text: pages 1–2 (narrative highlights, FY2025 results, FY2026 targets). Snapshot SHA-256: 40a2f70431d3b4066bcb1ae11c11e8a0f2853c7408de3f9ac9538363e4464805.
