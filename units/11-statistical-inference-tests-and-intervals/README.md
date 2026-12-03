# Week 11: Statistical Inference: Tests, Confidence Intervals & Bootstrap

**Level:** Intermediate  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
Estimands; null/alternative hypotheses; Type I/II error; p-values; confidence intervals; effect sizes; multiple testing; bootstrap; permutation tests; statistical vs practical significance.

## Free learning resources
[OpenIntro Statistics](https://www.openintro.org/book/os/) · [SciPy statistical tests](https://docs.scipy.org/doc/scipy/reference/stats.html) · [infer](https://infer.tidymodels.org/)

## Video lesson
**p-values: What they are and how to interpret them** — StatQuest with Josh Starmer · ~11m

Explains the meaning and limits of a p-value, including why it is not effect size or the probability the null is true.

Link: https://www.youtube.com/watch?v=vemZtEM63GY

## Learning outcomes
Select and interpret inferential procedures; report estimates and intervals; explain assumptions and multiplicity; avoid dichotomous p-value reasoning.

## Project brief
Compare penguin body mass across species and sex using a prespecified estimand. Use visualisation, a parametric and a resampling interval, and a transparent assumptions section.

### Dataset and source
Gapminder or Palmer Penguins; define a comparison carefully and report group sizes and uncertainty.

Source: https://github.com/open-numbers/ddf--gapminder--systema_globalis

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Write estimand and hypotheses. 2) Explore distributions and missingness. 3) Fit the selected test. 4) Bootstrap an interval. 5) Report effect size and uncertainty. 6) Compare results across languages.

### Checkpoints
No p-value-only conclusion; assumptions and effect-size scale are explicit; sampling limitations are discussed.

### Expected deliverables
Inference report; code; table of estimates, intervals and p-values; assumptions log.

## Tools
Python: scipy, statsmodels, pingouin; R: stats, infer, broom.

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
