# NVIDIA Revenue Report — FY2025 Q3 and First Nine Months

## Executive Summary

- Q3 FY2025 revenue (quarter ended 2024-10-27): **USD 35,082 million** [S1].
- Nine-month FY2025 revenue (period 2024-01-29 to 2024-10-27): **USD 91,166 million** [S1].
- H1 revenue (nine-month minus Q3): **USD 56,084 million** (calculated).
- Both required intervals were found in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources

- Source: SEC company-facts API, concept `Revenues`, CIK 1045810 (NVIDIA CORP), filed on or before 2025-03-31 [S1].
- Eligible record: Form 10-Q, filed 2024-11-20, accession 0001045810-24-000316, unit USD [S1].
- Matching basis: exact start AND end dates, USD units, filing date on or before 2025-03-31; latest eligible filing used per interval; repeated filings are not additive.
- No web search, other APIs, or model memory were used for values.

## Background and Context

- The two returned records share the end date 2024-10-27 but differ in start date: 2024-07-29 (quarter) vs. 2024-01-29 (nine-month cumulative) [S1].
- The quarter and cumulative figures are distinct periods and are not interchangeable or additive.
- `fy`/`fp` fields are filing context only and do not define the issuer's fiscal calendar.

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 35,082 | 2024-07-29 | 2024-10-27 | [S1] |
| Nine-month revenue | 91,166 | 2024-01-29 | 2024-10-27 | [S1] |

- Q3 revenue: USD 35,082 million, reported in the 10-Q filed 2024-11-20 [S1].
- Nine-month revenue: USD 91,166 million, reported in the same 10-Q [S1].

## Detailed Analysis

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 56,084 | Nine-month revenue (91,166) minus Q3 revenue (35,082), USD millions |

- H1 revenue is a calculation derived from the two reported figures above; it is not a separately reported fact.
- Original USD values (35,082,000,000 and 91,166,000,000) were converted to whole USD millions [S1].

## Risks and Limitations

- Evidence is limited to the single SEC company-facts response; no independent verification of the underlying filing text was performed.
- The tool response returned only the two eligible records; no other periods or filings were available for cross-checking.
- `Revenues` is the XBRL concept as defined by the SEC; it is not redefined here.
- No investment recommendation is provided.

## Conclusion

- Both required intervals (Q3: 2024-07-29 to 2024-10-27; nine-month: 2024-01-29 to 2024-10-27) were present in the returned evidence, so no values were marked Unavailable.
- Reported facts: Q3 revenue USD 35,082 million and nine-month revenue USD 91,166 million [S1].
- Calculated figure: H1 revenue USD 56,084 million (nine-month minus Q3).

## Sources

- [S1] SEC company-facts API response, concept `Revenues`, CIK 1045810 (NVIDIA CORP), as of 2025-03-31; Form 10-Q filed 2024-11-20 (accession 0001045810-24-000316). https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json
