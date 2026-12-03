# Roadmap alignment: Python + R data analysis

This course uses the roadmap.sh data-analysis pathway as an external competency reference, then expands it into a 24-week, project-led curriculum with paired Python and R implementation, reproducible research, ethical data practice and applied capstones.

## External reference

- [Data Analysis with Python and R - roadmap.sh](https://roadmap.sh/ai/roadmap/data-analysis-with-python-and-r) - learner-supplied combined roadmap reference.
- [Data Analyst roadmap](https://roadmap.sh/data-analyst) - complementary role-based skill map.
- [Python for Data Analysis roadmap](https://roadmap.sh/python-for-data-analysis) - Python-specific analysis skills.
- [R Programming roadmap](https://roadmap.sh/r) - R language foundations and ecosystem.
- [AI and Data Scientist roadmap](https://roadmap.sh/ai-data-scientist) - optional progression into modelling and AI/data science.

Roadmap nodes and resources can change. Treat these links as a living checklist, not a fixed syllabus or a substitute for official package documentation. The course does not reproduce roadmap.sh diagrams or proprietary page content; it provides an independently authored learning sequence mapped to broad skill areas.

## Competency crosswalk

| Roadmap competency | Course coverage | Evidence of learning |
|---|---|---|
| Analytical thinking and types of analytics | Week 01; capstone protocol | Analytical charter, decision question, estimand and limitations |
| Spreadsheet analysis and reporting | Week 04 | Validated workbook, formulas, pivot table and reconciliation |
| Programming foundations in Python and R | Weeks 02–03 | Paired scripts, functions, tests and code review |
| SQL and relational data | Week 05 | Schema, joins, CTEs, window functions and database-backed analysis |
| Data collection: files, databases and APIs | Weeks 04–06 and later project retrievals | Source register, reproducible import and API/database exercises |
| Data cleaning and transformation | Weeks 06–07 | Missingness, duplicates, outliers, type validation and transformation log |
| Data manipulation libraries | Weeks 06–08 | pandas and dplyr/tidyr workflows with comparable outputs |
| Exploratory and descriptive analysis | Weeks 08–09 | EDA notebook, distribution summaries and documented findings |
| Data visualisation and communication | Weeks 09–10 | Matplotlib/Seaborn and ggplot2 visual stories; accessible charts |
| Probability and statistical inference | Weeks 11–12 | Sampling, confidence intervals, hypothesis tests and interpretation |
| Regression and predictive modelling | Weeks 12–16 | Regression diagnostics, supervised learning and model evaluation |
| Unsupervised learning and segmentation | Week 16 | Clustering, dimensionality reduction and validation |
| Time series and forecasting | Week 17 | Baselines, temporal validation, forecast metrics and backtesting |
| Text and unstructured data | Week 18 | Text preparation, TF-IDF/classification and error review |
| Geospatial analysis | Week 19 | Spatial joins, CRS-aware maps and spatial limitations |
| Causal inference and programme evaluation | Week 20 | DAG, estimand, identification assumptions and robustness analysis |
| Advanced statistics and Bayesian methods | Weeks 21–22 | Multilevel/survival models, Bayesian model and diagnostics |
| Reproducibility and portfolio projects | Weeks 23–24 and every weekly unit | Tested repository, Quarto report, capstone manuscript and defence |

## How to use the roadmap alongside this course

1. Open the external roadmap and review its current nodes.
2. Use the crosswalk above to locate the matching week or unit.
3. Mark a skill as complete only after producing the listed evidence; watching a video alone is not completion.
4. If a roadmap node is not covered in the core sequence, add it as an extension project rather than silently skipping a prerequisite.
5. Revisit the roadmap at the end of Weeks 8, 16 and 24 to identify gaps and plan the next portfolio project.

## Extension topics and deliberate scope choices

The 24-week core is designed for 10–12 hours per week. The following are valuable extensions, not prerequisites for completing every core unit:

- **BI tools:** Power BI or Tableau dashboards, semantic models and stakeholder reporting. Add after Week 09 using the same cleaned dataset.
- **Web scraping:** HTML structure, robots.txt, terms of service, rate limits and privacy. Prefer documented APIs when available; add to the data-collection work around Weeks 05–06.
- **Deep learning:** neural networks, CNNs, RNNs/transformers and transfer learning. Take after the classical ML foundation in Weeks 15–18; evaluate whether the data volume and problem justify it.
- **Big data:** distributed storage, Spark, partitioning and parallel processing. Add after SQL and data engineering foundations in Weeks 05 and 23; start with DuckDB before distributed infrastructure.
- **Reinforcement learning:** decision processes, reward design and off-policy evaluation. This is a specialised AI extension, not a standard data-analysis requirement.
- **Production ML/MLOps:** model packaging, APIs, monitoring, drift, CI/CD and governance. Extend Week 23 after a model has passed sound evaluation.

## Minimum portfolio standard

For each major competency area, publish a small, reproducible project containing:

- a clearly stated question and intended decision;
- a source and licence register;
- a data dictionary and quality checks;
- Python and R implementations for the core analysis;
- appropriate statistical or model validation;
- readable charts and a concise decision-focused report;
- environment/dependency information and tests;
- limitations, uncertainty, privacy and fairness considerations.

Do not publish identifiable participant, health, beneficiary or case-management records. Use synthetic or properly de-identified data with a lawful basis and documented permission.
