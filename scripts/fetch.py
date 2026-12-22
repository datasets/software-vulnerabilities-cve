"""Count CVEs by quarter of publication in the US National Vulnerability Database (NVD API 2.0).
    python3 scripts/fetch.py            refresh the last eight quarters
    python3 scripts/fetch.py --all      every quarter since 1999 (hours: the keyless API is slow)

For each quarter it reads totalResults for all CVEs and for those not later rejected. Only counts are kept, in archive/counts.json (measure -> quarter -> count, date read).
Keyless limit: 5 requests in any 30 seconds; this sleeps 7 s between calls. Resumes where it stopped.
"""
import calendar, datetime, json, pathlib, sys, time, urllib.parse, urllib.request

OUT = pathlib.Path(__file__).resolve().parent.parent / "archive" / "counts.json"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://services.nvd.nist.gov/rest/json/cves/2.0?"
MEASURES = {"all": "", "not_rejected": "&noRejected"}


def quarters():
    t = datetime.date.today()
    y, q = 1999, 1
    while (y, q) <= (t.year, (t.month - 1) // 3 + 1):
        yield y, q
        y, q = (y + 1, 1) if q == 4 else (y, q + 1)


def count(y, q, extra):
    m = 3 * q
    p = {"resultsPerPage": 1, "pubStartDate": f"{y}-{m - 2:02d}-01T00:00:00.000",
         "pubEndDate": f"{y}-{m:02d}-{calendar.monthrange(y, m)[1]}T23:59:59.999"}
    for attempt in range(1, 9):
        try:
            req = urllib.request.Request(API + urllib.parse.urlencode(p) + extra, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return int(json.load(r)["totalResults"])
        except Exception as e:  # noqa: BLE001 - the API often returns 503 under load; back off, then fail loudly
            print(f"{y}-Q{q} attempt {attempt}: {e}", flush=True)
            if attempt == 8:
                raise SystemExit("fetch: giving up")
            time.sleep(12 * attempt)


d = json.loads(OUT.read_text()) if OUT.exists() else {m: {} for m in MEASURES}
qs = list(quarters())
if "--all" not in sys.argv:
    qs = qs[-8:]
only = [a for a in sys.argv[1:] if a in MEASURES]
for name, extra in MEASURES.items():
    if only and name not in only:
        continue
    for y, q in reversed(qs):
        k = f"{y}-Q{q}"
        if "--all" in sys.argv and k in d[name]:
            continue
        d[name][k] = [count(y, q, extra), datetime.date.today().isoformat()]
        OUT.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n")
        print(name, k, d[name][k][0], flush=True)
        time.sleep(7)
