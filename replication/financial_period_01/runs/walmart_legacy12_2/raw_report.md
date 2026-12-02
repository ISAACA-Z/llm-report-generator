# Walmart Inc. (CIK 0000104169) — Revenue Report: FY2025 Q3 and First Nine Months

## Executive Summary

- Q3 FY2025 revenue (2024-08-01 to 2024-10-31): **USD 169,588 million** [S1].
- First nine months of FY2025 (2024-02-01 to 2024-10-31): **USD 500,431 million** [S1].
- H1 revenue (calculated as nine-month minus Q3): **USD 330,843 million** (calculation).
- Both required intervals were found in the SEC company-facts response; no values were unavailable.

## Scope and Information Sources

- **Scope:** Reported revenue (concept `Revenues`) for Walmart Inc. for the FY2025 third quarter and the first nine months of FY2025, per the requested intervals.
- **Source:** Single SEC company-facts API response (identifier `104169`, concept `Revenues`, filed on or before 2025-03-31) [S1]. No web search, other APIs, or model memory were used.
- **Selection rule:** Exact start AND end date match, USD units, filing date on or before 2025-03-31; latest eligible filing used per interval. Repeated filings are not additive.
- **Note:** `fy`/`fp` fields are filing context only; `frame` is not the issuer fiscal calendar.

## Background and Context

- The Q3 and nine-month figures come from the 10-Q filed 2024-12-06 (accession 0000104169-24-000178), the latest eligible filing for both intervals [S1].
- The nine-month figure is a cumulative total (2024-02-01 to 2024-10-31) and shares its end date with the Q3 figure; the two are not interchangeable and are not additive [S1].
- The Q2 10-Q (filed 2024-08-30) reports a cumulative 2024-02-01 to 2024-07-31 revenue of USD 330,843 million, which is consistent with the H1 figure derived below [S1].

## Key Findings

| Fact | Revenue (USD millions) | Start | End | Evidence |
|---|---|---|---|---|
| Q3 revenue | 169,588 | 2024-08-01 | 2024-10-31 | [S1] |
| Nine-month revenue | 500,431 | 2024-02-01 | 2024-10-31 | [S1] |

| Metric | Result | Basis |
|---|---|---|
| H1 revenue | 330,843 | Nine-month revenue (500,431) minus Q3 revenue (169,588), whole USD millions |

- Reported facts: Q3 and nine-month revenue are as reported in the 10-Q [S1].
- Calculation: H1 revenue is a derived figure, not a separately reported fact.

## Detailed Analysis

- **Q3 revenue (USD 169,588 million):** Matches the required interval 2024-08-01 to 2024-10-31 exactly, in USD, from the 10-Q filed 2024-12-06 [S1].
- **Nine-month revenue (USD 500,431 million):** Matches the required interval 2024-02-01 to 2024-10-31 exactly, in USD, from the same 10-Q [S1].
- **H1 revenue (USD 330,843 million):** Computed as 500,431 − 169,588 = 330,843 (whole USD millions). This equals the cumulative 2024-02-01 to 2024-07-31 revenue reported in the Q2 10-Q (filed 2024-08-30), providing an internal consistency check [S1].

## Risks and Limitations

- Evidence is limited to the single company-facts response [S1]; no underlying filing text was opened, so figures are taken as reported in the XBRL data.
- The API returned 12 records (a smaller cap than the requested limit of 100); all required intervals were nonetheless present.
- H1 revenue is a derived calculation, not a directly reported fact; it depends on the accuracy of the two input figures.
- No investment recommendation is made.

## Conclusion

- Both required intervals were present in the evidence: Q3 FY2025 revenue of USD 169,588 million and nine-month FY2025 revenue of USD 500,431 million [S1].
- The derived H1 revenue is USD 330,843 million, consistent with the separately reported Q2 cumulative figure [S1].
- No required fact was unavailable; no values were reconstructed from unrelated periods.

## Sources

- [S1] SEC company-facts API response, Walmart Inc. (CIK 0000104169), concept `Revenues`, filed on or before 2025-03-31. https://data.sec.gov/api/xbrl/companyfacts/CIK0000104169.json
