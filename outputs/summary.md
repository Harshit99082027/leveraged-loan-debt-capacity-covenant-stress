# Output summary (simulated data)

- Borrowers modelled: 36 across 6 sectors (US/Europe leveraged loan style).
- Binding sizing constraint: dscr 27, interest_coverage 7, leverage 2.
- Median debt capacity: $974m; median leverage 4.54x; median ICR 2.81x.
- Stress (EBITDA -20%, rates +200 bps): median capacity haircut 31.3%; 22 of 36 borrowers (61%) breach a maintenance covenant (leverage > 6.0x or ICR < 2.0x).

## Covenant breach rate by sector under stress

| Sector | Borrowers | Breaches | Breach rate | Median stress leverage |
|---|---:|---:|---:|---:|
| Industrials | 6 | 6 | 100% | 6.29x |
| Business Services | 6 | 4 | 67% | 6.31x |
| Consumer | 6 | 4 | 67% | 5.87x |
| Software / Technology | 6 | 3 | 50% | 5.21x |
| Healthcare | 6 | 3 | 50% | 5.13x |
| Media / Telecom | 6 | 2 | 33% | 5.05x |

## Tightest covenant headroom (stress leverage, highest first)

| Borrower | Sector | Leverage | Stress leverage | ICR | Stress ICR | Breach |
|---|---|---:|---:|---:|---:|---|
| Borrower B04 | Consumer | 5.86x | 7.33x | 2.04x | 1.32x | YES |
| Borrower E06 | Media / Telecom | 5.82x | 7.28x | 2.18x | 1.39x | YES |
| Borrower B05 | Industrials | 5.59x | 6.98x | 2.03x | 1.32x | YES |
| Borrower A05 | Industrials | 5.51x | 6.89x | 2.04x | 1.33x | YES |
| Borrower F01 | Software / Technology | 5.37x | 6.71x | 1.94x | 1.29x | YES |
| Borrower F06 | Media / Telecom | 5.30x | 6.62x | 2.66x | 1.66x | YES |
| Borrower D03 | Business Services | 5.16x | 6.46x | 2.22x | 1.45x | YES |
| Borrower F04 | Consumer | 5.14x | 6.42x | 2.72x | 1.70x | YES |
