# 24-week curriculum

**Duration:** 24 weeks · 10–12 hours/week · 240–288 hours. Complete both Python and R work in every unit.

## Decision-first note format

Each of the 24 units has a [one-page decision-first note](DECISION_FIRST_NOTES.md) that opens with an authentic course artefact, explains the decision in plain language and offers an optional formalism lane. Use the note before the unit guide and paired Python/R lab.

## Progression
- **Foundations (week 1):** analytical questions, ethics, provenance and workflow.
- **Beginner (weeks 2–4):** Python/R programming, functions, spreadsheets, Git and files.
- **Intermediate (weeks 5–12):** SQL, cleaning, wrangling, EDA, visualization, probability, inference and regression.
- **Advanced (weeks 13–20):** survey/experimental design, missing data, predictive ML, unsupervised learning, time series, NLP, geospatial analysis and causal inference.
- **Doctoral practice (weeks 21–24):** advanced statistical models, Bayesian computation, reproducible research and independent research publication.

## Weekly unit specification
Each weekly project is expected to run in both Python and R. Use one dataset/source manifest and compare core outputs. The paired language tracks are not substitutes for statistical understanding: learners must explain why a method was selected, what assumptions it needs and how it can fail.

### Week 01 - Analytical Thinking, Ethics & the Data Lifecycle (Foundations)
**Topics:** The analytical lifecycle; decision questions vs. descriptive questions; units of analysis; data provenance; privacy, consent, minimisation, bias, fairness, and responsible use; open science and limitations.
**Resources:** [Our World in Data](https://ourworldindata.org/) · [World Bank Data](https://data.worldbank.org/) · [UK Government Data Ethics Framework](https://www.gov.uk/government/publications/data-ethics-framework/data-ethics-framework-2020) · [The Turing Way](https://the-turing-way.netlify.app/)
**YouTube / video lesson:** [A Beginners Guide To The Data Analysis Process](<https://www.youtube.com/watch?v=lgCNTuLBMK4>) - **CareerFoundry**, ~11m. Introduces the end-to-end lifecycle: define the question, collect data, clean, analyse and communicate. Use it to frame the analysis charter before coding.
**Learning outcomes:** Translate a broad operational question into an answerable analytical question; define population, unit, outcome, exposure, time window and decision; write a data-risk and provenance note.
**Project:** Write a two-page analytical charter for a Kenya-relevant question (for example, whether electricity access and urban population growth move together across East African countries). Retrieve two WDI indicators, define a unit of analysis, document data provenance, and create a baseline summary table in both languages.
**Dataset:** World Bank World Development Indicators (WDI), country-level indicator time series. Use a small set of indicators and retain indicator metadata; the World Bank open-data terms and indicator lineage still apply. [Source](https://data.worldbank.org/)
**Tools:** Python, R, JupyterLab, RStudio, Git, Markdown; Python: pandas; R: readr/tibble.
**Instructions:** 1) State the decision and primary question. 2) Define target population, unit, outcomes and time window. 3) Download no more than two indicators. 4) Record source, retrieval date, indicator definitions and known gaps. 5) Produce the same descriptive table in Python and R. 6) Write a short limitations and privacy note.
**Checkpoints:** Question is answerable; no ecological inference is made about individuals; each indicator has a definition; Python and R summaries agree to rounding.
**Deliverables:** analysis_charter.md; source_register.csv; one summary table; limitations memo; paired Python/R notebooks.
**Estimated time:** 10 hours

### Week 02 - Python & R Language Foundations (Beginner)
**Topics:** Installation; REPL and scripts; variables and types; vectors, lists, dictionaries and data frames; indexing; operators; functions; packages; errors; help systems.
**Resources:** [Python Tutorial](https://docs.python.org/3/tutorial/) · [R for Data Science (2e)](https://r4ds.hadley.nz/) · [Kaggle Learn: Python](https://www.kaggle.com/learn/python) · [Kaggle Learn: R](https://www.kaggle.com/learn/r-programming)
**YouTube / video lesson:** [R Programming Tutorial - Learn the Basics of Statistical Computing](https://www.youtube.com/watch?v=_V8eKsto3Ug) - **freeCodeCamp.org (course by Barton Poulson)**, ~2h 10m. Covers R installation, vectors, plots, summaries, factors, data import, clustering and regression; a practical companion to the Python track.
**Learning outcomes:** Create and run scripts in both languages; use built-in help; manipulate common types; write simple functions; install and load packages.
**Project:** Build a bilingual country profile tool. Learners choose a country and year range, then return population, life expectancy and GDP-per-capita summaries plus a line chart.
**Dataset:** Gapminder country-year data (population, life expectancy, GDP per capita); downloadable through the Gapminder data repository and mirrored in the R package. [Source](https://github.com/open-numbers/ddf--gapminder--systema_globalis)
**Tools:** Python 3, R, VS Code or Posit/RStudio Desktop, JupyterLab; Python: pandas, numpy; R: base R, tibble, dplyr.
**Instructions:** 1) Load Gapminder data. 2) Inspect dimensions and types. 3) Write a reusable function that filters one country. 4) Summarise change across years. 5) Recreate the function in the other language. 6) Add input validation and explain one limitation.
**Checkpoints:** The same country-year subset is produced by both languages; functions reject unknown country names; no missing value is silently treated as zero.
**Deliverables:** country_profile.py; country_profile.R; notebook; country profile chart; short README.
**Estimated time:** 11 hours

### Week 03 - Programming Logic, Functions & Project Structure (Beginner)
**Topics:** Conditionals, loops, iteration, comprehensions, vectorisation, function design, scope, modules, namespaces, exceptions, unit tests, tidy evaluation basics, package structure.
**Resources:** [Python standard library tutorial](https://docs.python.org/3/tutorial/) · [Advanced R](https://adv-r.hadley.nz/) · [pytest documentation](https://docs.pytest.org/) · [testthat](https://testthat.r-lib.org/)
**YouTube / video lesson:** [Learn Python - Full Course for Beginners [Tutorial] (functions, loops, classes chapters)](https://www.youtube.com/watch?v=rfscVS0vtbw) - **freeCodeCamp.org**, ~4h 26m; focus on 1:24–4:20. Revisit the functions, loops, dictionaries and object-oriented sections; translate equivalent patterns into R functions and vectorised verbs.
**Learning outcomes:** Refactor repeated analysis into tested functions; distinguish iteration from vectorised operations; organise files into a maintainable project.
**Project:** Create a reusable data-quality package that reports row count, column types, missingness, duplicates and numeric ranges for a selected dataset.
**Dataset:** Palmer Penguins (measurements and species). The R package and public project include documentation and a data licence; use package data instead of copying files. [Source](https://allisonhorst.github.io/palmerpenguins/)
**Tools:** Python: functions, pathlib, pytest; R: functions, purrr, testthat; Git.
**Instructions:** 1) Write small pure functions. 2) Add input checks. 3) Compose a single quality_report function. 4) Write tests for empty data, missing values and duplicate records. 5) Mirror the interface in R. 6) Compare output tables.
**Checkpoints:** Tests pass; functions do not mutate the input unexpectedly; outputs are stable and documented.
**Deliverables:** quality_report Python module; R script or mini-package; tests; usage examples.
**Estimated time:** 10 hours

### Week 04 - Spreadsheets, Files, Git & Reproducible Projects (Beginner)
**Topics:** CSV, XLSX, JSON and Parquet; spreadsheet formulas, tables, filters and pivot tables; data validation; folder conventions; Git commits, branches, diffs, pull requests; README and environment files.
**Resources:** [Excel training](https://support.microsoft.com/en-us/excel) · [Google Sheets training](https://support.google.com/a/users/answer/9282959) · [Git book](https://git-scm.com/book/en/v2) · [GitHub Skills](https://skills.github.com/)
**YouTube / video lesson:** [Git and GitHub for Beginners - Crash Course](https://www.youtube.com/watch?v=RGOj5yH7evk) - **freeCodeCamp.org (course by Gwen Faraday)**, ~1h 10m. Shows local commits, pushing, SSH, branching, and forking; use the workflow to version analysis code and review changes.
**Learning outcomes:** Import/export common formats; document a data dictionary; use a Git branching workflow; keep secrets and data files out of commits.
**Project:** Build a traceable spreadsheet-to-analysis workflow: validate an input sheet, transform to tidy CSV, compare spreadsheet pivot totals with Python and R aggregates, and commit all code/documentation.
**Dataset:** A small public WDI CSV plus a learner-created spreadsheet transformation; use public WDI metadata to document fields. [Source](https://data.worldbank.org/)
**Tools:** LibreOffice Calc or Google Sheets (free tier); Python: openpyxl, pandas; R: readxl, writexl; Git and GitHub CLI.
**Instructions:** 1) Create a data dictionary. 2) Add dropdown/data validation for category fields. 3) Create a pivot table. 4) Import the same source into Python/R. 5) Reconcile totals. 6) Make a feature branch and open a pull request.
**Checkpoints:** Totals reconcile; source data remain unchanged; commit history explains changes; credentials are absent from Git history.
**Deliverables:** validated_workbook.xlsx; data_dictionary.csv; Python/R scripts; pull request link or local branch record.
**Estimated time:** 11 hours

### Week 05 - SQL, Relational Data & Database Design (Beginner → Intermediate)
**Topics:** Relational modelling, primary/foreign keys, normalisation, SELECT/WHERE, joins, aggregation, CTEs, subqueries, window functions, views, indexes, transactions and query plans.
**Resources:** [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html) · [SQLBolt](https://sqlbolt.com/) · [DuckDB documentation](https://duckdb.org/docs/) · [SQLite tutorial](https://www.sqlite.org/lang.html)
**YouTube / video lesson:** [SQL Tutorial - Full Database Course for Beginners](https://www.youtube.com/watch?v=HXV3zeQKqGY) - **freeCodeCamp.org (course by Mike Dane)**, ~4h 15m. Covers relational concepts, table design, queries, joins, nested queries, triggers and ER diagrams.
**Learning outcomes:** Design a small relational schema; write correct joins and aggregations; explain grain and avoid duplicate-count errors; query SQL from Python/R.
**Project:** Build a service-delivery analytics mart from the Chinook schema or an open multi-table equivalent. Answer five questions using SQL first, then call the queries from Python and R.
**Dataset:** Chinook sample music-store database (SQLite); use the official sample database and its documentation. [Source](https://github.com/lerocha/chinook-database)
**Tools:** SQLite or PostgreSQL; DuckDB; Python: sqlite3/SQLAlchemy; R: DBI/RSQLite/duckdb.
**Instructions:** 1) Inspect tables and keys. 2) Draw an ERD. 3) Write joins and grouped measures. 4) Add a window-function ranking. 5) Create a view. 6) Export result tables to both languages.
**Checkpoints:** No unintended fan-out; row counts and totals explained; SQL queries are parameterised; schema and ERD are committed.
**Deliverables:** schema.sql; analysis_queries.sql; ERD.png; Python/R database connection examples; query findings.
**Estimated time:** 12 hours

### Week 06 - Data Quality, Cleaning & Validation (Beginner → Intermediate)
**Topics:** Data types, missing-value encodings, duplicates, inconsistent categories, invalid dates, outliers, referential integrity, validation rules, cleaning logs and data contracts.
**Resources:** [pandas user guide](https://pandas.pydata.org/docs/user_guide/) · [tidyr](https://tidyr.tidyverse.org/) · [Great Expectations](https://docs.greatexpectations.io/) · [Frictionless](https://framework.frictionlessdata.io/)
**YouTube / video lesson:** [Python for Data Analysis | Real-World Beginner Project with Pandas](https://www.youtube.com/watch?v=mO8j0ixh-M0) - **Data Geek is my name**, ~29m. A practical cleaning workflow covering nulls, duplicates, text, dates, numeric conversion and revenue calculations.
**Learning outcomes:** Profile a raw extract, state cleaning rules, implement validation checks and retain an auditable record of changes.
**Project:** Repair a messy beneficiary/service-delivery dataset with intentionally inconsistent dates, duplicate IDs, missing values and category variants. Use synthetic records only; never upload real personal records.
**Dataset:** Use bundled synthetic `data/sample/messy_service_delivery.csv`; later compare selected data-quality issues with UCI Bank Marketing after checking terms. [Source](https://archive.ics.uci.edu/)
**Tools:** Python: pandas, pandera; R: readr, janitor, dplyr, pointblank; spreadsheets for inspection.
**Instructions:** 1) Generate or use the supplied raw fixture. 2) Profile before cleaning. 3) Write explicit rules. 4) Clean in Python and R. 5) Validate keys, ranges and categories. 6) Compare raw-to-clean row counts and create a cleaning log.
**Checkpoints:** Every transformation is recorded; identifiers remain stable; no sensitive values enter the repository; unresolved issues are reported.
**Deliverables:** cleaning_log.csv; validation_report.md; cleaned synthetic dataset; paired scripts.
**Estimated time:** 11 hours

### Week 07 - Data Wrangling, Joins & Tidy Data (Beginner → Intermediate)
**Topics:** Tidy data principles; select/filter/mutate/group/summarise; joins; pivot_longer/pivot_wider; pandas merge/melt/pivot; string/date handling; reshaping and unit harmonisation.
**Resources:** [R for Data Science: Data transformation](https://r4ds.hadley.nz/data-transform) · [pandas merge guide](https://pandas.pydata.org/docs/user_guide/merging.html) · [tidyr pivoting](https://tidyr.tidyverse.org/articles/pivot.html)
**YouTube / video lesson:** [Python Pandas Tutorial (Part 8): Grouping and Aggregating](https://www.youtube.com/watch?v=txMdrV1Ut64) - **Corey Schafer**, ~49m. Demonstrates groupby, aggregate functions, grouped summaries and practical questions; reproduce the same operations with dplyr.
**Learning outcomes:** Reshape wide/long tables, combine multiple sources safely, and explain join cardinality and data grain.
**Project:** Integrate bike-share trip demand with weather/time variables; produce a tidy fact table and compare daily/hourly summaries.
**Dataset:** UCI Bike Sharing dataset (hour/day records and weather attributes); verify dataset citation and CC BY 4.0 terms. [Source](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
**Tools:** Python: pandas, pyjanitor; R: dplyr, tidyr, lubridate, stringr.
**Instructions:** 1) Inspect table grains. 2) Standardise dates and categories. 3) Join on documented keys. 4) Reshape one table. 5) Compute group summaries. 6) Test for accidental row multiplication.
**Checkpoints:** Join keys and expected cardinality are written down; row counts are reconciled; long/wide transformations are reversible where appropriate.
**Deliverables:** tidy_dataset.parquet or CSV; join_audit.md; summary tables and scripts.
**Estimated time:** 11 hours

### Week 08 - Exploratory Data Analysis & Descriptive Statistics (Intermediate)
**Topics:** Univariate/bivariate/multivariate EDA; distributions; quantiles; robust summaries; missingness patterns; outlier diagnostics; group comparisons; correlation vs association; EDA narratives.
**Resources:** [pandas getting started](https://pandas.pydata.org/docs/getting_started/) · [R4DS: Exploratory Data Analysis](https://r4ds.hadley.nz/exploratory-data-analysis.html) · [StatQuest video index](https://statquest.org/video-index/)
**YouTube / video lesson:** [The Main Ideas behind Probability Distributions](https://www.youtube.com/watch?v=oI3hZJqXJuc) - **StatQuest with Josh Starmer**, ~8m (approx.). Builds intuition for distributions, a foundational EDA skill before fitting models.
**Learning outcomes:** Produce a reproducible EDA, choose robust summaries, separate signal from data-quality artefacts, and formulate testable follow-up questions.
**Project:** Perform an EDA of East African development indicators (Kenya, Uganda, Tanzania, Rwanda, Ethiopia). Compare levels and trends without treating country-year rows as independent people.
**Dataset:** World Bank WDI or Gapminder country-year indicators; use at least four indicators and document the population-level unit of analysis. [Source](https://data.worldbank.org/)
**Tools:** Python: pandas, scipy, ydata-profiling; R: skimr, summarytools, dplyr.
**Instructions:** 1) Set country/time scope. 2) Profile missingness. 3) Create distribution and trend summaries. 4) Compare countries using robust statistics. 5) Identify anomalies and breaks. 6) Write three hypotheses for later modelling.
**Checkpoints:** Every chart has labelled axes and units; missingness is discussed; correlations are not described causally; repeated observations are acknowledged.
**Deliverables:** EDA notebook in Python and R; six-plot report; issue log; 500-word insight memo.
**Estimated time:** 12 hours

### Week 09 - Data Visualisation, Storytelling & Dashboards (Intermediate)
**Topics:** Grammar of graphics; chart selection; scales, facets and annotations; uncertainty display; accessible palettes; dashboard layout; interaction; audience-specific narrative; misleading graphics.
**Resources:** [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/) · [Seaborn tutorial](https://seaborn.pydata.org/tutorial.html) · [ggplot2 book](https://ggplot2-book.org/) · [Observable Plot](https://observablehq.com/plot/)
**YouTube / video lesson:** [Data Visualization with R | GGPlot In R | R Programming For Beginners](https://www.youtube.com/watch?v=7TsD6eUFQ8o) - **Great Learning**, ~1h (approx.). A practical ggplot2 session covering charts and the grammar-of-graphics approach; use the same visual specification in Python and R.
**Learning outcomes:** Select visual encodings that fit the question; produce accessible, annotated charts; build a compact interactive dashboard; communicate uncertainty.
**Project:** Build a two-tab interactive energy-transition dashboard with geography/year filters and a downloadable chart/table. Publish a static report with a short narrative for policy stakeholders.
**Dataset:** Our World in Data energy or CO₂ indicators; respect dataset-specific source attribution and licence notes. [Source](https://ourworldindata.org/energy)
**Tools:** Python: matplotlib, seaborn, plotly, streamlit; R: ggplot2, plotly, shiny; Quarto.
**Instructions:** 1) Define dashboard audience. 2) Choose four indicators. 3) Build static charts in both languages. 4) Add filters and download controls. 5) Add uncertainty/source annotations. 6) Test mobile and colour accessibility.
**Checkpoints:** Chart titles state the finding; units and sources appear; filters update all dependent views; no chart implies unsupported causality.
**Deliverables:** Python Streamlit or Plotly dashboard; R Shiny/Quarto counterpart; screenshots; narrative brief.
**Estimated time:** 12 hours

### Week 10 - Probability, Sampling & Distributions (Intermediate)
**Topics:** Probability rules; conditional probability; common distributions; expectation and variance; sampling frames; random sampling; CLT; sampling distributions; bootstrap; simulation.
**Resources:** [OpenIntro Statistics](https://www.openintro.org/book/os/) · [SciPy stats](https://docs.scipy.org/doc/scipy/reference/stats.html) · [R probability distributions](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Distributions.html)
**YouTube / video lesson:** [The Main Ideas behind Probability Distributions](https://www.youtube.com/watch?v=oI3hZJqXJuc) - **StatQuest with Josh Starmer**, ~8m (approx.). Explains how distributions represent variation and probabilities; simulate the same distributions in Python and R.
**Learning outcomes:** Simulate sampling distributions, choose distributional assumptions thoughtfully, and explain the central limit theorem without overstating it.
**Project:** Create an interactive sampling laboratory with sliders for sample size and distribution. Compare empirical sampling distributions for means and medians against theoretical approximations.
**Dataset:** Palmer Penguins for empirical distributions; add simulated samples so inference assumptions can be demonstrated transparently. [Source](https://allisonhorst.github.io/palmerpenguins/)
**Tools:** Python: numpy.random, scipy.stats; R: stats, infer, rsample.
**Instructions:** 1) Select one penguin measurement. 2) Plot its empirical distribution. 3) Repeatedly sample with replacement. 4) Compare sample sizes. 5) Implement equivalent simulations in R. 6) Explain when the CLT approximation may be poor.
**Checkpoints:** Random seeds are set; simulation count is recorded; plots distinguish population data from simulated sample statistics.
**Deliverables:** Sampling simulator notebook; distribution plots; short interpretation.
**Estimated time:** 10 hours

### Week 11 - Statistical Inference: Tests, Confidence Intervals & Bootstrap (Intermediate)
**Topics:** Estimands; null/alternative hypotheses; Type I/II error; p-values; confidence intervals; effect sizes; multiple testing; bootstrap; permutation tests; statistical vs practical significance.
**Resources:** [OpenIntro Statistics](https://www.openintro.org/book/os/) · [SciPy statistical tests](https://docs.scipy.org/doc/scipy/reference/stats.html) · [infer](https://infer.tidymodels.org/)
**YouTube / video lesson:** [p-values: What they are and how to interpret them](https://www.youtube.com/watch?v=vemZtEM63GY) - **StatQuest with Josh Starmer**, ~11m. Explains the meaning and limits of a p-value, including why it is not effect size or the probability the null is true.
**Learning outcomes:** Select and interpret inferential procedures; report estimates and intervals; explain assumptions and multiplicity; avoid dichotomous p-value reasoning.
**Project:** Compare penguin body mass across species and sex using a prespecified estimand. Use visualisation, a parametric and a resampling interval, and a transparent assumptions section.
**Dataset:** Gapminder or Palmer Penguins; define a comparison carefully and report group sizes and uncertainty. [Source](https://github.com/open-numbers/ddf--gapminder--systema_globalis)
**Tools:** Python: scipy, statsmodels, pingouin; R: stats, infer, broom.
**Instructions:** 1) Write estimand and hypotheses. 2) Explore distributions and missingness. 3) Fit the selected test. 4) Bootstrap an interval. 5) Report effect size and uncertainty. 6) Compare results across languages.
**Checkpoints:** No p-value-only conclusion; assumptions and effect-size scale are explicit; sampling limitations are discussed.
**Deliverables:** Inference report; code; table of estimates, intervals and p-values; assumptions log.
**Estimated time:** 11 hours

### Week 12 - Regression Modelling & Diagnostics (Intermediate → Advanced)
**Topics:** Linear and logistic regression; interactions; transformations; categorical encoding; confounding; residual analysis; heteroskedasticity; collinearity; calibration; model specification.
**Resources:** [statsmodels regression guide](https://www.statsmodels.org/stable/user-guide.html) · [R4DS modelling](https://r4ds.hadley.nz/model-basics.html) · [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html)
**YouTube / video lesson:** [Linear Regression, Clearly Explained!!!](https://www.youtube.com/watch?v=nk2CQITm_eo) - **StatQuest with Josh Starmer**, ~30m (approx.). Builds intuition for least squares, R-squared, multiple regression and model fit; the channel also links a step-by-step R companion.
**Learning outcomes:** Specify and fit linear/logistic models; diagnose assumptions; interpret coefficients on the correct scale; distinguish association from causal effect.
**Project:** Model daily bike rental demand with weather and calendar covariates. Compare a baseline and adjusted model, inspect residuals, and explain coefficient interpretation.
**Dataset:** UCI Bike Sharing dataset for continuous demand; optionally use UCI Bank Marketing for logistic classification. [Source](https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset)
**Tools:** Python: statsmodels, scikit-learn; R: stats, broom, performance, marginaleffects.
**Instructions:** 1) Define outcome and predictors. 2) Split by time where appropriate. 3) Fit baseline and expanded models. 4) Check residuals, collinearity and influential points. 5) Compare metrics. 6) Write a non-causal interpretation.
**Checkpoints:** Model formula documented; leakage avoided; diagnostics accompany fit metrics; uncertainty reported.
**Deliverables:** Model notebook and scripts; diagnostics panel; coefficient table; technical memo.
**Estimated time:** 12 hours

### Week 13 - Survey Methods, Experimental Design & Power (Advanced)
**Topics:** Target populations; probability/non-probability sampling; stratification and clustering; survey weights; questionnaire design; measurement validity; randomisation; blocking; factorial designs; power and sample-size planning; ethics.
**Resources:** [World Bank LSMS](https://www.worldbank.org/en/programs/lsms) · [DHS Program data](https://dhsprogram.com/data/) · [OpenIntro Statistics](https://www.openintro.org/book/os/) · [pwr package](https://cran.r-project.org/package=pwr)
**YouTube / video lesson:** [Causal Inference - Lecture 2.1 | Introduction to directed acyclic graphs (DAGs)](https://www.youtube.com/watch?v=XmVtu04KiJ8) - **Professor Fernando Hartwig**, ~30m (approx.). Uses DAGs to make causal assumptions explicit; pair with the course material on randomisation, sampling and measurement before analysing an intervention.
**Learning outcomes:** Draft an analysis-ready survey plan; identify sampling and measurement threats; estimate power under stated assumptions; distinguish randomised designs from observational comparisons.
**Project:** Design a county-level peer-education evaluation. Specify clusters, outcomes, questionnaire indicators, randomisation unit, minimum detectable effect and analysis plan.
**Dataset:** Use bundled `data/sample/synthetic_peer_programme.csv`, plus simulated cluster-size/ICC scenarios; no real participant data. [Source](https://cran.r-project.org/package=DeclareDesign)
**Tools:** Python: statsmodels.stats.power, scipy; R: survey, srvyr, pwr, DeclareDesign.
**Instructions:** 1) Define target population and sampling frame. 2) Draw a design diagram. 3) Create a synthetic baseline dataset. 4) Estimate power for alternative cluster sizes/ICC. 5) Write a survey instrument blueprint. 6) Document consent, safeguarding and field-quality procedures.
**Checkpoints:** Power assumptions are visible; clustering is accounted for; primary outcome and estimand are prespecified; sensitive data minimisation is described.
**Deliverables:** evaluation_protocol.md; synthetic power notebook; questionnaire map; sampling and ethics note.
**Estimated time:** 12 hours

### Week 14 - Missing Data, Measurement Error & Sensitivity Analysis (Advanced)
**Topics:** MCAR/MAR/MNAR; missingness mechanisms; complete-case analysis; single/multiple imputation; chained equations; measurement error; misclassification; sensitivity analysis; missing-not-at-random limits.
**Resources:** [mice package](https://amices.org/mice/) · [Missing data in pandas](https://pandas.pydata.org/docs/user_guide/missing_data.html) · [NHANES](https://wwwn.cdc.gov/nchs/nhanes/)
**YouTube / video lesson:** [R Tutorial: Handling missing data](https://www.youtube.com/watch?v=kpx6MIjSQik) - **DataCamp**, Not reliably surfaced in the indexed listing; check the YouTube player. Introduces missingness patterns, diagnosis and options for handling NAs. Pair it with the unit's reading on MCAR, MAR, MNAR, multiple imputation and sensitivity analysis.
**Learning outcomes:** Diagnose missingness, choose defensible handling strategies, implement multiple imputation where justified, and test sensitivity to assumptions.
**Project:** Analyse missingness in a public-health-style dataset. Compare complete case, simple imputation and multiple imputation only where assumptions support them; quantify changes in conclusions.
**Dataset:** Start with synthetic `data/sample/synthetic_missingness.csv`, then optionally replicate with a documented NHANES public-use extract. [Source](https://wwwn.cdc.gov/nchs/nhanes/)
**Tools:** Python: pandas, scikit-learn imputation, statsmodels; R: mice, naniar, VIM, survey.
**Instructions:** 1) Map missingness by variable and subgroup. 2) Assess plausible mechanism. 3) Define an analysis model. 4) Compare complete case and justified imputation. 5) Run sensitivity analysis. 6) Explain what data cannot identify.
**Checkpoints:** Imputation model includes analysis variables; imputed values are plausible; uncertainty is retained; no MNAR claim is made without sensitivity assumptions.
**Deliverables:** missingness_report; imputation notebook; sensitivity table; methodological appendix.
**Estimated time:** 12 hours

### Week 15 - Supervised Machine Learning (Advanced)
**Topics:** Prediction vs explanation; train/validation/test; preprocessing pipelines; regression/classification; regularisation; trees; random forests; boosting; cross-validation; class imbalance; thresholding; model cards.
**Resources:** [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html) · [Tidymodels](https://www.tidymodels.org/) · [Kaggle Learn: Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning) · [Fairlearn](https://fairlearn.org/)
**YouTube / video lesson:** [Machine Learning with Python and Scikit-Learn – Full Course](https://www.youtube.com/watch?v=hDKCxebp88A) - **freeCodeCamp.org (course by Aakash N S)**, ~17h; use modules 1–4 selectively. A practical course moving from regression and classification to tree ensembles, project workflow, boosting and unsupervised learning.
**Learning outcomes:** Build leakage-resistant predictive workflows; compare baselines and complex models; use appropriate metrics and calibration; document fairness and deployment limits.
**Project:** Predict a campaign response using UCI Bank Marketing data. Treat this as a teaching prediction exercise, not a real marketing decision system.
**Dataset:** UCI Bank Marketing dataset; verify CC BY 4.0 attribution, balance and target definition before modelling. [Source](https://archive.ics.uci.edu/dataset/222/bank+marketing)
**Tools:** Python: scikit-learn, xgboost (optional); R: tidymodels, ranger, xgboost; SHAP/permutation importance.
**Instructions:** 1) Define target and prediction time. 2) Split without leakage. 3) Build baseline. 4) Fit regularised and tree models. 5) Tune inside cross-validation. 6) Evaluate discrimination, calibration, subgroup errors and threshold consequences.
**Checkpoints:** Preprocessing is fitted inside folds; test data are untouched until final evaluation; class imbalance and fairness are discussed.
**Deliverables:** reproducible ML pipeline; evaluation report; model card; error analysis.
**Estimated time:** 12 hours

### Week 16 - Unsupervised Learning & Dimension Reduction (Advanced)
**Topics:** Distance metrics; scaling; k-means; hierarchical clustering; density methods; PCA; embeddings; cluster validation; stability; interpretation and limitations.
**Resources:** [scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html) · [FactoMineR](https://cran.r-project.org/package=FactoMineR) · [StatQuest video index](https://statquest.org/video-index/)
**YouTube / video lesson:** [Principal Component Analysis (PCA) clearly explained (2015)](https://www.youtube.com/watch?v=_UVHneBUBW0) - **StatQuest with Josh Starmer**, ~21m. Explains variance, principal components, loadings and scree plots; use the linked updated step-by-step follow-up when implementing.
**Learning outcomes:** Apply scaling and dimension reduction appropriately; compare clustering approaches; assess stability and avoid naming clusters as natural truths.
**Project:** Create and compare PCA plus two clustering approaches on penguin measurements. Interpret loadings and stability; test how standardisation changes results.
**Dataset:** Palmer Penguins numeric measurements; optionally include a synthetic high-dimensional dataset to demonstrate the curse of dimensionality. [Source](https://allisonhorst.github.io/palmerpenguins/)
**Tools:** Python: scikit-learn, scipy; R: stats, cluster, factoextra, FactoMineR.
**Instructions:** 1) Define numeric features and missingness handling. 2) Standardise. 3) Fit PCA. 4) Select cluster number using multiple diagnostics. 5) Compare algorithms/stability. 6) Label clusters cautiously and show uncertainty.
**Checkpoints:** Scaling choice justified; cluster labels are not treated as ground truth; stability and sensitivity are shown.
**Deliverables:** PCA and clustering notebook; biplot; stability chart; interpretation memo.
**Estimated time:** 10 hours

### Week 17 - Time-Series Analysis & Forecasting (Advanced)
**Topics:** Trend, seasonality and noise; stationarity; decomposition; lag features; rolling windows; ARIMA; exogenous regressors; backtesting; prediction intervals; forecast metrics; concept drift.
**Resources:** [Forecasting: Principles and Practice (3e)](https://otexts.com/fpp3/) · [statsmodels TSA](https://www.statsmodels.org/stable/user-guide.html) · [fable](https://fable.tidyverts.org/)
**YouTube / video lesson:** [Time Series Forecasting in Python - Tutorial for Beginners](https://www.youtube.com/watch?v=fxx_E0ojKrc) - **freeCodeCamp.org (course by Marco Peixeiro)**, ~1h 32m. Covers baselines, ARIMA, cross-validation, exogenous variables, prediction intervals and forecast evaluation.
**Learning outcomes:** Build honest time-based validation; compare naïve and statistical baselines; report forecast intervals and operational consequences.
**Project:** Forecast a climate or service-demand series for one location. Compare seasonal-naïve and ARIMA/ETS forecasts with rolling-origin evaluation.
**Dataset:** NOAA climate time series or World Bank monthly/annual indicators where frequency is suitable; retain date metadata and station/country identifiers. [Source](https://www.ncei.noaa.gov/cdo-web/)
**Tools:** Python: pandas, statsmodels, sktime; R: forecast, fable, tsibble.
**Instructions:** 1) Plot series and calendar gaps. 2) Define forecast horizon. 3) Create naïve baseline. 4) Fit ARIMA/ETS. 5) Backtest using rolling origins. 6) Plot intervals and explain forecast use limits.
**Checkpoints:** No random train/test split for ordered time; all transformations are fit within each training window; prediction intervals are present.
**Deliverables:** forecast notebook; backtest table; forecast chart; operational note.
**Estimated time:** 12 hours

### Week 18 - Text Analysis & Unstructured Data (Advanced)
**Topics:** Text acquisition and rights; tokenisation; normalisation; TF-IDF; n-grams; topic models; sentiment limitations; named-entity recognition; evaluation; privacy and de-identification; image/audio metadata overview.
**Resources:** [NLTK Book](https://www.nltk.org/book/) · [spaCy course](https://course.spacy.io/) · [quanteda](https://quanteda.io/) · [Hugging Face course](https://huggingface.co/learn)
**YouTube / video lesson:** [Natural Language Processing with spaCy & Python - Course for Beginners](https://www.youtube.com/watch?v=dIUTsFT2MeQ) - **freeCodeCamp.org (course by Dr. William Mattingly)**, ~2h 40m. Covers spaCy pipelines, linguistic annotation, NER, word vectors, matching and custom components.
**Learning outcomes:** Create a transparent text-analysis workflow; distinguish exploratory text features from validated measurements; evaluate annotation and model error.
**Project:** Analyse a small corpus of public-domain texts or public policy documents. Compare term-frequency and TF-IDF patterns, then run a simple classifier with held-out evaluation.
**Dataset:** NLTK Gutenberg public-domain texts for foundational methods; alternatively use UCI SMS Spam Collection after reviewing its data-use terms and appropriate citation. [Source](https://www.nltk.org/book/ch02.html)
**Tools:** Python: nltk, spaCy, scikit-learn; R: quanteda, tidytext, text2vec.
**Instructions:** 1) Record source and reuse rights. 2) Prepare text. 3) Build baseline features. 4) Fit a simple model. 5) Review false positives/negatives. 6) Write an ethics note on language, dialect, privacy and representativeness.
**Checkpoints:** No private messages or personal records; train/test split is document-level; results do not claim to infer personal attributes or intent.
**Deliverables:** text-analysis notebook; corpus manifest; evaluation report; ethical-use note.
**Estimated time:** 11 hours

### Week 19 - Geospatial Analysis & Spatial Statistics (Advanced)
**Topics:** CRS and coordinate systems; vector/raster data; spatial joins; buffers; overlays; spatial autocorrelation; choropleths; geocoding risks; raster sampling; spatial cross-validation; map accessibility.
**Resources:** [GeoPandas](https://geopandas.org/en/stable/) · [sf](https://r-spatial.github.io/sf/) · [QGIS Training Manual](https://docs.qgis.org/latest/en/docs/training_manual/) · [OSM attribution](https://www.openstreetmap.org/copyright)
**YouTube / video lesson:** [GeoSpatial Analysis With Python For Beginners | Use Python For GIS Analysis](https://www.youtube.com/watch?v=IRJC67zm6nk) - **The GIS Hub**, ~1h 08m. Hands-on GeoPandas, coordinate data, vector layers, spatial geometry and map visualisation; use it as the Python introduction before the paired sf/terra lab in R.
**Learning outcomes:** Read and transform spatial data; choose an appropriate CRS; perform spatial joins and overlays; explain ecological fallacy and spatial dependence.
**Project:** Map access to selected public facilities in one Kenyan county. Create a population-weighted proximity indicator using synthetic/public facility points only; discuss incomplete mapping.
**Dataset:** OpenStreetMap roads/facilities and WorldPop population raster for a selected Kenyan county; use OSM attribution/ODbL and WorldPop dataset-specific licence. [Source](https://www.worldpop.org/ · https://www.openstreetmap.org/)
**Tools:** Python: geopandas, shapely, rasterio, pyproj; R: sf, terra, tmap; QGIS.
**Instructions:** 1) Choose county boundary source. 2) Verify CRS and licences. 3) Load roads/facilities/population. 4) Create spatial join and distance measures. 5) Map underserved areas. 6) Test sensitivity to distance threshold and spatial resolution.
**Checkpoints:** CRS is reported; OSM attribution included; raster resampling method documented; no exact home addresses are mapped.
**Deliverables:** spatial notebook; GeoPackage; map; methods and limitations note.
**Estimated time:** 12 hours

### Week 20 - Causal Inference & Programme Evaluation (Advanced → Doctoral)
**Topics:** Potential outcomes; DAGs; confounding; selection bias; randomised trials; matching; inverse probability weighting; difference-in-differences; regression discontinuity; instrumental variables; synthetic controls; assumptions and sensitivity.
**Resources:** [The Effect](https://theeffectbook.net/) · [Causal Inference: The Mixtape](https://mixtape.scunning.com/) · [What If](https://miguelhernan.org/whatifbook) · [DoWhy](https://www.pywhy.org/dowhy/)
**YouTube / video lesson:** [Causal Inference - Lecture 2.1 | Introduction to directed acyclic graphs (DAGs)](https://www.youtube.com/watch?v=XmVtu04KiJ8) - **Professor Fernando Hartwig**, ~30m (approx.). Introduces DAGs as a way to make causal assumptions explicit; use alongside the full free causal-inference course materials.
**Learning outcomes:** Define a causal estimand; draw and critique DAGs; state identification assumptions; estimate one quasi-experimental design; communicate robustness limits.
**Project:** Evaluate a hypothetical training programme using Lalonde data. Estimate an unadjusted difference, regression adjustment and matching; discuss overlap and unmeasured confounding.
**Dataset:** Lalonde job-training data distributed through R's MatchIt ecosystem; cite the original study and use package documentation. Compare with a synthetic intervention dataset. [Source](https://cran.r-project.org/package=MatchIt)
**Tools:** Python: DoWhy, EconML, statsmodels; R: MatchIt, fixest, did, WeightIt, dagitty.
**Instructions:** 1) Define treatment, outcome and estimand. 2) Draw DAG. 3) Inspect overlap. 4) Fit alternative estimators. 5) Run balance and sensitivity checks. 6) Write an assumptions-first conclusion.
**Checkpoints:** No causal claim without identification assumptions; balance is not proof of no confounding; limitations and target population are explicit.
**Deliverables:** causal analysis plan; DAG; paired scripts; robustness appendix; 1,000-word evaluation brief.
**Estimated time:** 12 hours

### Week 21 - Advanced Models: GLMs, Multilevel & Survival Analysis (Doctoral)
**Topics:** Exponential-family GLMs; Poisson/negative binomial; overdispersion; mixed-effects models; random slopes; intraclass correlation; marginal effects; survival/time-to-event; censoring; Cox model; diagnostics.
**Resources:** [statsmodels guide](https://www.statsmodels.org/stable/user-guide.html) · [lme4](https://lme4.github.io/lme4/) · [survival package](https://cran.r-project.org/package=survival) · [brms](https://paul-buerkner.github.io/brms/)
**YouTube / video lesson:** [StatQuest: Logistic Regression](https://www.youtube.com/watch?v=yIYKR4sgzI8) - **StatQuest with Josh Starmer**, ~10m. A compact conceptual refresher for the logit link and probability interpretation before advancing to GLMs and multilevel models.
**Learning outcomes:** Choose a model family appropriate to outcome distribution and sampling structure; interpret fixed/random effects; analyse censored outcomes; diagnose fit.
**Project:** Model repeated reaction times with random intercepts/slopes, then analyse time-to-event data with censoring. Explain why ordinary linear regression is inadequate for each structure.
**Dataset:** sleepstudy data (lme4) for repeated measures and survival::lung data for a survival-analysis demonstration; cite package data sources. [Source](https://lme4.github.io/lme4/reference/sleepstudy.html)
**Tools:** Python: statsmodels, lifelines, PyMC; R: lme4, glmmTMB, survival, broom.mixed, brms.
**Instructions:** 1) Identify outcome type and clustering. 2) Fit a simple reference model. 3) Fit a mixed model. 4) Interpret variance components. 5) Fit a Cox model to survival data. 6) Check proportional hazards and report uncertainty.
**Checkpoints:** Random effects align to design; censoring is handled; diagnostics and convergence are reported; model complexity is justified.
**Deliverables:** advanced_models notebook; model comparison table; diagnostic plots; methods note.
**Estimated time:** 12 hours

### Week 22 - Bayesian Inference & Computational Statistics (Doctoral)
**Topics:** Bayes' theorem; priors; likelihood; posterior; conjugacy; MCMC; HMC/NUTS; convergence; posterior predictive checks; hierarchical models; prior sensitivity; simulation and Monte Carlo error.
**Resources:** [Bayesian Data Analysis resources](https://www.stat.columbia.edu/~gelman/book/) · [Stan User's Guide](https://mc-stan.org/users/documentation/) · [PyMC](https://www.pymc.io/projects/docs/en/stable/learn.html) · [brms](https://paul-buerkner.github.io/brms/)
**YouTube / video lesson:** [How to write your first Stan program](https://www.youtube.com/watch?v=YZZSYIx1-mw) - **Ben Lambert**, ~28m. Walks through a simple Stan model, running MCMC and checking convergence diagnostics; useful for both R and Python learners.
**Learning outcomes:** Specify a generative model; choose and justify priors; fit a Bayesian model; assess convergence and posterior predictive adequacy; perform prior sensitivity analysis.
**Project:** Estimate a hierarchical county-level outcome with partial pooling. Compare prior choices, inspect chains and posterior predictive distributions, and contrast with a frequentist baseline.
**Dataset:** Use synthetic `data/sample/synthetic_county_outcomes.csv` or a verified radon teaching dataset; document the package and original source. [Source](https://mc-stan.org/users/documentation/tutorials)
**Tools:** Python: PyMC, ArviZ, CmdStanPy; R: brms, rstan, posterior, bayesplot; Stan.
**Instructions:** 1) Define generative process. 2) Specify weakly informative priors. 3) Fit model using CmdStan/PyMC. 4) Check R-hat, ESS, divergences and trace plots. 5) Run posterior predictive checks. 6) Conduct prior sensitivity analysis.
**Checkpoints:** Convergence is not inferred from a single metric; prior choices are justified; posterior predictions are checked; all random seeds and software versions recorded.
**Deliverables:** Bayesian model code; posterior diagnostics; prior sensitivity report; reproducibility manifest.
**Estimated time:** 12 hours

### Week 23 - Reproducible Research, Data Engineering & CI/CD (Doctoral)
**Topics:** Literate programming; Quarto; project environments; dependency lockfiles; workflow orchestration; data provenance; DVC; containers; automated testing; CI; GitHub Actions; open science; data-management plans.
**Resources:** [Quarto documentation](https://quarto.org/docs/) · [The Turing Way](https://the-turing-way.netlify.app/) · [DVC User Guide](https://doc.dvc.org/user-guide) · [GitHub Actions](https://docs.github.com/en/actions) · [renv](https://rstudio.github.io/renv/)
**YouTube / video lesson:** [Quarto Crash Course | Create Professional Reports, Dashboards & Websites w/ Markdown & Python Code!](https://www.youtube.com/watch?v=_VKxTPWDhA4) - **Posit PBC (video by Keith Galli)**, ~1h 36m. Demonstrates Quarto setup, Python notebooks, reports, dashboards, parameterised reports and publishing. The workflow also applies to R documents.
**Learning outcomes:** Render an analysis from a clean environment; track dependencies and lineage; automate tests and reporting; design a safe data-management plan.
**Project:** Convert one earlier unit into a fully reproducible repository project. A single command should install/check dependencies, run tests, recreate outputs and render a report.
**Dataset:** Reuse WDI and one small public dataset from earlier units; add source snapshots or API retrieval metadata rather than committing restricted data. [Source](https://data.worldbank.org/)
**Tools:** Python: uv or conda, pytest, DVC; R: renv, testthat; Quarto, GitHub Actions, Docker/Podman.
**Instructions:** 1) Clean the project structure. 2) Pin Python/R dependencies. 3) Add data provenance and DVC metadata if appropriate. 4) Add smoke tests. 5) Add GitHub Actions. 6) Render Quarto report and publish to Pages.
**Checkpoints:** No credentials in repository; build runs on a clean runner; datasets are fetched legally; tests and render status are visible.
**Deliverables:** reproducible project; CI workflow; Quarto report; environment lockfiles; data-management plan.
**Estimated time:** 12 hours

### Week 24 - Doctoral Capstone: Research, Publication & Defence (Doctoral / PhD-level practice)
**Topics:** Research gap and contribution; literature synthesis; theoretical framework; question and estimand; preregistration; methods protocol; power/identification; ethics; robustness; limitations; open materials; manuscript structure; peer review; oral defence.
**Resources:** [The Turing Way](https://the-turing-way.netlify.app/) · [OSF Guides](https://help.osf.io/) · [EQUATOR Network](https://www.equator-network.org/) · [Quarto manuscript](https://quarto.org/docs/manuscripts/) · [Zenodo](https://zenodo.org/)
**YouTube / video lesson:** [Reproducible Manuscripts with Quarto](https://www.youtube.com/watch?v=BoiW9UWDLY0) - **Mine Çetinkaya-Rundel (Posit Conference)**, ~35m. Explains how a computational manuscript can bundle text, source code, computed results and references into a submission-ready reproducible package.
**Learning outcomes:** Develop an original, bounded research proposal; produce a reproducible analysis package; defend design, assumptions and limitations; respond to peer review.
**Project:** Complete a dissertation-style research package in a Kenya/East Africa domain: climate resilience, humanitarian operations, public health, urban access or financial inclusion. Submit a protocol, analysis, paper, reproducibility package and oral defence.
**Dataset:** Choose one public, openly licensed dataset from WDI, NOAA, NHANES, OSM/WorldPop or UCI. Confirm source terms, provenance and suitability before analysis. [Source](https://data.worldbank.org/ · https://www.ncei.noaa.gov/cdo-web/ · https://archive.ics.uci.edu/)
**Tools:** Both language tracks; Quarto; GitHub; citation manager (Zotero); OSF; Zenodo; GitHub Actions.
**Instructions:** 1) State a novel, feasible research question. 2) Summarise the literature and contribution. 3) Submit a protocol/preregistration before final analysis. 4) Implement a defensible design in Python and R. 5) Run robustness and sensitivity analyses. 6) Produce a Quarto manuscript and reproducible code/data manifest. 7) Conduct peer review and a 10-minute defence.
**Checkpoints:** Research contribution is explicit; data use is lawful; methods answer the question; limitations are candid; clean rerun is successful; code and manuscript agree.
**Deliverables:** proposal; protocol/preregistration; reproducible Python/R analysis; manuscript; poster; 10-minute defence; response-to-review memo.
**Estimated time:** 12 hours
