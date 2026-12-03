# Setup guide

## Hardware and access assumptions
A modern laptop with 8 GB RAM is sufficient for most units. Use small samples for large datasets. Keep raw datasets outside Git. The course is designed for local-first learning and can also be run in Google Colab or Kaggle Notebooks where the dataset terms and account requirements allow.

## Install the core tools
1. Install Python 3.11+ from https://www.python.org/downloads/ or Miniforge from https://github.com/conda-forge/miniforge.
2. Install R from https://cran.r-project.org/.
3. Install the free, open-source RStudio Desktop from https://posit.co/download/rstudio-desktop/ (or use VS Code with R/Python extensions).
4. Install Git from https://git-scm.com/downloads/.
5. Install GitHub CLI from https://cli.github.com/.
6. Install Quarto from https://quarto.org/docs/get-started/.
7. Optional: install QGIS, PostgreSQL, DuckDB and Docker/Podman for relevant units.

## Python environment (Windows PowerShell)
```powershell
cd kamama-data-analysis-academy
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name kamama-data-analysis --display-name "Python (Kamama)"
jupyter lab
```

## Python environment (macOS/Linux)
```bash
cd kamama-data-analysis-academy
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --user --name kamama-data-analysis --display-name "Python (Kamama)"
jupyter lab
```

Alternative: `conda env create -f environment.yml && conda activate kamama-data-analysis`.

## R environment
Open RStudio and run:
```r
install.packages(c(
  "tidyverse", "readxl", "janitor", "lubridate", "skimr",
  "broom", "tidymodels", "sf", "terra", "DBI", "RSQLite",
  "testthat", "quarto", "renv", "mice", "survey", "lme4",
  "survival", "brms", "posterior", "bayesplot"
))
```
Some advanced packages may require system libraries or a C++ toolchain. Install only the packages needed for the current unit. `brms`/Stan can be computationally heavy; the course provides simulated/smaller alternatives.

## R in Jupyter (optional)
Install the IRkernel from an R console:
```r
install.packages("IRkernel")
IRkernel::installspec(user = TRUE)
```
Then restart Jupyter and choose the R kernel. The course also provides `.R` scripts and Quarto `.qmd` examples so R learners do not need Jupyter.

## Verify your environment
```bash
python -c "import pandas, numpy, sklearn; print('Python ready')"
Rscript -e 'cat("R ready:", getRversion(), "\n")'
git --version
quarto --version
```

## Kaggle datasets (optional)
Not all Kaggle datasets are licensed for reuse or redistribution. Only download a dataset after reading its individual dataset page, licence and terms. Install the official CLI with `pip install kaggle`. Preferred authentication is browser OAuth: `kaggle auth login`. The CLI also supports an API token stored locally or in `KAGGLE_API_TOKEN`; follow the current official guide at https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md. Never commit credentials or a populated `.env` file.

## Low-bandwidth workflow
- Start with small datasets and read only selected columns.
- Cache a permitted copy locally under `data/raw/`.
- Store data dictionary, retrieval date, URL, licence and checksum in your project.
- Avoid installing GPU libraries until a unit requires them.
- Use sample slices for model development, then validate once on the full permitted dataset.
