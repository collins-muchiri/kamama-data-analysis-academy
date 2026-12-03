# Week 08: Exploratory Data Analysis & Descriptive Statistics

**Level:** Intermediate  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Univariate/bivariate/multivariate EDA; distributions; quantiles; robust summaries; missingness patterns; outlier diagnostics; group comparisons; correlation vs association; EDA narratives.

## Free learning resources
[pandas getting started](https://pandas.pydata.org/docs/getting_started/) · [R4DS: Exploratory Data Analysis](https://r4ds.hadley.nz/exploratory-data-analysis.html) · [StatQuest video index](https://statquest.org/video-index/)

## Video lesson
**The Main Ideas behind Probability Distributions** , StatQuest with Josh Starmer · ~8m (approx.)

Builds intuition for distributions, a foundational EDA skill before fitting models.

Link: https://www.youtube.com/watch?v=oI3hZJqXJuc

## Learning outcomes
Produce a reproducible EDA, choose robust summaries, separate signal from data-quality artefacts, and formulate testable follow-up questions.

## Project brief
Perform an EDA of East African development indicators (Kenya, Uganda, Tanzania, Rwanda, Ethiopia). Compare levels and trends without treating country-year rows as independent people.

### Dataset and source
World Bank WDI or Gapminder country-year indicators; use at least four indicators and document the population-level unit of analysis.

Source: https://data.worldbank.org/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Set country/time scope. 2) Profile missingness. 3) Create distribution and trend summaries. 4) Compare countries using robust statistics. 5) Identify anomalies and breaks. 6) Write three hypotheses for later modelling.

### Checkpoints
Every chart has labelled axes and units; missingness is discussed; correlations are not described causally; repeated observations are acknowledged.

### Expected deliverables
EDA notebook in Python and R; six-plot report; issue log; 500-word insight memo.

## Tools
Python: pandas, scipy, ydata-profiling; R: skimr, summarytools, dplyr.

## Suggested completion sequence
1. Read this brief and record your research/analysis question.
2. Create a source manifest and a data dictionary before analysis.
3. Complete `starter.py` and document Python decisions.
4. Complete `starter.R` and reproduce the same analytical decisions in R.
5. Compare key counts, summary statistics, estimates and plots. Explain differences if libraries use different defaults.
6. Add tests/checks, a clean-run instruction and a short reflection.
7. Commit the finished work on a feature branch and open a pull request.

## Reflection prompts
- What assumption was most consequential?
- Which data-quality issue could change the conclusion?
- What cannot be inferred from this dataset?
- What would you ask the data owner before operational use?
