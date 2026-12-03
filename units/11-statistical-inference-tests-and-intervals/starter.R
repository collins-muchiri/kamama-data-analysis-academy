# Week 11: Statistical Inference: Tests, Confidence Intervals & Bootstrap
# Run from the repository root. Store permitted datasets locally in data/raw/.

suppressPackageStartupMessages({
  library(readr)
  library(dplyr)
  library(janitor)
})

data_dir <- file.path("data", "raw")
output_dir <- file.path("data", "processed")
dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)

data_path <- file.path(data_dir, "REPLACE_WITH_APPROVED_DATA.csv")

if (!file.exists(data_path)) {
  message("Starter ready. Download the approved dataset and update data_path.")
} else {
  dat <- read_csv(data_path, show_col_types = FALSE) |>
    clean_names()

  print(dim(dat))
  print(head(dat))
  # TODO: Complete the steps in this unit's README.
  # TODO: Add validation checks, labelled outputs and a reproducibility note.
}
