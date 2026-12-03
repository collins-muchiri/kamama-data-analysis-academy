# Week 07: Data Wrangling, Joins & Tidy Data

**Level:** Beginner → Intermediate  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
Tidy data principles; select/filter/mutate/group/summarise; joins; pivot_longer/pivot_wider; pandas merge/melt/pivot; string/date handling; reshaping and unit harmonisation.

## Free learning resources
[R for Data Science: Data transformation](https://r4ds.hadley.nz/data-transform) · [pandas merge guide](https://pandas.pydata.org/docs/user_guide/merging.html) · [tidyr pivoting](https://tidyr.tidyverse.org/articles/pivot.html)

## Video lesson
**Python Pandas Tutorial (Part 8): Grouping and Aggregating** - Corey Schafer · ~49m

Demonstrates groupby, aggregate functions, grouped summaries and practical questions; reproduce the same operations with dplyr.

Link: https://www.youtube.com/watch?v=txMdrV1Ut64

## Learning outcomes
Reshape wide/long tables, combine multiple sources safely, and explain join cardinality and data grain.

## Project brief
Integrate bike-share trip demand with weather/time variables; produce a tidy fact table and compare daily/hourly summaries.

### Dataset and source
UCI Bike Sharing dataset (hour/day records and weather attributes); verify dataset citation and CC BY 4.0 terms.

Source: https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Inspect table grains. 2) Standardise dates and categories. 3) Join on documented keys. 4) Reshape one table. 5) Compute group summaries. 6) Test for accidental row multiplication.

### Checkpoints
Join keys and expected cardinality are written down; row counts are reconciled; long/wide transformations are reversible where appropriate.

### Expected deliverables
tidy_dataset.parquet or CSV; join_audit.md; summary tables and scripts.

## Tools
Python: pandas, pyjanitor; R: dplyr, tidyr, lubridate, stringr.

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
