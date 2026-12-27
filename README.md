A list of 44,779 different job titles linked to the 1,016 occupations in the US O*NET-SOC classification (54,269 links, because a title can belong to several), so that a title someone types, such as "Barista" or "Pastry Chef", can be matched to a standard occupation and its code. The median occupation has 34 titles; factory work has the most, with 2,750 titles for "Production Workers, All Other" and 940 for inspectors, testers, sorters, samplers and weighers. The data come from the US Department of Labor's O*NET 31.0 database, with the occupations' descriptions, the preparation they need and a sample of titles reported by workers and occupational experts (8,189 rows, 7,041 different titles).

## What stands out

- **A title can mean several jobs.** The 54,269 rows hold 44,779 different titles, and 6,324 of them belong to more than one occupation: "Engineer" to 40, "Machine Operator" to 42. "Data Engineer" maps to Database Administrators, Database Architects, Data Scientists and Statisticians.
- **Where titles come from.** The two largest sources are the federal Standard Occupational Classification index (25,192 titles) and other government agencies (20,174); 9,996 come from employer job postings and 10,972 from workers and occupational experts. A title can have several sources, so these overlap.
- **Preparation.** O*NET rates 923 of the occupations: 337 need very little to some preparation, 208 medium, 226 considerable and 152 extensive (most need graduate school).

## Data

- `data/occupations.csv`: the 1,016 occupations (O*NET-SOC 2019 codes; 867 of them are standard SOC occupations, the rest more detailed O*NET splits), with title, description, job zone and the number of titles.
- `data/job-titles.csv`: 54,269 rows, one per job title and occupation, with the occupation code, a short form where the title uses jargon, and where O*NET got the title.
- `data/reported-titles.csv`: 8,189 rows, one per occupation and title that workers and occupational experts reported in O*NET surveys.
- `data/shared-titles.csv`: the 6,324 titles that belong to more than one occupation, with the number and names of those occupations.

The O*NET-SOC code's first seven characters are the 2018 SOC code (for example 15-1252 Software Developers), which links to US Bureau of Labor Statistics employment and wage data.

## Caveats

- **The list is built for search, not as a census of titles.** The O*NET program collects titles to help people and programs find the right occupation; a title's presence does not mean it is common, and its absence does not mean it is not used.
- **US occupations.** The classification and titles are American; other countries use their own (for example ISCO and ESCO in Europe).

## Source and licence

O*NET 31.0 Database, US Department of Labor, Employment and Training Administration (USDOL/ETA), [database download](https://www.onetcenter.org/database.html) (CSV files Occupation Data, Job Titles, Sample of Reported Titles, Job Zones and Job Zone Reference), retrieved 12 December 2026.

Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [O*NET 31.0 Database Content License](https://www.onetcenter.org/license_db.html) says: "Except as noted below, the content of the O*NET 31.0 Database is licensed under a Creative Commons Attribution 4.0 International License." Credit: This page includes information from the O*NET 31.0 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA). Used under the CC BY 4.0 license. O*NET® is a trademark of USDOL/ETA.

Changes made here: the files are joined (job zone, job zone name, SOC code and title counts added to the occupations; source codes spelled out in words) and columns renamed. USDOL/ETA has not approved or endorsed these changes.

## Upkeep

Frozen snapshot of O*NET 31.0, retrieved 12 December 2026. O*NET updates its database quarterly, with a main update once a year; this copy does not update. The source CSV files and the licence page are kept in the repository's `archive/` folder, and `scripts/build.py` rebuilds the tables from them.
