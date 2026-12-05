# Kamama Data Analysis Academy - Python + R

> **Interactive course website:** [Launch Data Analysis Academy ↗](https://collins-muchiri.github.io/kamama-data-analysis-academy/)


A free, project-led, 24-week data-analysis curriculum maintained by **collins-muchiri**. It teaches Python and R as parallel, first-class tracks, with shared statistical reasoning, SQL, spreadsheets, reproducible research and research-methods content.

> **Scope note:** The advanced stage develops independent research practice; it is not a doctoral qualification or supervised degree programme. Completing this self-study curriculum is not a PhD degree, academic accreditation or a substitute for university supervision.

## At a glance

- **Duration:** 24 weeks; **10-12 hours/week** (approximately 240-288 hours).
- **Tracks:** Python and R throughout; learners should complete each unit in both languages.
- **Level:** foundations â†’ beginner â†’ intermediate â†’ advanced â†’ independent research practice.
- **Cost:** course materials and required core tools are free/open source; internet access and optional hardware are not included.
- **Repository:** https://github.com/collins-muchiri/kamama-data-analysis-academy
- **Course website:** published from the Quarto source in this repository through GitHub Pages. The rendered site is built in CI; preview locally with `quarto preview`.

## How to study each week

| Activity | Time | What to do |
|---|---:|---|
| Concepts and reading | 2 h | Read the unit notes and official documentation. |
| Video and guided notes | 1 h | Watch the selected video; write 5 takeaways and 2 questions. |
| Python lab | 2â€“3 h | Complete the Python starter notebook and tests. |
| R lab | 2â€“3 h | Reproduce the same analysis in R. |
| Project, review and reflection | 3 h | Complete the project, compare results and write a short report. |

A learner may move through the units faster or slower. Do not skip the project checkpoint simply to meet a calendar date.

## Learning outcomes

By the end, learners should be able to:
1. Translate practical questions into testable analytical questions and measurable estimands.
2. Import, validate, clean, join and document structured and unstructured data.
3. Analyse data in spreadsheets, SQL, Python and R.
4. Use probability, sampling, statistical inference, regression and advanced models responsibly.
5. Build, validate and communicate machine-learning and forecasting workflows.
6. Work with text and geospatial data while respecting provenance and licensing.
7. Design evaluations and reason about causal identification, missing data and uncertainty.
8. Produce reproducible, version-controlled research with tests, CI and Quarto reports.
9. Complete and defend an independent research project with open materials.

## Decision-first unit notes

Use the [24 one-page decision-first notes](curriculum/DECISION_FIRST_NOTES.md). Each note starts with a practical artefact, explains the decision in plain language, highlights a common wrong intuition and provides an optional formalism lane. The [cohort feedback loop](curriculum/DECISION_FIRST_NOTES.md#cohort-feedback-and-revision-loop) records repeated learner questions for the next revision.

## Start here

1. Read [the 24-week syllabus](curriculum/24-week-syllabus.md) and [the 24-week learning calendar](curriculum/learning-calendar.md).
2. Follow [the setup guide](docs/SETUP.md) to install Python, R, Git, JupyterLab, RStudio/Posit and Quarto.
3. Choose a unit in [units/](units/). Each unit includes a project brief plus Python and R starters.
4. Use [the dataset source register](data/DATA_SOURCES.md) to download datasets from their original sources.
5. Record progress in [the weekly learning log](templates/weekly-learning-log.md).
6. Submit work as a pull request or save your completed analysis to your own fork.

## Accessibility and workload

The course supports low-bandwidth study through downloadable source files, small synthetic fixtures and text-first materials. Read [the accessibility guide](docs/ACCESSIBILITY.md) before choosing a pathway. The 24-week calendar is a planning target: the paired Python and R activities can require more time than the headline weekly estimate. Pilot learner timings before treating the duration as a completion guarantee.

## Roadmap alignment

The curriculum is cross-referenced against the [roadmap.sh Data Analysis with Python and R roadmap](https://roadmap.sh/ai/roadmap/data-analysis-with-python-and-r). The [roadmap alignment guide](curriculum/roadmap-alignment.md) maps broad competencies to the relevant weeks, defines evidence of learning and identifies optional extensions such as BI tools, deep learning, big data and MLOps. The roadmap is a living external checklist; this repository remains an independently authored, project-based course.

## Curriculum map

| Weeks | Stage | Main focus |
|---|---|---|
| 1â€“4 | Foundations / Beginner | analytical thinking, Python/R foundations, programming, spreadsheets and Git |
| 5â€“8 | Beginner / Intermediate | SQL, data quality, wrangling, EDA |
| 9â€“12 | Intermediate | visualization, probability, inference, regression |
| 13–16 | Advanced | research design, missing data, supervised and unsupervised ML |
| 17–20 | Advanced | time series, NLP, spatial data, causal inference |
| 21–24 | Independent research practice | advanced statistical models, Bayesian inference, reproducibility, capstone research |

## Repository map

- `curriculum/` - 24-week syllabus, calendar, unit map, video guide, learning resources and roadmap crosswalk.
- `units/` - 24 project-led units. Every unit includes a brief and paired Python/R starters.
- `notebooks/` - starter Jupyter notebook and Quarto templates.
- `data/` - dataset sources, machine-readable source/licence register, synthetic fixtures and download instructions; bulk third-party data are not committed.
- `assessments/` - quizzes, grading rubrics, peer-review criteria and capstone evaluation.
- `templates/` - research, analysis, data dictionary, report, and learning-log templates.
- `capstones/` - domain project briefs and independent research capstone expectations.
- `scripts/` and `tests/` - setup utilities and smoke tests.
- `.github/workflows/` - automated checks and Quarto/GitHub Pages deployment.

## Toolchain

| Purpose | Python track | R track / shared |
|---|---|---|
| Analysis | pandas, NumPy, SciPy, statsmodels | base R, tidyverse, data.table |
| Visualisation | Matplotlib, Seaborn, Plotly | ggplot2, plotly, tmap |
| SQL | sqlite3, SQLAlchemy, DuckDB | DBI, RSQLite, duckdb |
| Machine learning | scikit-learn, XGBoost, PyMC | tidymodels, ranger, brms |
| Text | NLTK, spaCy | quanteda, tidytext |
| Spatial | GeoPandas, Shapely, Rasterio | sf, terra |
| Reproducibility | Jupyter, pytest, DVC | Quarto, renv, testthat |
| Collaboration | Git, GitHub CLI, GitHub Actions | Git, GitHub CLI, GitHub Actions |

## Datasets and lawful use

This repository intentionally stores **source links and retrieval instructions**, not bulk copies of third-party data. Dataset terms vary. Before using or redistributing a dataset, inspect its licence, terms, attribution requirements, privacy restrictions and any restrictions on commercial use. Kaggle datasets are not automatically open-licensed; use only a dataset whose individual licence permits your intended use. See [data/DATA_SOURCES.md](data/DATA_SOURCES.md).

## Assessments

- Unit projects: 40%
- Unit quizzes and short reflections: 15%
- Reproducibility and code quality: 15%
- Capstone protocol and proposal: 10%
- Final research package and defence: 20%

The detailed rubric is in [assessments/assessment-rubric.md](assessments/assessment-rubric.md). Scores are for self-assessment and peer feedback, not academic credit.

## Contributing

Issues and pull requests are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md), follow the data protection rules and never commit real personal data, credentials or restricted datasets.

## Licence

- Course text, templates and original instructional materials: **CC BY 4.0** unless a file says otherwise.
- Original code examples and tests: **MIT**.
- Third-party videos, datasets, logos and documentation remain under their owners' terms; this repository links to them rather than rehosting them.

## Security

Never commit API tokens, `.env` files, Kaggle credentials, GitHub personal access tokens, private participant data or unredacted exports. Use local environment variables or authenticated CLIs. See [SECURITY.md](SECURITY.md).

---

## Learner pathways, assessment and support

- **[Choose your learning path](curriculum/LEARNING_PATHWAYS.md):** primary-language-first, paired-language and practitioner entry routes.
- **[Learning experience standard](docs/LEARNING_EXPERIENCE_STANDARD.md):** common requirements for every unit.
- **[Practical competency checks](assessments/PRACTICAL_COMPETENCY_CHECKS.md):** independent practical evidence for all 24 weeks.
- **[Unit assessment guide](assessments/UNIT_ASSESSMENT_GUIDE.md):** assessment and feedback expectations.
- **[Accessibility guide](docs/ACCESSIBILITY.md):** inclusive content and low-bandwidth practices.
- **[Learner pilot protocol](docs/LEARNER_PILOT.md):** proposed learner testing, evidence collection and release criteria.
- **[Learner support](SUPPORT.md):** how to ask for help and provide peer feedback.

Learners may use one language for the guided first pass, then reproduce the analytical method in the second language. The expected analytical outcomes remain the same.

- **[Choose your Kamama course](docs/COURSE_ECOSYSTEM.md):** compare the three curricula and select an entry pathway.
- **[Portfolio evidence standard](docs/PORTFOLIO_EVIDENCE_STANDARD.md):** common expectations for provenance, implementation, reproducibility, evaluation and communication.
