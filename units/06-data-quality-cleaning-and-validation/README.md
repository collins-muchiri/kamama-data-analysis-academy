# Week 06: Data Quality, Cleaning & Validation

**Level:** Beginner → Intermediate  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
Data types, missing-value encodings, duplicates, inconsistent categories, invalid dates, outliers, referential integrity, validation rules, cleaning logs and data contracts.

## Free learning resources
[pandas user guide](https://pandas.pydata.org/docs/user_guide/) · [tidyr](https://tidyr.tidyverse.org/) · [Great Expectations](https://docs.greatexpectations.io/) · [Frictionless](https://framework.frictionlessdata.io/)

## Video lesson
**Python for Data Analysis | Real-World Beginner Project with Pandas** , Data Geek is my name · ~29m

A practical cleaning workflow covering nulls, duplicates, text, dates, numeric conversion and revenue calculations.

Link: https://www.youtube.com/watch?v=mO8j0ixh-M0

## Learning outcomes
Profile a raw extract, state cleaning rules, implement validation checks and retain an auditable record of changes.

## Project brief
Repair a messy beneficiary/service-delivery dataset with intentionally inconsistent dates, duplicate IDs, missing values and category variants. Use synthetic records only; never upload real personal records.

### Dataset and source
Use the bundled, wholly synthetic fixture `data/sample/messy_service_delivery.csv`. It contains no real individuals or beneficiaries. In a later unit, compare relevant variable-quality issues with the UCI Bank Marketing dataset after checking its terms.

Sample fixture: `data/sample/messy_service_delivery.csv`  
Optional external method/dataset reference: https://archive.ics.uci.edu/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Generate or use the supplied raw fixture. 2) Profile before cleaning. 3) Write explicit rules. 4) Clean in Python and R. 5) Validate keys, ranges and categories. 6) Compare raw-to-clean row counts and create a cleaning log.

### Checkpoints
Every transformation is recorded; identifiers remain stable; no sensitive values enter the repository; unresolved issues are reported.

### Expected deliverables
cleaning_log.csv; validation_report.md; cleaned synthetic dataset; paired scripts.

## Tools
Python: pandas, pandera; R: readr, janitor, dplyr, pointblank; spreadsheets for inspection.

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
