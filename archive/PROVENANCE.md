# Provenance

Retrieved 2026-12-12 from the O*NET Resource Center (https://www.onetcenter.org/database.html), O*NET 31.0 Database, CSV version, with plain GETs (no key). Files stored unchanged: `occupation_data.csv`, `job_titles.csv` (called "Alternate Titles" before release 30.3), `sample_of_reported_titles.csv`, `job_zones.csv`, `job_zone_reference.csv`; plus the database licence page (script blocks emptied). Sizes and SHA-256 in `sources.json`. Source codes in Job Titles are defined in the O*NET 31.0 data dictionary (https://www.onetcenter.org/dictionary/31.0/excel/job_titles.html).

`scripts/build.py` joins the files on the O*NET-SOC code, adds the job zone and title counts to each occupation, spells out the source codes and checks that codes are unique, every title's code is a known occupation and no title repeats within an occupation.
