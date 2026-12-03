# Week 04: Spreadsheets, Files, Git & Reproducible Projects

**Level:** Beginner  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
CSV, XLSX, JSON and Parquet; spreadsheet formulas, tables, filters and pivot tables; data validation; folder conventions; Git commits, branches, diffs, pull requests; README and environment files.

## Free learning resources
[Excel training](https://support.microsoft.com/en-us/excel) · [Google Sheets training](https://support.google.com/a/users/answer/9282959) · [Git book](https://git-scm.com/book/en/v2) · [GitHub Skills](https://skills.github.com/)

## Video lesson
**Git and GitHub for Beginners - Crash Course** - freeCodeCamp.org (course by Gwen Faraday) · ~1h 10m

Shows local commits, pushing, SSH, branching, and forking; use the workflow to version analysis code and review changes.

Link: https://www.youtube.com/watch?v=RGOj5yH7evk

## Learning outcomes
Import/export common formats; document a data dictionary; use a Git branching workflow; keep secrets and data files out of commits.

## Project brief
Build a traceable spreadsheet-to-analysis workflow: validate an input sheet, transform to tidy CSV, compare spreadsheet pivot totals with Python and R aggregates, and commit all code/documentation.

### Dataset and source
A small public WDI CSV plus a learner-created spreadsheet transformation; use public WDI metadata to document fields.

Source: https://data.worldbank.org/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Create a data dictionary. 2) Add dropdown/data validation for category fields. 3) Create a pivot table. 4) Import the same source into Python/R. 5) Reconcile totals. 6) Make a feature branch and open a pull request.

### Checkpoints
Totals reconcile; source data remain unchanged; commit history explains changes; credentials are absent from Git history.

### Expected deliverables
validated_workbook.xlsx; data_dictionary.csv; Python/R scripts; pull request link or local branch record.

## Tools
LibreOffice Calc or Google Sheets (free tier); Python: openpyxl, pandas; R: readxl, writexl; Git and GitHub CLI.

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
