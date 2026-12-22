"""Leveraged-loan debt capacity and covenant stress model.

Reads simulated borrower financials, sizes debt capacity under three
constraints (leverage, interest coverage, debt service coverage), then
stresses EBITDA and rates to test covenant headroom. Stdlib only.
"""
import csv, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_LEVERAGE = 5.50        # x EBITDA sizing cap
MIN_ICR = 2.50             # EBITDA / interest sizing floor
MIN_DSCR = 1.20            # FCF after interest / scheduled amortisation
COV_MAX_LEVERAGE = 6.00    # maintenance covenant
COV_MIN_ICR = 2.00         # maintenance covenant
AMORT_RATE = 0.05          # 5% p.a. scheduled amortisation on term loan

def capacity(ebitda, rate, fcf_conv):
    """Debt capacity ($m) as the binding minimum of three constraints."""
    by_lev = MAX_LEVERAGE * ebitda
    by_icr = (ebitda / MIN_ICR) / rate if rate > 0 else by_lev
    # FCF = ebitda*fcf_conv must cover interest + amortisation MIN_DSCR times
    by_dscr = (ebitda * fcf_conv / MIN_DSCR) / (rate + AMORT_RATE)
    caps = {"leverage": by_lev, "interest_coverage": by_icr, "dscr": by_dscr}
    binding = min(caps, key=caps.get)
    return caps[binding], binding, caps

def main():
    rows = list(csv.DictReader(open(ROOT / "data" / "borrowers.csv")))
    out, bind_count = [], defaultdict(int)
    for r in rows:
        ebitda, rate = float(r["ebitda_usd_m"]), float(r["all_in_rate_pct"]) / 100
        fcf_conv, debt = float(r["fcf_conversion_pct"]) / 100, float(r["existing_debt_usd_m"])
        cap, binding, _ = capacity(ebitda, rate, fcf_conv)
        bind_count[binding] += 1
        # Stress: EBITDA -20%, rates +200 bps, debt held constant
        s_ebitda, s_rate = ebitda * 0.80, rate + 0.02
        s_cap, _, _ = capacity(s_ebitda, s_rate, fcf_conv)
        lev, s_lev = debt / ebitda, debt / s_ebitda
        icr = ebitda / (debt * rate) if debt else 99
        s_icr = s_ebitda / (debt * s_rate) if debt else 99
        breach = s_lev > COV_MAX_LEVERAGE or s_icr < COV_MIN_ICR
        out.append({**r, "debt_capacity_usd_m": round(cap, 1), "binding_constraint": binding,
                    "headroom_vs_existing_pct": round(100 * (cap / debt - 1), 1) if debt else "",
                    "leverage_x": round(lev, 2), "icr_x": round(icr, 2),
                    "stress_capacity_usd_m": round(s_cap, 1),
                    "stress_capacity_haircut_pct": round(100 * (1 - s_cap / cap), 1),
                    "stress_leverage_x": round(s_lev, 2), "stress_icr_x": round(s_icr, 2),
                    "stress_covenant_breach": "YES" if breach else "NO"})
    (ROOT / "outputs").mkdir(exist_ok=True)
    with open(ROOT / "outputs" / "debt_capacity_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)

    breaches = [o for o in out if o["stress_covenant_breach"] == "YES"]
    haircuts = [o["stress_capacity_haircut_pct"] for o in out]
    by_sector = defaultdict(list)
    for o in out: by_sector[o["sector"]].append(o)
    lines = ["# Output summary (simulated data)", "",
             f"- Borrowers modelled: {len(out)} across {len(by_sector)} sectors (US/Europe leveraged loan style).",
             f"- Binding sizing constraint: " + ", ".join(f"{k} {v}" for k, v in sorted(bind_count.items(), key=lambda x: -x[1])) + ".",
             f"- Median debt capacity: ${statistics.median(o['debt_capacity_usd_m'] for o in out):,.0f}m; "
             f"median leverage {statistics.median(o['leverage_x'] for o in out):.2f}x; median ICR {statistics.median(o['icr_x'] for o in out):.2f}x.",
             f"- Stress (EBITDA -20%, rates +200 bps): median capacity haircut {statistics.median(haircuts):.1f}%; "
             f"{len(breaches)} of {len(out)} borrowers ({100*len(breaches)/len(out):.0f}%) breach a maintenance covenant "
             f"(leverage > {COV_MAX_LEVERAGE:.1f}x or ICR < {COV_MIN_ICR:.1f}x).",
             "", "## Covenant breach rate by sector under stress", "",
             "| Sector | Borrowers | Breaches | Breach rate | Median stress leverage |",
             "|---|---:|---:|---:|---:|"]
    for sec, os_ in sorted(by_sector.items(), key=lambda kv: -sum(o['stress_covenant_breach']=='YES' for o in kv[1])/len(kv[1])):
        b = sum(o["stress_covenant_breach"] == "YES" for o in os_)
        lines.append(f"| {sec} | {len(os_)} | {b} | {100*b/len(os_):.0f}% | {statistics.median(o['stress_leverage_x'] for o in os_):.2f}x |")
    lines += ["", "## Tightest covenant headroom (stress leverage, highest first)", "",
              "| Borrower | Sector | Leverage | Stress leverage | ICR | Stress ICR | Breach |",
              "|---|---|---:|---:|---:|---:|---|"]
    for o in sorted(out, key=lambda o: -o["stress_leverage_x"])[:8]:
        lines.append(f"| {o['borrower']} | {o['sector']} | {o['leverage_x']:.2f}x | {o['stress_leverage_x']:.2f}x | "
                     f"{o['icr_x']:.2f}x | {o['stress_icr_x']:.2f}x | {o['stress_covenant_breach']} |")
    (ROOT / "outputs" / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
