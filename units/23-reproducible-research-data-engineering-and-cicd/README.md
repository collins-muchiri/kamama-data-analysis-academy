# Week 23: Reproducible Research, Data Engineering & CI/CD

**Level:** Doctoral  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Literate programming; Quarto; project environments; dependency lockfiles; workflow orchestration; data provenance; DVC; containers; automated testing; CI; GitHub Actions; open science; data-management plans.

## Free learning resources
[Quarto documentation](https://quarto.org/docs/) · [The Turing Way](https://the-turing-way.netlify.app/) · [DVC User Guide](https://doc.dvc.org/user-guide) · [GitHub Actions](https://docs.github.com/en/actions) · [renv](https://rstudio.github.io/renv/)

## Video lesson
**Quarto Crash Course | Create Professional Reports, Dashboards & Websites w/ Markdown & Python Code!** , Posit PBC (video by Keith Galli) · ~1h 36m

Demonstrates Quarto setup, Python notebooks, reports, dashboards, parameterised reports and publishing. The workflow also applies to R documents.

Link: https://www.youtube.com/watch?v=_VKxTPWDhA4

## Learning outcomes
Render an analysis from a clean environment; track dependencies and lineage; automate tests and reporting; design a safe data-management plan.

## Project brief
Convert one earlier unit into a fully reproducible repository project. A single command should install/check dependencies, run tests, recreate outputs and render a report.

### Dataset and source
Reuse WDI and one small public dataset from earlier units; add source snapshots or API retrieval metadata rather than committing restricted data.

Source: https://data.worldbank.org/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Clean the project structure. 2) Pin Python/R dependencies. 3) Add data provenance and DVC metadata if appropriate. 4) Add smoke tests. 5) Add GitHub Actions. 6) Render Quarto report and publish to Pages.

### Checkpoints
No credentials in repository; build runs on a clean runner; datasets are fetched legally; tests and render status are visible.

### Expected deliverables
reproducible project; CI workflow; Quarto report; environment lockfiles; data-management plan.

## Tools
Python: uv or conda, pytest, DVC; R: renv, testthat; Quarto, GitHub Actions, Docker/Podman.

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
