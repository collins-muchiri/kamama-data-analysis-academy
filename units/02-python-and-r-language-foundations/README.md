# Week 02: Python & R Language Foundations

**Level:** Beginner  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
Installation; REPL and scripts; variables and types; vectors, lists, dictionaries and data frames; indexing; operators; functions; packages; errors; help systems.

## Free learning resources
[Python Tutorial](https://docs.python.org/3/tutorial/) · [R for Data Science (2e)](https://r4ds.hadley.nz/) · [Kaggle Learn: Python](https://www.kaggle.com/learn/python) · [Kaggle Learn: R](https://www.kaggle.com/learn/r-programming)

## Video lesson
**R Programming Tutorial - Learn the Basics of Statistical Computing** , freeCodeCamp.org (course by Barton Poulson) · ~2h 10m

Covers R installation, vectors, plots, summaries, factors, data import, clustering and regression; a practical companion to the Python track.

Link: https://www.youtube.com/watch?v=_V8eKsto3Ug

## Learning outcomes
Create and run scripts in both languages; use built-in help; manipulate common types; write simple functions; install and load packages.

## Project brief
Build a bilingual country profile tool. Learners choose a country and year range, then return population, life expectancy and GDP-per-capita summaries plus a line chart.

### Dataset and source
Gapminder country-year data (population, life expectancy, GDP per capita); downloadable through the Gapminder data repository and mirrored in the R package.

Source: https://github.com/open-numbers/ddf--gapminder--systema_globalis

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Load Gapminder data. 2) Inspect dimensions and types. 3) Write a reusable function that filters one country. 4) Summarise change across years. 5) Recreate the function in the other language. 6) Add input validation and explain one limitation.

### Checkpoints
The same country-year subset is produced by both languages; functions reject unknown country names; no missing value is silently treated as zero.

### Expected deliverables
country_profile.py; country_profile.R; notebook; country profile chart; short README.

## Tools
Python 3, R, VS Code or Posit/RStudio Desktop, JupyterLab; Python: pandas, numpy; R: base R, tibble, dplyr.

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
