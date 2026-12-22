"""Checks for the numerical comparisons in the EV charging review.
H. Hamam, MIT licence. Python 3.9 or later, no external libraries."""
import csv
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent if "__file__" in globals() else Path(".")


def rows(name):
    with (base / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def close(a, b, tol):
    if abs(a - b) > tol:
        raise ValueError(f"{a} differs from {b}")


# 1. Report counts (Table 1 and Section 3)
R = rows("Referrals.csv")
status = Counter(r["Status"] for r in R)
print("Reports by status:", dict(status), "total", len(R))
print("Use of retained reports:", dict(Counter(r["Use"] for r in R if r["Use"])))
ieee = [r for r in R if r["Source"] == "IEEE"]
paired = {"Initial local", "First reconsideration", "Second reconsideration"}
print("IEEE referrals:", len(ieee), "paired:", sum(r["Group"] in paired for r in ieee),
      "share of retained: %.2f%%" % (100 * sum(r["Status"] == "Include" for r in ieee) / status["Include"]))

# 2. Fleet schedules (Table 2, Tables S1 to S3). Strategy 1 uncontrolled, 2 price, 3 marginal emissions, 4 joint
F = {}
for r in rows("EV009.csv"):
    F.setdefault((r["Day"], r["Fleet"]), {})[r["Strategy"]] = (float(r["Cost_yuan"]), float(r["Emissions_kg"]))
lo, hi, bill, emis = [], [], [], []
print("Day, fleet: extra bill, avoided kg, P to J, J to M, margin at 420")
for (day, fleet), s in F.items():
    U, P, M, J = s["1"], s["2"], s["3"], s["4"]
    extra, avoided = J[0] - P[0], P[1] - J[1]
    pj, jm = 1000 * extra / avoided, 1000 * (M[0] - J[0]) / (J[1] - M[1])
    if not (P[0] < J[0] < M[0] and P[1] > J[1] > M[1] and pj < jm and J[0] < U[0] and J[1] < U[1]):
        raise ValueError("Ordering of the schedules does not hold")
    lo.append(pj); hi.append(jm)
    bill.append(100 * (1 - J[0] / U[0])); emis.append(100 * (1 - J[1] / U[1]))
    print(f"{day} {fleet}: {extra:.2f}, {avoided:.2f}, {pj:.1f}, {jm:.1f}, {0.42 * avoided - extra:.2f}")
print(f"Thresholds {min(lo):.1f} to {max(lo):.1f}; common interval {max(lo):.0f} to {min(hi):.0f} yuan per tonne")
print(f"Joint schedule saves {min(bill):.2f} to {max(bill):.2f}% of the bill and {min(emis):.2f} to {max(emis):.2f}% of emissions")

# 3. Grid investment (Fig. 3)
for inc in (58.3, 77.4, 78.8, 80.2):
    print(f"{inc}% of the increment = {inc * 88.4 / 188.4:.1f}% of the total")

# 4. Aggregation of savings (Section 5.4)
S = rows("Swap.csv")
diff = sum(round(100 * (1 - float(r["Strategy kg CO2e"]) / float(r["Baseline kg CO2e"])), 1)
           != float(r["Reported saving (%)"]) for r in S)
print("Battery swapping savings that differ at one decimal:", diff, "of", len(S))

# 5. Other within-report calculations
print(f"Peak: {100 * 609 / 4162:.2f}% and {100 * 532 / 4085:.2f}%")
print(f"City-centre peak, two-way against one-way: {100 * (166.8 / 153.8 - 1):.2f}%")
print(f"Taxi guidance, grid emissions: {100 * (1 - 1736.41 / 2161.96):.2f}%, cost: {100 * (1 - 5773.40 / 5843.32):.2f}%")
print(f"Overload example: {300 * 1 / 2:.0f} kWh avoided, {675 / 2 - 150:.1f} kWh left")
print(f"Pending positive screens: {100 * 34 / 194:.1f}% of 194")

# 6. Bounds on joint feasibility (Table 3)
for plan, m in {"A": (90, 80, 80), "B": (75, 90, 80), "C": (95, 95, 95)}.items():
    print(f"Plan {plan}: product {m[0] * m[1] * m[2] / 1e4:.1f}, range {max(0, sum(m) - 200)} to {min(m)}")
print(f"Plan A with access and time linked: {78 + 80 - 100} to {min(78, 80)}")
print(f"Energy shortfall example: {100 * 40 / 85:.1f}%")
