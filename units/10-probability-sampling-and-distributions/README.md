# Week 10: Probability, Sampling & Distributions

**Level:** Intermediate  
**Estimated effort:** 10 hours  
**Complete both implementations:** Python and R

## Topics
Probability rules; conditional probability; common distributions; expectation and variance; sampling frames; random sampling; CLT; sampling distributions; bootstrap; simulation.

## Free learning resources
[OpenIntro Statistics](https://www.openintro.org/book/os/) · [SciPy stats](https://docs.scipy.org/doc/scipy/reference/stats.html) · [R probability distributions](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Distributions.html)

## Video lesson
**The Main Ideas behind Probability Distributions** — StatQuest with Josh Starmer · ~8m (approx.)

Explains how distributions represent variation and probabilities; simulate the same distributions in Python and R.

Link: https://www.youtube.com/watch?v=oI3hZJqXJuc

## Learning outcomes
Simulate sampling distributions, choose distributional assumptions thoughtfully, and explain the central limit theorem without overstating it.

## Project brief
Create an interactive sampling laboratory with sliders for sample size and distribution. Compare empirical sampling distributions for means and medians against theoretical approximations.

### Dataset and source
Palmer Penguins for empirical distributions; add simulated samples so inference assumptions can be demonstrated transparently.

Source: https://allisonhorst.github.io/palmerpenguins/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Select one penguin measurement. 2) Plot its empirical distribution. 3) Repeatedly sample with replacement. 4) Compare sample sizes. 5) Implement equivalent simulations in R. 6) Explain when the CLT approximation may be poor.

### Checkpoints
Random seeds are set; simulation count is recorded; plots distinguish population data from simulated sample statistics.

### Expected deliverables
Sampling simulator notebook; distribution plots; short interpretation.

## Tools
Python: numpy.random, scipy.stats; R: stats, infer, rsample.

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
