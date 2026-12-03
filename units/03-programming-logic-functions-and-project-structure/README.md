# Week 03: Programming Logic, Functions & Project Structure

**Level:** Beginner  
**Estimated effort:** 10 hours  
**Complete both implementations:** Python and R

## Topics
Conditionals, loops, iteration, comprehensions, vectorisation, function design, scope, modules, namespaces, exceptions, unit tests, tidy evaluation basics, package structure.

## Free learning resources
[Python standard library tutorial](https://docs.python.org/3/tutorial/) · [Advanced R](https://adv-r.hadley.nz/) · [pytest documentation](https://docs.pytest.org/) · [testthat](https://testthat.r-lib.org/)

## Video lesson
**Learn Python - Full Course for Beginners [Tutorial] (functions, loops, classes chapters)** , freeCodeCamp.org · ~4h 26m; focus on 1:24-4:20

Revisit the functions, loops, dictionaries and object-oriented sections; translate equivalent patterns into R functions and vectorised verbs.

Link: https://www.youtube.com/watch?v=rfscVS0vtbw

## Learning outcomes
Refactor repeated analysis into tested functions; distinguish iteration from vectorised operations; organise files into a maintainable project.

## Project brief
Create a reusable data-quality package that reports row count, column types, missingness, duplicates and numeric ranges for a selected dataset.

### Dataset and source
Palmer Penguins (measurements and species). The R package and public project include documentation and a data licence; use package data instead of copying files.

Source: https://allisonhorst.github.io/palmerpenguins/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Write small pure functions. 2) Add input checks. 3) Compose a single quality_report function. 4) Write tests for empty data, missing values and duplicate records. 5) Mirror the interface in R. 6) Compare output tables.

### Checkpoints
Tests pass; functions do not mutate the input unexpectedly; outputs are stable and documented.

### Expected deliverables
quality_report Python module; R script or mini-package; tests; usage examples.

## Tools
Python: functions, pathlib, pytest; R: functions, purrr, testthat; Git.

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
