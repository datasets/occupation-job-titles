"""Build the occupation and job-title tables from the O*NET 31.0 database CSV files in archive/.

Run from the repo root: python3 scripts/build.py
"""
import csv
from collections import Counter

SOURCES = {"01": "professional associations", "02": "incumbents and occupational experts", "03": "occupational code assignment",
           "04": "SOC index", "07": "government agencies (BLS, Census Bureau, Department of Commerce)",
           "08": "USDOL-ETA and O*NET Center", "09": "user input in web applications", "10": "employer job postings"}


def read(name):
    with open(f"archive/{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


occ = read("occupation_data")
titles = read("job_titles")
reported = read("sample_of_reported_titles")
zones = {r["O*NET-SOC Code"]: r["Job Zone"] for r in read("job_zones")}
zone_names = {r["Job Zone"]: r["Name"] for r in read("job_zone_reference")}
n_titles = Counter(r["O*NET-SOC Code"] for r in titles)
n_reported = Counter(r["O*NET-SOC Code"] for r in reported)

occupations = [{"onet_soc_code": r["O*NET-SOC Code"], "soc_code": r["O*NET-SOC Code"][:7], "title": r["Title"],
                "description": r["Description"], "job_zone": zones.get(r["O*NET-SOC Code"], ""),
                "job_zone_name": zone_names.get(zones.get(r["O*NET-SOC Code"], ""), ""),
                "job_titles": n_titles[r["O*NET-SOC Code"]], "reported_titles": n_reported[r["O*NET-SOC Code"]]} for r in occ]
job_titles = [{"onet_soc_code": r["O*NET-SOC Code"], "occupation": r["Title"], "job_title": r["Job Title"],
               "short_title": r["Short Title"], "source_codes": r["Source(s)"],
               "sources": "; ".join(SOURCES[c] for c in r["Source(s)"].split(","))} for r in titles]
reported_titles = [{"onet_soc_code": r["O*NET-SOC Code"], "occupation": r["Title"], "reported_title": r["Reported Job Title"],
                    "shown_in_my_next_move": r["Shown in My Next Move"] == "Y"} for r in reported]

by_title = {}
for r in job_titles:
    by_title.setdefault(r["job_title"], set()).add(r["occupation"])
shared_titles = [{"job_title": t, "occupations": len(o), "occupation_names": "; ".join(sorted(o))}
                 for t, o in sorted(by_title.items(), key=lambda x: (-len(x[1]), x[0])) if len(o) > 1]

# Checks: the build stops if any fails.
codes = {r["onet_soc_code"] for r in occupations}
assert len(codes) == len(occupations) > 1000
assert all(r["onet_soc_code"] in codes for r in job_titles + reported_titles)
assert len({(r["onet_soc_code"], r["job_title"]) for r in job_titles}) == len(job_titles)

for name, rows in (("occupations", occupations), ("job-titles", job_titles), ("reported-titles", reported_titles),
                   ("shared-titles", shared_titles)):
    with open(f"data/{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(name, len(rows))
