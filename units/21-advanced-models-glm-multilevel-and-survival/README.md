# Week 21: Advanced Models: GLMs, Multilevel & Survival Analysis

**Level:** Doctoral  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Exponential-family GLMs; Poisson/negative binomial; overdispersion; mixed-effects models; random slopes; intraclass correlation; marginal effects; survival/time-to-event; censoring; Cox model; diagnostics.

## Free learning resources
[statsmodels guide](https://www.statsmodels.org/stable/user-guide.html) · [lme4](https://lme4.github.io/lme4/) · [survival package](https://cran.r-project.org/package=survival) · [brms](https://paul-buerkner.github.io/brms/)

## Video lesson
**StatQuest: Logistic Regression** , StatQuest with Josh Starmer · ~10m

A compact conceptual refresher for the logit link and probability interpretation before advancing to GLMs and multilevel models.

Link: https://www.youtube.com/watch?v=yIYKR4sgzI8

## Learning outcomes
Choose a model family appropriate to outcome distribution and sampling structure; interpret fixed/random effects; analyse censored outcomes; diagnose fit.

## Project brief
Model repeated reaction times with random intercepts/slopes, then analyse time-to-event data with censoring. Explain why ordinary linear regression is inadequate for each structure.

### Dataset and source
sleepstudy data (lme4) for repeated measures and survival::lung data for a survival-analysis demonstration; cite package data sources.

Source: https://lme4.github.io/lme4/reference/sleepstudy.html

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Identify outcome type and clustering. 2) Fit a simple reference model. 3) Fit a mixed model. 4) Interpret variance components. 5) Fit a Cox model to survival data. 6) Check proportional hazards and report uncertainty.

### Checkpoints
Random effects align to design; censoring is handled; diagnostics and convergence are reported; model complexity is justified.

### Expected deliverables
advanced_models notebook; model comparison table; diagnostic plots; methods note.

## Tools
Python: statsmodels, lifelines, PyMC; R: lme4, glmmTMB, survival, broom.mixed, brms.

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
