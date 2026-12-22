"""Print the exact values behind the README, chart and promotion claims.    python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
a = {int(r["year"]): r for r in csv.DictReader(open(D / "annual.csv"))}
n = {y: int(r["cves"]) for y, r in a.items()}
q = {r["quarter"]: int(r["cves"]) for r in csv.DictReader(open(D / "quarterly.csv"))}
print("by year", n)
print("2026 / 2025", round(n[2026] / n[2025], 2), "| 2017 / 2016", round(n[2017] / n[2016], 2))
print("2007-2016 range", min(n[y] for y in range(2007, 2017)), max(n[y] for y in range(2007, 2017)))
print("up every year since 2017", all(n[y] > n[y - 1] for y in range(2017, max(n) + 1)),
      "| each a record", all(n[y] > max(n[z] for z in n if z < y) for y in range(2017, max(n) + 1)))
print("quarters since 2020", {k: v for k, v in q.items() if k >= "2020"})
print("rejected share since 2020", round(100 * sum(int(r["rejected"]) for y, r in a.items() if y >= 2020)
                                         / sum(int(r["cves_with_rejected"]) for y, r in a.items() if y >= 2020), 1), "%")
