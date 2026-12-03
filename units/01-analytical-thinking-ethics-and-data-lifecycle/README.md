# Week 01: Analytical Thinking, Ethics & the Data Lifecycle

**Level:** Foundations  
**Estimated effort:** 10 hours  
**Complete both implementations:** Python and R

## Topics
The analytical lifecycle; decision questions vs. descriptive questions; units of analysis; data provenance; privacy, consent, minimisation, bias, fairness, and responsible use; open science and limitations.

## Free learning resources
[Our World in Data](https://ourworldindata.org/) · [World Bank Data](https://data.worldbank.org/) · [UK Government Data Ethics Framework](https://www.gov.uk/government/publications/data-ethics-framework/data-ethics-framework-2020) · [The Turing Way](https://the-turing-way.netlify.app/)

## Video lesson
**A Beginners Guide To The Data Analysis Process** , CareerFoundry · ~11m
Link: https://www.youtube.com/watch?v=lgCNTuLBMK4
Introduces the end-to-end lifecycle: define the question, collect data, clean, analyse and communicate. Use it to frame the analysis charter before coding.

## Learning outcomes
Translate a broad operational question into an answerable analytical question; define population, unit, outcome, exposure, time window and decision; write a data-risk and provenance note.

## Project brief
Write a two-page analytical charter for a Kenya-relevant question (for example, whether electricity access and urban population growth move together across East African countries). Retrieve two WDI indicators, define a unit of analysis, document data provenance, and create a baseline summary table in both languages.

### Dataset and source
World Bank World Development Indicators (WDI), country-level indicator time series. Use a small set of indicators and retain indicator metadata; the World Bank open-data terms and indicator lineage still apply.

Source: https://data.worldbank.org/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) State the decision and primary question. 2) Define target population, unit, outcomes and time window. 3) Download no more than two indicators. 4) Record source, retrieval date, indicator definitions and known gaps. 5) Produce the same descriptive table in Python and R. 6) Write a short limitations and privacy note.

### Checkpoints
Question is answerable; no ecological inference is made about individuals; each indicator has a definition; Python and R summaries agree to rounding.

### Expected deliverables
analysis_charter.md; source_register.csv; one summary table; limitations memo; paired Python/R notebooks.

## Tools
Python, R, JupyterLab, RStudio, Git, Markdown; Python: pandas; R: readr/tibble.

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
