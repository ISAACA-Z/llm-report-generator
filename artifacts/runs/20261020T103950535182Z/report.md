# NVIDIA Balance-Sheet Briefing

## Executive Summary

NVIDIA Corporation (CIK 0001045810) reported total assets of USD 111,601,000,000 as of the reporting period ended 2025-01-26, per the SEC XBRL company-facts snapshot [S1]. The comparable prior fiscal year-end (2024-01-28) stood at USD 65,728,000,000, implying an increase of roughly USD 45.9 billion, or about 70%, year over year.

## Scope and Information Sources

This briefing relies solely on a single financial API snapshot: the SEC XBRL company-facts endpoint for CIK 0001045810, concept "Assets," queried with a filing-date cutoff of 2025-02-27 and a limit of four records [S1]. No additional searches, filings, or data sources were used. The concept is defined as the sum of the carrying amounts of all recognized assets as of the balance sheet date [S1].

## Background and Context

NVIDIA's fiscal year ends in late January. The snapshot therefore reflects fiscal year 2025 (ending 2025-01-26) and the prior fiscal year 2024 (ending 2024-01-28). The API returns both annual (10-K) and interim (10-Q) observations; interim figures are point-in-time balances, not cumulative amounts, and must not be added to annual figures.

## Key Findings

- Latest period: total assets of USD 111,601,000,000 as of 2025-01-26, filed 2025-02-26 on form 10-K [S1].
- Prior fiscal year-end: USD 65,728,000,000 as of 2024-01-28, filed 2025-02-26 on the same 10-K [S1].
- Interim observation: USD 96,013,000,000 as of 2024-10-27, filed 2024-11-20 on form 10-Q [S1].
- The 2024-01-28 balance appears in both the 10-K and the 10-Q; it is the same figure, not an additional data point.

## Detailed Analysis

The reporting end date (2025-01-26) is distinct from the filing date (2025-02-26): the former is the balance-sheet date to which the figure applies, the latter is when the 10-K was submitted. The year-over-year change from USD 65,728,000,000 to USD 111,601,000,000 is a reported fact; the interpretation that this reflects substantial balance-sheet growth is analytical. The interim 2024-10-27 balance of USD 96,013,000,000 indicates the increase was already underway before fiscal year-end, though the snapshot does not explain the drivers.

## Risks and Limitations

Evidence gaps: the snapshot provides no component breakdown of assets, no narrative explanation, and no data beyond the four returned records. Duplicated filings (the 2024-01-28 figure in both 10-K and 10-Q) were not double-counted. Units are USD; periods and filing dates are as returned. This briefing is not investment advice.

## Conclusion

As of 2025-01-26, NVIDIA reported total assets of USD 111,601,000,000, up from USD 65,728,000,000 a year earlier, based solely on the SEC XBRL snapshot [S1].

## Sources

- [S1] SEC NVIDIA CORP — Assets — https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json, snapshot `543984da3bc08a3e22c8174e25256de327d4856657ca8b01c10b0841cfe4ad92`, characters [0, 1064). Retrieved 2026-10-20T10:39:51.633204+00:00; publication date unverified.
