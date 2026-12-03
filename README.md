# Kamama Data Analysis Academy — Python + R

**Repository description:** A free, project-led 24-week Python and R data science curriculum covering data analysis, statistics, SQL, visualization, machine learning, geospatial analysis, and reproducible research.

A free, project-led **24-week data analysis and research curriculum**. Learn Python and R side by side, supported by statistics, SQL, spreadsheets, machine learning, geospatial analysis, evaluation methods and reproducible research.

> The advanced research-practice stage is a self-study learning pathway, not a PhD degree, academic accreditation or a substitute for university supervision.

## Course goals

By completing the curriculum, learners will be able to frame analytical questions, prepare and validate data, perform statistical and machine-learning analyses, communicate findings, and deliver reproducible projects in both Python and R.

## Who should take it

- **Level:** foundations through advanced analytical and research practice.
- **Prerequisites:** no prior data-science experience is assumed. Basic computer use is helpful; programming and statistics are introduced progressively.
- **Recommended pace:** 10–12 hours per week for 24 weeks.
- **Tools:** Python 3.11+, R, Git, JupyterLab, RStudio/Posit and Quarto.

## Start here

1. Read the [24-week syllabus](curriculum/24-week-syllabus.md) and [learning calendar](curriculum/learning-calendar.md).
2. Follow the [setup guide](docs/SETUP.md). The guide includes Windows PowerShell and macOS/Linux commands.
3. Open a unit under [units/](units/). Each unit has a lesson brief and paired Python/R starter workbooks.
4. Use the [dataset source register](data/DATA_SOURCES.md); download data from its original source and check its licence before use.
5. Track progress with the [weekly learning log](templates/weekly-learning-log.md).

### Quick setup (Python)

```bash
git clone https://github.com/collins-muchiri/kamama-data-analysis-academy.git
cd kamama-data-analysis-academy
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name kamama-data-analysis --display-name "Python (Kamama)"
jupyter lab
```

For the R track and optional R kernel, follow [the complete setup guide](docs/SETUP.md). Conda users can instead run `conda env create -f environment.yml`.

## Curriculum map

| Weeks | Stage | Main topics |
|---|---|---|
| 1–4 | Foundations | analytical thinking, ethics, Python/R, programming, files and Git |
| 5–8 | Data preparation | SQL, data quality, wrangling, exploratory analysis |
| 9–12 | Statistics | visualization, probability, inference and regression |
| 13–16 | Advanced analysis | research design, missing data and machine learning |
| 17–20 | Applied methods | forecasting, text, geospatial analysis and causal inference |
| 21–24 | Research practice | advanced models, Bayesian methods, reproducibility and capstone |

See the [full syllabus](curriculum/24-week-syllabus.md) for learning outcomes, projects and checkpoints.

## Learning resources

Use the course materials in this order: follow the [24-week syllabus](curriculum/24-week-syllabus.md) and [learning calendar](curriculum/learning-calendar.md), then open the matching unit and use the references below to deepen the topic.

| Resource | What it is for |
|---|---|
| [Free resource catalogue](curriculum/resources.md) | Curated official documentation, books, roadmaps and open learning references across Python, R, statistics, SQL, spreadsheets, GIS and reproducible research |
| [24-week competency roadmap](curriculum/roadmap-alignment.md) | Maps core data-analysis skills to the course weeks and the evidence you should produce |
| [Week-by-week video guide](curriculum/video-guide.csv) | Free video companions, learning value and practical context for each week |
| [Dataset source register](data/DATA_SOURCES.md) | Public data sources, licensing cautions, retrieval and storage guidance |
| [Setup guide](docs/SETUP.md) | Python/R environments, Jupyter, RStudio and platform-specific installation steps |

**Official documentation to keep close:** [Python](https://docs.python.org/3/tutorial/), [R manuals](https://cran.r-project.org/manuals.html), [pandas](https://pandas.pydata.org/docs/), [NumPy](https://numpy.org/doc/), [scikit-learn](https://scikit-learn.org/stable/user_guide.html), [tidyverse](https://www.tidyverse.org/), [PostgreSQL](https://www.postgresql.org/docs/current/tutorial.html), [QGIS training manual](https://docs.qgis.org/latest/en/docs/training_manual/) and [Quarto](https://quarto.org/docs/).

**Study rule:** use a video or external tutorial as a supplement, not as proof of mastery. Complete the corresponding notebook or script, exercises, assessment and a small reproducible project before marking a skill complete.

## Repository guide

- [`curriculum/`](curriculum/) — syllabus, calendar, learning resources and roadmap alignment.
- [`units/`](units/) — 24 lesson folders with project briefs, Python/R scripts and descriptive Jupyter notebook filenames.
- [`assessments/`](assessments/) and [`capstones/`](capstones/) — quizzes, rubrics, peer review and research projects.
- [`data/`](data/) — source register and small synthetic teaching fixtures; bulk third-party data are not stored here.
- [`docs/`](docs/) — setup, deployment and learner guidance.

## Data protection and licensing

Use only data whose terms permit your intended use. Never commit credentials, raw restricted datasets, private participant records or unredacted exports. Large datasets belong in local ignored folders or approved external storage. Review [data/DATA_SOURCES.md](data/DATA_SOURCES.md) and [SECURITY.md](SECURITY.md) before contributing.

Original course text and instructional materials are covered by [CC BY 4.0](LICENSE), and original code examples by [MIT](CODE_LICENSE), unless a file states otherwise. Third-party materials retain their own terms.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), keep examples reproducible, and submit focused pull requests. The repository includes automated checks under [`.github/workflows/`](.github/workflows/).
