# Week 14: Missing Data, Measurement Error & Sensitivity Analysis

**Level:** Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
MCAR/MAR/MNAR; missingness mechanisms; complete-case analysis; single/multiple imputation; chained equations; measurement error; misclassification; sensitivity analysis; missing-not-at-random limits.

## Free learning resources
[mice package](https://amices.org/mice/) · [Missing data in pandas](https://pandas.pydata.org/docs/user_guide/missing_data.html) · [NHANES](https://wwwn.cdc.gov/nchs/nhanes/)

## Video lesson
**R Tutorial: Handling missing data** — DataCamp · Not reliably surfaced; check YouTube player
Link: https://www.youtube.com/watch?v=kpx6MIjSQik
Introduces missingness patterns, diagnosis and options for handling NAs. Pair it with the unit's reading on MCAR, MAR, MNAR, multiple imputation and sensitivity analysis.
Supplementary R cleaning lesson (54m, hosted on Mathew K Analytics): https://www.mathewkanalytics.com/lessons/r-programming-zero-to-expert/

## Learning outcomes
Diagnose missingness, choose defensible handling strategies, implement multiple imputation where justified, and test sensitivity to assumptions.

## Project brief
Analyse missingness in a public-health-style dataset. Compare complete case, simple imputation and multiple imputation only where assumptions support them; quantify changes in conclusions.

### Dataset and source
Start with the bundled `data/sample/synthetic_missingness.csv` to test MCAR/MAR/MNAR workflows. Then optionally repeat with a small, appropriate NHANES public-use extract; document weights, survey design, variable definitions and source terms.

Sample fixture: `data/sample/synthetic_missingness.csv`  
Optional external method/dataset reference: https://wwwn.cdc.gov/nchs/nhanes/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Map missingness by variable and subgroup. 2) Assess plausible mechanism. 3) Define an analysis model. 4) Compare complete case and justified imputation. 5) Run sensitivity analysis. 6) Explain what data cannot identify.

### Checkpoints
Imputation model includes analysis variables; imputed values are plausible; uncertainty is retained; no MNAR claim is made without sensitivity assumptions.

### Expected deliverables
missingness_report; imputation notebook; sensitivity table; methodological appendix.

## Tools
Python: pandas, scikit-learn imputation, statsmodels; R: mice, naniar, VIM, survey.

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
