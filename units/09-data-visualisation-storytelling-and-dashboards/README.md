# Week 09: Data Visualisation, Storytelling & Dashboards

**Level:** Intermediate  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Grammar of graphics; chart selection; scales, facets and annotations; uncertainty display; accessible palettes; dashboard layout; interaction; audience-specific narrative; misleading graphics.

## Free learning resources
[Matplotlib tutorials](https://matplotlib.org/stable/tutorials/) · [Seaborn tutorial](https://seaborn.pydata.org/tutorial.html) · [ggplot2 book](https://ggplot2-book.org/) · [Observable Plot](https://observablehq.com/plot/)

## Video lesson
**Data Visualization with R | GGPlot In R | R Programming For Beginners** — Great Learning · ~1h (approx.)
Link: https://www.youtube.com/watch?v=7TsD6eUFQ8o
A practical ggplot2 session covering charts and the grammar-of-graphics approach; use the same visual specification in Python and R.

## Learning outcomes
Select visual encodings that fit the question; produce accessible, annotated charts; build a compact interactive dashboard; communicate uncertainty.

## Project brief
Build a two-tab interactive energy-transition dashboard with geography/year filters and a downloadable chart/table. Publish a static report with a short narrative for policy stakeholders.

### Dataset and source
Our World in Data energy or CO₂ indicators; respect dataset-specific source attribution and licence notes.

Source: https://ourworldindata.org/energy

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define dashboard audience. 2) Choose four indicators. 3) Build static charts in both languages. 4) Add filters and download controls. 5) Add uncertainty/source annotations. 6) Test mobile and colour accessibility.

### Checkpoints
Chart titles state the finding; units and sources appear; filters update all dependent views; no chart implies unsupported causality.

### Expected deliverables
Python Streamlit or Plotly dashboard; R Shiny/Quarto counterpart; screenshots; narrative brief.

## Tools
Python: matplotlib, seaborn, plotly, streamlit; R: ggplot2, plotly, shiny; Quarto.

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
