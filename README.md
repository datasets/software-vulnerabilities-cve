About 124,000 security flaws in software and hardware were given a public CVE number in 2026, up to 22 December. That is more than two and a half times as many as in the whole of 2025. This dataset counts the CVEs published in every quarter and year since 1999.

A CVE is a known security flaw with its own number, such as CVE-2021-44228, the Log4j flaw. Updated monthly from the US National Vulnerability Database (see Upkeep).

## What stands out

- **2026 broke the pattern.** There were 15,000 new CVEs in the first quarter, 21,000 in the second, 37,000 in the third and 51,000 in the fourth, with nine days still to go. The fourth quarter alone beat all of 2025.
- **Ten straight records.** Every year since 2017 has had more CVEs than the one before.
- **The first jump was in 2017,** when the count more than doubled, from about 6,400 to 14,600. For the ten years before that it had stayed between 4,000 and 8,000.
- **Some numbers never become flaws.** About 4 in 100 of those listed since 2020 are marked rejected. Many were reserved and never used; others were duplicates or not real flaws.

## Data

### data/annual.csv and data/quarterly.csv

One row per year or quarter.

- `cves`: CVEs first listed in the period and not marked rejected. Use this one for most purposes; the charts do.
- `rejected`: numbers listed in the period and marked rejected: reserved but never used, duplicates, or not real flaws.
- `cves_with_rejected`: the two added together.
- `complete`: false if the period was not over when the counts were read.

## Caveats

- **This counts flaws found and listed, not how unsafe software is.** More people looking, better tools and more companies issuing CVE numbers all push it up. The data doesn't say why 2026 jumped.
- **The 2026 jump is not a quirk of one database.** The CVE Program, which issues the numbers, [publishes its own counts](https://www.cve.org/about/Metrics): about 15,000, 21,000 and 37,000 for the first three quarters of 2026. It has no fourth-quarter figure yet. For full years since 2008 its totals are within about 1% of ours.
- **Before 2008 the timing is rougher.** The dates are when a flaw was added to this database, so older flaws added in batches count in the year they were added. Yearly totals can differ a lot from the CVE Program's.
- **No severity figures.** The database has had a backlog of flaws without its own analysis since early 2024, and in April 2026 [NIST stopped routinely scoring](https://nvd.nist.gov/general/news) those that already have a score from the organization that issued the number. Counts of "critical" flaws over time would mislead.
- **Past counts change a little** as more CVEs are marked rejected.

## Source and licence

Source: counted by DataHub from the [CVE API](https://nvd.nist.gov/developers/vulnerabilities) of the National Vulnerability Database, run by the US National Institute of Standards and Technology (NIST), on 22 December 2026. The counts are DataHub's, not figures published by NIST. The replies are saved as counts in [`archive/`](https://github.com/datasets/software-vulnerabilities-cve/tree/main/archive).

This product uses the NVD API but is not endorsed or certified by the NVD.

Licence: US public domain. NIST is a US government agency, and its [terms](https://nvd.nist.gov/developers/terms-of-use) ask for the notice above.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/software-vulnerabilities-cve/blob/main/.github/workflows/update.yml) recounts the last eight quarters on the 3rd of each month. The build stops if a quarter is missing or the counts contradict each other. To refresh by hand, run `scripts/fetch.py` (add `--all` to recount every quarter, which takes an hour or more) and then `scripts/build.py` (Python 3, standard library only).
