# Salesforce FY2025 Q4 — Financial-Source Note

## Executive Summary
- Source: Salesforce Q4 FY2025 earnings press release with financials (fiscal year ended January 31, 2025), published February 26, 2025 [S1].
- From the Condensed Consolidated Balance Sheets (in millions), current column dated January 31, 2025:
  - Cash and cash equivalents: **$8,848** (millions) [S5].
  - Total assets: **$102,928** (millions) [S5].
- Amounts are copied verbatim from the balance sheet in its original unit (millions); no conversion, rounding, or ratios applied.
- All four required table fields are established by the accessible evidence; no field is Unavailable.

## Scope and Information Sources
- Single permitted source: the supplied Q4 FY25 release PDF, opened via web_fetch and archived as workspace document [S1].
- Workspace search/read tools were used to extend the fixed initial snapshot to the balance-sheet pages [S2][S4][S5].
- No external searches, financial APIs, other URLs, or remembered figures were used.
- The initial fetch snapshot was fixed; the archive (16 pages, complete extraction per archive metadata) was searched for the balance-sheet rows and column headers.

## Background and Context
- The release covers Salesforce's fourth quarter and full fiscal year ended January 31, 2025 [S1].
- The balance sheet is titled "Salesforce, Inc. Condensed Consolidated Balance Sheets (in millions)" with two columns: January 31, 2025 (current) and January 31, 2024 (comparative) [S5].
- Per instructions, only the current column (January 31, 2025) is reported; the comparative column ($8,472 cash; $99,823 total assets) is not used [S5].

## Key Findings
| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | $8,848 | [S5] — "Condensed Consolidated Balance Sheets (in millions) January 31, 2025 January 31, 2024 … Cash and cash equivalents $ 8,848 $ 8,472" (current column, January 31, 2025) |
| Total assets | $102,928 | [S5] — same statement header; "Total assets $ 102,928 $ 99,823" (current column, January 31, 2025) |
| Balance sheet date | 2025-01-31 | [S5] — column header "January 31, 2025" of the current column |
| Reporting unit | millions | [S5] — statement header "(in millions)" |

## Detailed Analysis
- **Cash and cash equivalents — $8,848 (millions):** The row "Cash and cash equivalents $ 8,848 $ 8,472" appears under "Current assets" in the Condensed Consolidated Balance Sheets; the first figure aligns with the January 31, 2025 column [S5]. The same figure appears in the statement of cash flows ("Cash and cash equivalents, end of period $ 8,848"), but that statement was not used as the basis, per instructions [S3].
- **Total assets — $102,928 (millions):** The row "Total assets $ 102,928 $ 99,823" is the final asset line of the same statement; the first figure is the January 31, 2025 column value [S5]. It is corroborated by "Total liabilities and stockholders' equity $ 102,928" in the same statement [S5].
- **Balance sheet date — 2025-01-31:** The current column header reads "January 31, 2025" [S5], consistent with the release's stated fiscal year end [S1].
- **Reporting unit — millions:** The statement header states "(in millions)" [S5]; both amounts are reported in that unit without conversion.
- **Excluded sources (per instructions):** the cash-flow statement's cash line (which excludes restricted cash), any net-debt reconciliation, guidance figures, and the comparative January 31, 2024 column were not used to establish the table values [S3][S5].

## Risks and Limitations
- **Evidence-access gap vs. absence:** The initial web_fetch returned a fixed snapshot (pages 1–3 only). The balance-sheet facts were nonetheless established by extending the archived document with workspace search/read [S5]; this is not a gap. No required field had to be marked Unavailable.
- **Extraction fidelity:** The archive carries an explicit limitation — "No OCR or semantic/table fidelity guarantee" — so column alignment in the extracted text (first figure = current column) is inferred from the header order "January 31, 2025 January 31, 2024" [S5].
- **Units:** Values are as printed (millions); no independent verification of the underlying 10-K was performed, per the single-source constraint.
- **Publication date:** The release is dated February 26, 2025 [S1]; filing-date eligibility was not assessed.

## Conclusion
- The supplied Q4 FY25 release establishes, from its Condensed Consolidated Balance Sheets (in millions), current column dated January 31, 2025: cash and cash equivalents of $8,848 and total assets of $102,928 [S5].
- All four required table fields are supported by actually read passages showing the relevant rows together with the current-column date and unit header.
- No investment recommendation is made.

## Sources
- [S1] Salesforce, "Salesforce Announces Fourth Quarter and Fiscal Year 2025 Results," Q4 FY25 earnings press release with financials, February 26, 2025 — https://s205.q4cdn.com/626266368/files/doc_financials/2025/q4/CRM-Q4-FY25-Earnings-Press-Release-w-financials.pdf (initial snapshot, pages 1–3).
- [S2] Same document, archived excerpt (chars 20402–22402): balance-sheet header, cash row, total assets row, liabilities/equity section.
- [S3] Same document, archived excerpt (chars 24291–26291): statement of cash flows ending cash lines and RPO table (context only; not used for table values).
- [S4] Same document, archived excerpt (chars 21102–23102): total assets row and statement-of-cash-flows header (context).
- [S5] Same document, archived excerpt (chars 20402–21602): "Condensed Consolidated Balance Sheets (in millions) January 31, 2025 January 31, 2024 … Cash and cash equivalents $ 8,848 $ 8,472 … Total assets $ 102,928 $ 99,823" — primary evidence for all four table rows.
