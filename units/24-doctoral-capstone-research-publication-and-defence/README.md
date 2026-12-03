# Week 24: Doctoral Capstone: Research, Publication & Defence

**Level:** Doctoral / PhD-level practice  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Research gap and contribution; literature synthesis; theoretical framework; question and estimand; preregistration; methods protocol; power/identification; ethics; robustness; limitations; open materials; manuscript structure; peer review; oral defence.

## Free learning resources
[The Turing Way](https://the-turing-way.netlify.app/) · [OSF Guides](https://help.osf.io/) · [EQUATOR Network](https://www.equator-network.org/) · [Quarto manuscript](https://quarto.org/docs/manuscripts/) · [Zenodo](https://zenodo.org/)

## Video lesson
**Reproducible Manuscripts with Quarto** — Mine Çetinkaya-Rundel (Posit Conference) · ~35m
Link: https://www.youtube.com/watch?v=BoiW9UWDLY0
Explains how a computational manuscript can bundle text, source code, computed results and references into a submission-ready reproducible package.

## Learning outcomes
Develop an original, bounded research proposal; produce a reproducible analysis package; defend design, assumptions and limitations; respond to peer review.

## Project brief
Complete a dissertation-style research package in a Kenya/East Africa domain: climate resilience, humanitarian operations, public health, urban access or financial inclusion. Submit a protocol, analysis, paper, reproducibility package and oral defence.

### Dataset and source
Choose one public, openly licensed dataset from WDI, NOAA, NHANES, OSM/WorldPop or UCI. Confirm source terms, provenance and suitability before analysis.

Source: https://data.worldbank.org/ · https://www.ncei.noaa.gov/cdo-web/ · https://archive.ics.uci.edu/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) State a novel, feasible research question. 2) Summarise the literature and contribution. 3) Submit a protocol/preregistration before final analysis. 4) Implement a defensible design in Python and R. 5) Run robustness and sensitivity analyses. 6) Produce a Quarto manuscript and reproducible code/data manifest. 7) Conduct peer review and a 10-minute defence.

### Checkpoints
Research contribution is explicit; data use is lawful; methods answer the question; limitations are candid; clean rerun is successful; code and manuscript agree.

### Expected deliverables
proposal; protocol/preregistration; reproducible Python/R analysis; manuscript; poster; 10-minute defence; response-to-review memo.

## Tools
Both language tracks; Quarto; GitHub; citation manager (Zotero); OSF; Zenodo; GitHub Actions.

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
