# Netflix FY2025 Q4 Shareholder Letter — Financial-Source Note

## Executive Summary
- Source: Netflix Q4 FY2025 shareholder letter (dated January 20, 2026), opened via web fetch [S1].
- From the Consolidated Balance Sheets (in thousands), current column "As of December 31, 2025":
  - Cash and cash equivalents: **9,033,681** (thousands) [S6].
  - Total assets: **55,596,993** (thousands) [S6].
- Balance sheet date: **2025-12-31** [S6]. Reporting unit: **thousands**, per the statement header "(in thousands)" [S6].
- All four required table fields were established from the accessible extracted text; no field required an "Unavailable" designation.

## Scope and Information Sources
- Single permitted source: the supplied PDF at the given URL, opened once with web_fetch; the fixed initial snapshot covered pages 1–2 (letter and summary results) [S1].
- The full document text (17 pages, 58,687 characters, complete extraction, no failed pages) was archived in the workspace; the balance-sheet pages were located via workspace search/read tools [S3][S5][S6].
- No external searches, financial APIs, or remembered figures were used. No other documents were consulted.

## Background and Context
- The letter reports FY2025 results: revenue of $45.2B (+16% YoY), operating margin of 29.5%, and Q4 revenue growth of 18% YoY, with paid memberships crossing 325M during Q4 [S1].
- 2026 guidance: revenue of $50.7B–$51.7B (+12%–14% YoY), ad revenue expected to roughly double, and operating margin of 31.5% [S1].
- The letter notes the pending Warner Bros. acquisition, a $59B bridge facility commitment (December 4), and subsequent refinancing steps, including an increase to $42.2B of aggregate bridge commitments on January 19, 2026 [S2].
- The balance sheet is presented in thousands and is marked "(unaudited)" for the comparative December 31, 2024 column [S6].

## Key Findings
| Item | Value | Evidence |
|---|---|---|
| Cash and cash equivalents | 9,033,681 | [S6] — "Consolidated Balance Sheets (in thousands) As of December 31, 2025 … Cash and cash equivalents $ 9,033,681 $ 7,804,733" (current column = December 31, 2025; comparative 7,804,733 is December 31, 2024) |
| Total assets | 55,596,993 | [S6] — same statement: "Total assets $ 55,596,993 $ 53,630,374" (current column = December 31, 2025) |
| Balance sheet date | 2025-12-31 | [S6] — statement header "As of December 31, 2025" (current column) |
| Reporting unit | thousands | [S6] — statement header "Consolidated Balance Sheets (in thousands)" |

- The current-column values were taken from the first (December 31, 2025) column; the second column (December 31, 2024: cash 7,804,733; total assets 53,630,374) is the comparative prior-year column and was not used [S6].
- Amounts are copied verbatim in the original unit (thousands), with no conversion, rounding, or ratio computation.

## Detailed Analysis
- **Column identification.** The balance-sheet header lists two date columns: "December 31, 2025" and "December 31, 2024 (unaudited)" [S6]. The first numeric value on each row corresponds to the current (2025) column, consistent with the statement's left-to-right layout and with the non-GAAP net debt reconciliation, which uses 9,033,681 as "Cash and cash equivalents" as of December 31, 2025 [S4].
- **Cross-checks (context only, not used for the table values).**
  - Narrative: "We ended the quarter with gross debt of $14.5B and cash and cash equivalents of $9.0B" [S2] — consistent with 9,033,681 thousands, but the table value comes from the balance-sheet row, not this rounded narrative figure.
  - Non-GAAP net debt reconciliation (as of December 31, 2025): total debt 14,462,836; add debt issuance costs/OID 56,139; less cash and cash equivalents (9,033,681); less short-term investments (28,678); net debt 5,456,616 [S4]. This corroborates the cash figure and unit but was not the source of the table value.
- **Unit.** The header "(in thousands)" governs both reported amounts [S6]; the summary-results table on page 1 uses a different unit ("in millions except per share data") [S1] and was not used for these fields.

## Risks and Limitations
- **Extraction fidelity.** The archive carries an explicit limitation: "No OCR or semantic/table fidelity guarantee" [S6]. Column-to-value alignment was inferred from the extracted text layout; a bare number without its column context would be insufficient, so the header and row context were read together [S6].
- **Unaudited statement.** The balance sheet is part of the shareholder letter and is marked "(unaudited)" for the comparative column [S6]; it is not a substitute for the audited 10-K.
- **Evidence-access gap vs. absence.** All four required fields were established from accessible text; there is no access gap for these fields. The initial web_fetch snapshot alone did not include the balance sheet (pages 1–2 only) [S1]; the workspace archive of the same document supplied the needed pages [S6]. This is an access limitation of the initial snapshot, not evidence that the original document lacks the facts.
- **Scope.** This note reports only the four requested balance-sheet fields plus brief context; it does not restate other financials, and it provides no investment recommendation.

## Conclusion
- The supplied FY2025 Q4 shareholder letter establishes, from its Consolidated Balance Sheets (in thousands, current column as of December 31, 2025): cash and cash equivalents of 9,033,681 and total assets of 55,596,993, as of 2025-12-31 [S6].
- Both figures are corroborated (without being sourced) by the letter's narrative and non-GAAP net debt reconciliation [S2][S4].
- No field was unavailable; the only limitation is the extraction-fidelity caveat noted above.

## Sources
- [S1] Netflix Q4 FY2025 shareholder letter (FINAL-Q4-25-Shareholder-Letter.pdf), initial snapshot, pages 1–2 (letter, summary results, 2026 forecast) — https://s22.q4cdn.com/959853165/files/doc_financials/2025/q4/FINAL-Q4-25-Shareholder-Letter.pdf
- [S2] Same document, workspace excerpt (chars 22575–24575): capital allocation, repurchases, gross debt/cash narrative, bridge facility.
- [S3] Same document, workspace excerpt (chars 46710–48710): Consolidated Balance Sheets, page 13.
- [S4] Same document, workspace excerpt (chars 58178–58687): Non-GAAP Net Debt reconciliation as of December 31, 2025.
- [S5] Same document, workspace excerpt (chars 47059–49059): Consolidated Balance Sheets and start of Consolidated Statements of Cash Flows.
- [S6] Same document, workspace excerpt (chars 46600–47800): Consolidated Balance Sheets header "(in thousands)", columns "As of December 31, 2025 / December 31, 2024 (unaudited)", and the Cash and cash equivalents and Total assets rows.
