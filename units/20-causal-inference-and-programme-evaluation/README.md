# Week 20: Causal Inference & Programme Evaluation

**Level:** Advanced → Doctoral  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Potential outcomes; DAGs; confounding; selection bias; randomised trials; matching; inverse probability weighting; difference-in-differences; regression discontinuity; instrumental variables; synthetic controls; assumptions and sensitivity.

## Free learning resources
[The Effect](https://theeffectbook.net/) · [Causal Inference: The Mixtape](https://mixtape.scunning.com/) · [What If](https://miguelhernan.org/whatifbook) · [DoWhy](https://www.pywhy.org/dowhy/)

## Video lesson
**Causal Inference - Lecture 2.1 | Introduction to directed acyclic graphs (DAGs)** - Professor Fernando Hartwig · ~30m (approx.)

Introduces DAGs as a way to make causal assumptions explicit; use alongside the full free causal-inference course materials.

Link: https://www.youtube.com/watch?v=XmVtu04KiJ8

## Learning outcomes
Define a causal estimand; draw and critique DAGs; state identification assumptions; estimate one quasi-experimental design; communicate robustness limits.

## Project brief
Evaluate a hypothetical training programme using Lalonde data. Estimate an unadjusted difference, regression adjustment and matching; discuss overlap and unmeasured confounding.

### Dataset and source
Lalonde job-training data distributed through R's MatchIt ecosystem; cite the original study and use package documentation. Compare with a synthetic intervention dataset.

Source: https://cran.r-project.org/package=MatchIt

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define treatment, outcome and estimand. 2) Draw DAG. 3) Inspect overlap. 4) Fit alternative estimators. 5) Run balance and sensitivity checks. 6) Write an assumptions-first conclusion.

### Checkpoints
No causal claim without identification assumptions; balance is not proof of no confounding; limitations and target population are explicit.

### Expected deliverables
causal analysis plan; DAG; paired scripts; robustness appendix; 1,000-word evaluation brief.

## Tools
Python: DoWhy, EconML, statsmodels; R: MatchIt, fixest, did, WeightIt, dagitty.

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
