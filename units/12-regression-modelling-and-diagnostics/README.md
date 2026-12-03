# Week 12: Regression Modelling & Diagnostics

**Level:** Intermediate → Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Linear and logistic regression; interactions; transformations; categorical encoding; confounding; residual analysis; heteroskedasticity; collinearity; calibration; model specification.

## Free learning resources
[statsmodels regression guide](https://www.statsmodels.org/stable/user-guide.html) · [R4DS modelling](https://r4ds.hadley.nz/model-basics.html) · [scikit-learn linear models](https://scikit-learn.org/stable/modules/linear_model.html)

## Video lesson
**Linear Regression, Clearly Explained!!!** — StatQuest with Josh Starmer · ~30m (approx.)

Builds intuition for least squares, R-squared, multiple regression and model fit; the channel also links a step-by-step R companion.

Link: https://www.youtube.com/watch?v=nk2CQITm_eo

## Learning outcomes
Specify and fit linear/logistic models; diagnose assumptions; interpret coefficients on the correct scale; distinguish association from causal effect.

## Project brief
Model daily bike rental demand with weather and calendar covariates. Compare a baseline and adjusted model, inspect residuals, and explain coefficient interpretation.

### Dataset and source
UCI Bike Sharing dataset for continuous demand; optionally use UCI Bank Marketing for logistic classification.

Source: https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define outcome and predictors. 2) Split by time where appropriate. 3) Fit baseline and expanded models. 4) Check residuals, collinearity and influential points. 5) Compare metrics. 6) Write a non-causal interpretation.

### Checkpoints
Model formula documented; leakage avoided; diagnostics accompany fit metrics; uncertainty reported.

### Expected deliverables
Model notebook and scripts; diagnostics panel; coefficient table; technical memo.

## Tools
Python: statsmodels, scikit-learn; R: stats, broom, performance, marginaleffects.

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
