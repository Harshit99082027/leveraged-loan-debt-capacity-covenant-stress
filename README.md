# Leveraged Loan Debt Capacity and Covenant Stress Model

Sizes how much debt a leveraged borrower can actually support, and how
much covenant headroom survives a downside case. Built to mirror the
credit work behind leveraged loan / high yield financing: ratio analysis
on profit and loss, balance sheet and cash flow drivers, financial
modelling of debt capacity, and post-transaction monitoring of covenant
headroom across US and European borrowers.

**Data: simulated.** `data/borrowers.csv` contains 36 fictional
borrowers across 6 sectors (including US technology) with revenue,
EBITDA, existing debt, all-in rate and free-cash-flow conversion drawn
from plausible leveraged-loan ranges. No real borrower, bank or market
data is used, and results are illustrative, not investment advice.

## Method

Debt capacity is the binding minimum of three sizing constraints:

1. **Leverage cap:** 5.50x EBITDA.
2. **Interest coverage floor:** EBITDA / interest of at least 2.50x at
   the borrower's all-in rate.
3. **Debt service coverage floor:** free cash flow (EBITDA x FCF
   conversion) covers interest plus 5% scheduled amortisation at
   least 1.20x.

The model then applies a combined stress (EBITDA -20%, all-in rates
+200 bps, debt held constant) and tests maintenance covenants of
maximum 6.00x leverage and minimum 2.00x interest coverage, reporting
the capacity haircut and breach flag per borrower and by sector.

## Findings (simulated portfolio)

- Cash flow, not the leverage cap, sizes most deals: the DSCR
  constraint binds for 27 of 36 borrowers, interest coverage for 7,
  and the 5.50x leverage cap for only 2. Sizing off leverage alone
  would overstate capacity for three quarters of the book.
- Median debt capacity is $974m at median leverage of 4.54x and
  median interest coverage of 2.81x.
- Under the combined stress the median capacity haircut is 31.3%, and
  22 of 36 borrowers (61%) breach at least one maintenance covenant,
  which argues for pricing and covenant-lite headroom being negotiated
  on stressed, not spot, EBITDA.

Full per-borrower results are in `outputs/debt_capacity_results.csv`
and the sector summary in `outputs/summary.md`.

## How to run

```bash
python3 debt_capacity.py
```

Python 3 standard library only. Reads `data/borrowers.csv`, writes
`outputs/debt_capacity_results.csv` and `outputs/summary.md`, and
prints the summary.

## Limitations

- Simulated, single-period financials: no forecast EBITDA path,
  synergies, add-backs, cash netting rules or revolver drawings.
- One all-in rate per borrower; no tranche structure (term loan A/B,
  notes), hedging, fees, OID or original-issue pricing analysis.
- Covenant levels are illustrative maintenance tests; many leveraged
  loans are covenant-lite, where the same math is a monitoring
  early-warning test rather than a legal breach.
