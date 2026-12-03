# Week 15: Supervised Machine Learning

**Level:** Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Prediction vs explanation; train/validation/test; preprocessing pipelines; regression/classification; regularisation; trees; random forests; boosting; cross-validation; class imbalance; thresholding; model cards.

## Free learning resources
[scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html) · [Tidymodels](https://www.tidymodels.org/) · [Kaggle Learn: Intro to ML](https://www.kaggle.com/learn/intro-to-machine-learning) · [Fairlearn](https://fairlearn.org/)

## Video lesson
**Machine Learning with Python and Scikit-Learn – Full Course** — freeCodeCamp.org (course by Aakash N S) · ~17h; use modules 1–4 selectively

A practical course moving from regression and classification to tree ensembles, project workflow, boosting and unsupervised learning.

Link: https://www.youtube.com/watch?v=hDKCxebp88A

## Learning outcomes
Build leakage-resistant predictive workflows; compare baselines and complex models; use appropriate metrics and calibration; document fairness and deployment limits.

## Project brief
Predict a campaign response using UCI Bank Marketing data. Treat this as a teaching prediction exercise, not a real marketing decision system.

### Dataset and source
UCI Bank Marketing dataset; verify CC BY 4.0 attribution, balance and target definition before modelling.

Source: https://archive.ics.uci.edu/dataset/222/bank+marketing

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define target and prediction time. 2) Split without leakage. 3) Build baseline. 4) Fit regularised and tree models. 5) Tune inside cross-validation. 6) Evaluate discrimination, calibration, subgroup errors and threshold consequences.

### Checkpoints
Preprocessing is fitted inside folds; test data are untouched until final evaluation; class imbalance and fairness are discussed.

### Expected deliverables
reproducible ML pipeline; evaluation report; model card; error analysis.

## Tools
Python: scikit-learn, xgboost (optional); R: tidymodels, ranger, xgboost; SHAP/permutation importance.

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
