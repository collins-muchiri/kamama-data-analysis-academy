# Week 13: Survey Methods, Experimental Design & Power

**Level:** Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Target populations; probability/non-probability sampling; stratification and clustering; survey weights; questionnaire design; measurement validity; randomisation; blocking; factorial designs; power and sample-size planning; ethics.

## Free learning resources
[World Bank LSMS](https://www.worldbank.org/en/programs/lsms) · [DHS Program data](https://dhsprogram.com/data/) · [OpenIntro Statistics](https://www.openintro.org/book/os/) · [pwr package](https://cran.r-project.org/package=pwr)

## Video lesson
**Causal Inference - Lecture 2.1 | Introduction to directed acyclic graphs (DAGs)** , Professor Fernando Hartwig · ~30m (approx.)

Uses DAGs to make causal assumptions explicit; pair with the course material on randomisation, sampling and measurement before analysing an intervention.

Link: https://www.youtube.com/watch?v=XmVtu04KiJ8

## Learning outcomes
Draft an analysis-ready survey plan; identify sampling and measurement threats; estimate power under stated assumptions; distinguish randomised designs from observational comparisons.

## Project brief
Design a county-level peer-education evaluation. Specify clusters, outcomes, questionnaire indicators, randomisation unit, minimum detectable effect and analysis plan.

### Dataset and source
Start with `data/sample/synthetic_peer_programme.csv` and simulate additional cluster sizes/ICC values. The records are invented and are not real participants. Use DeclareDesign for design simulation.

Sample fixture: `data/sample/synthetic_peer_programme.csv`  
Optional external method/dataset reference: https://cran.r-project.org/package=DeclareDesign

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define target population and sampling frame. 2) Draw a design diagram. 3) Create a synthetic baseline dataset. 4) Estimate power for alternative cluster sizes/ICC. 5) Write a survey instrument blueprint. 6) Document consent, safeguarding and field-quality procedures.

### Checkpoints
Power assumptions are visible; clustering is accounted for; primary outcome and estimand are prespecified; sensitive data minimisation is described.

### Expected deliverables
evaluation_protocol.md; synthetic power notebook; questionnaire map; sampling and ethics note.

## Tools
Python: statsmodels.stats.power, scipy; R: survey, srvyr, pwr, DeclareDesign.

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
