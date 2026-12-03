# Kamama Data Analysis Academy — Python + R

A free, project-led, 24-week data-analysis curriculum maintained by **collins-muchiri**. Python and R are taught as parallel, first-class tracks, supported by statistical reasoning, SQL, spreadsheets, reproducible research and research methods.

> **Scope:** “PhD-level” refers to advanced research methods and independent research practice. This self-study course is not a PhD degree, academic accreditation or a substitute for university supervision.

## At a glance

- **Duration:** 24 weeks · 10–12 hours/week (approximately 240–288 hours).
- **Tracks:** Python and R throughout; complete each unit in both languages.
- **Level:** foundations → beginner → intermediate → advanced → doctoral research practice.
- **Cost:** core materials and tools are free/open source; internet access and optional hardware are not included.
- **Course website:** configured for Quarto and GitHub Pages.

## Start here

1. Read `curriculum/24-week-syllabus.md` and `curriculum/learning-calendar.md`.
2. Follow `docs/SETUP.md` to install Python, R, Git, JupyterLab, RStudio/Posit and Quarto.
3. Work through the 24 units in `units/`. Each unit includes a project brief and Python/R starter materials.
4. Use `data/DATA_SOURCES.md` to retrieve datasets from their original sources and check their licences.
5. Track your progress with `templates/weekly-learning-log.md`.

## Curriculum map

| Weeks | Stage | Focus |
|---|---|---|
| 1–4 | Foundations / beginner | analytical thinking, Python/R foundations, programming, spreadsheets and Git |
| 5–8 | Beginner / intermediate | SQL, data quality, wrangling and exploratory analysis |
| 9–12 | Intermediate | visualisation, probability, inference and regression |
| 13–16 | Advanced | research design, missing data and machine learning |
| 17–20 | Advanced | time series, NLP, spatial analysis and causal inference |
| 21–24 | Doctoral research practice | advanced models, Bayesian inference, reproducibility and capstone research |

## Repository map

- `curriculum/` — syllabus, calendar, unit map, video guide and learning resources.
- `units/` — 24 project-led units with paired Python and R activities.
- `notebooks/` — Jupyter and Quarto starter materials.
- `data/` — dataset sources, licence register and synthetic practice data.
- `assessments/` — quizzes, rubrics, peer-review criteria and capstone evaluation.
- `templates/` — research, analysis, data dictionary, reporting and learning-log templates.
- `capstones/` — domain project briefs and research expectations.
- `scripts/` and `tests/` — setup utilities and smoke tests.
- `.github/workflows/` — automated checks and optional GitHub Pages deployment.

## Toolchain

| Purpose | Python | R / shared |
|---|---|---|
| Analysis | pandas, NumPy, SciPy, statsmodels | base R, tidyverse, data.table |
| Visualisation | Matplotlib, Seaborn, Plotly | ggplot2, plotly, tmap |
| SQL | sqlite3, SQLAlchemy, DuckDB | DBI, RSQLite, duckdb |
| Machine learning | scikit-learn, XGBoost, PyMC | tidymodels, ranger, brms |
| Text | NLTK, spaCy | quanteda, tidytext |
| Spatial | GeoPandas, Shapely, Rasterio | sf, terra |
| Reproducibility | Jupyter, pytest, DVC | Quarto, renv, testthat |

## Dataset and licensing policy

The course stores source links and retrieval instructions rather than bulk copies of third-party data. Check each dataset's licence, terms, attribution requirements, privacy restrictions and commercial-use conditions before using or redistributing it. Kaggle datasets are not automatically open-licensed.

## Assessment model

- Unit projects: 40%
- Quizzes and reflections: 15%
- Reproducibility and code quality: 15%
- Capstone protocol and proposal: 10%
- Final research package and defence: 20%

These weights support self-assessment and peer feedback; they do not confer academic credit.

## Security

Never commit API tokens, `.env` files, Kaggle credentials, GitHub personal access tokens, private participant data or restricted datasets. Use local environment variables or authenticated CLIs.

## Licences

Course text and original instructional materials: CC BY 4.0 unless otherwise noted. Original code examples and tests: MIT. Third-party datasets, videos, logos and documentation remain under their owners' terms.
