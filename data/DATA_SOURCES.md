# Data source and licensing register

This course prefers source-first public data. It does not bundle third-party microdata. Before use, open the original dataset page and confirm current terms, attribution and access conditions. A platform being free to access does **not** mean every dataset on it is open-licensed.

| Source | Typical use | Licence / restrictions to verify | Notes |
|---|---|---|---|
| World Bank World Development Indicators | country-level development indicators | World Bank open-data terms; follow indicator/source attribution | API and CSV downloads are available; distinguish indicator definitions and revisions. |
| Gapminder | country-year development indicators | inspect repository data licence and source attribution | good for programming, time-series and EDA. |
| Palmer Penguins | teaching dataset | project/package licence (CC0 for data package) | small, tidy, accessible teaching dataset. |
| Chinook sample database | relational SQL practice | sample repository's stated licence | suitable for joins and database design. |
| UCI Machine Learning Repository | supervised ML | check the individual dataset licence; several are CC BY 4.0 | cite DOI/record page and version. |
| Our World in Data | energy, health, climate and social indicators | many sources use CC BY 4.0, but third-party datasets may differ | use dataset metadata/source notes; do not assume all charts share one licence. |
| NOAA Climate Data Online | climate and weather | NOAA terms and product-specific notes | query a station/period that can be processed on a laptop. |
| NHANES | public-use health survey | public-use terms, data documentation and privacy controls | public release still requires careful interpretation; no linkage attempts. |
| OpenStreetMap | roads and facilities | Open Database Licence (ODbL), attribution and share-alike obligations | cite OpenStreetMap contributors; respect tile usage policies. |
| WorldPop | gridded population | dataset-specific licence and attribution | verify year, resolution, population definition and redistribution permissions. |
| NLTK Gutenberg corpus | public-domain text examples | confirm status of selected work and jurisdiction | do not presume all texts on the web are public domain. |
| MatchIt / Lalonde teaching data | causal inference examples | package and source-paper attribution | document original study and limitations. |
| `sleepstudy`, `lung` package datasets | mixed-effects / survival lessons | package licence and dataset citations | demonstrate methodology; not for substantive medical inference. |
| Kaggle | optional supplementary datasets | **dataset-specific licence; account terms** | never assume “public” means reusable. |

## Download and storage rules
1. Read the original dataset page and licence before download.
2. Record the exact file name, source URL, retrieval timestamp, version and SHA-256 checksum.
3. Do not commit raw or processed data by default. `data/raw`, `data/processed` and `data/external` are ignored by Git.
4. Do not use real beneficiary, patient, case-management or staff data in this public course.
5. For sources with API limits, use a small query and cache only what the terms permit.
6. If redistribution is not permitted, keep only a download script and metadata, not the data.


See [`dataset-register.csv`](dataset-register.csv) for the machine-readable source and licensing register. Licensing and API conditions can change; re-check the source page on the date of retrieval and record the exact version, URL and retrieval date in each project.


## Included synthetic fixtures

The `data/sample/` folder contains four small synthetic CSVs for offline practice (data cleaning, survey evaluation, missingness and hierarchical modelling). They contain no real participant, beneficiary, health or county observations. Use open external sources for substantive findings; the fixtures are only for method practice.
