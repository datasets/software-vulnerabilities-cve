"""Build data/*.csv from archive/counts.json (CVE counts read from the NVD API by scripts/fetch.py).
    python3 scripts/build.py        (standard library only)

quarterly.csv: one row per quarter since 1999 Q1. annual.csv: the same summed by year. Stops if a quarter
is missing or the counts contradict each other.
"""
import csv, datetime, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "archive" / "counts.json").read_text())
qs = sorted(d["all"])
y, q, want = 1999, 1, []
while f"{y}-Q{q}" <= qs[-1]:
    want.append(f"{y}-Q{q}")
    y, q = (y + 1, 1) if q == 4 else (y, q + 1)
if qs != want or sorted(d["not_rejected"]) != want:
    raise SystemExit(f"build: missing quarters: {sorted(set(want) ^ set(qs)) + sorted(set(want) ^ set(d['not_rejected']))}")
rows, annual = [], {}
for k in want:
    a, n = d["all"][k][0], d["not_rejected"][k][0]
    if not 0 < n <= a:
        raise SystemExit(f"build: {k}: {a} published, {n} not rejected")
    yr, qn = int(k[:4]), int(k[-1])
    end = datetime.date(yr + (qn == 4), qn * 3 % 12 + 1, 1)
    read = datetime.date.fromisoformat(min(d["all"][k][1], d["not_rejected"][k][1]))
    done = "true" if read >= end else "false"
    rows.append([k, yr, qn, n, a - n, a, done])
    t = annual.setdefault(yr, [0, 0, 0, 0])
    t[0] += a; t[1] += n; t[2] += a - n; t[3] += done == "true"
(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "quarterly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["quarter", "year", "quarter_number", "cves", "rejected", "cves_with_rejected", "complete"])
    w.writerows(rows)
with open(ROOT / "data" / "annual.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "cves", "rejected", "cves_with_rejected", "complete"])
    for yr, t in sorted(annual.items()):
        w.writerow([yr, t[1], t[2], t[0], "true" if t[3] == 4 else "false"])
print(f"{len(rows)} quarters, {len(annual)} years to {qs[-1]}")
