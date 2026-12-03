# Week 22: Bayesian Inference & Computational Statistics

**Level:** Doctoral  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Bayes' theorem; priors; likelihood; posterior; conjugacy; MCMC; HMC/NUTS; convergence; posterior predictive checks; hierarchical models; prior sensitivity; simulation and Monte Carlo error.

## Free learning resources
[Bayesian Data Analysis resources](https://www.stat.columbia.edu/~gelman/book/) · [Stan User's Guide](https://mc-stan.org/users/documentation/) · [PyMC](https://www.pymc.io/projects/docs/en/stable/learn.html) · [brms](https://paul-buerkner.github.io/brms/)

## Video lesson
**How to write your first Stan program** — Ben Lambert · ~28m
Link: https://www.youtube.com/watch?v=YZZSYIx1-mw
Walks through a simple Stan model, running MCMC and checking convergence diagnostics; useful for both R and Python learners.

## Learning outcomes
Specify a generative model; choose and justify priors; fit a Bayesian model; assess convergence and posterior predictive adequacy; perform prior sensitivity analysis.

## Project brief
Estimate a hierarchical county-level outcome with partial pooling. Compare prior choices, inspect chains and posterior predictive distributions, and contrast with a frequentist baseline.

### Dataset and source
Start with bundled `data/sample/synthetic_county_outcomes.csv`; compare a pooled, unpooled and varying-intercept model. Optionally use the radon teaching dataset from a verified Bayesian package and document its package/source terms.

Sample fixture: `data/sample/synthetic_county_outcomes.csv`  
Optional external method/dataset reference: https://mc-stan.org/users/documentation/tutorials

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define generative process. 2) Specify weakly informative priors. 3) Fit model using CmdStan/PyMC. 4) Check R-hat, ESS, divergences and trace plots. 5) Run posterior predictive checks. 6) Conduct prior sensitivity analysis.

### Checkpoints
Convergence is not inferred from a single metric; prior choices are justified; posterior predictions are checked; all random seeds and software versions recorded.

### Expected deliverables
Bayesian model code; posterior diagnostics; prior sensitivity report; reproducibility manifest.

## Tools
Python: PyMC, ArviZ, CmdStanPy; R: brms, rstan, posterior, bayesplot; Stan.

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
