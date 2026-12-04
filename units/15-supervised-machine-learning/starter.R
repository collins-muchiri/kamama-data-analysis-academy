# Week 15: Supervised Machine Learning
# Run from the repository root after retrieving the UCI Bank Marketing CSV.
# Do not use the "duration" field: it is measured after the marketing call and
# leaks information that would not be available at the prediction time.

suppressPackageStartupMessages({
  library(readr)
  library(dplyr)
  library(janitor)
  library(tidymodels)
})

set.seed(42)

data_dir <- file.path("data", "raw")
output_dir <- file.path("data", "processed")
dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)
data_path <- file.path(data_dir, "bank-full.csv")

if (!file.exists(data_path)) {
  stop(
    paste(
      "Dataset not found:", data_path,
      "Retrieve the UCI Bank Marketing dataset after reviewing its terms.",
      "Keep the raw file local and do not commit it."
    ),
    call. = FALSE
  )
}

# The UCI full dataset is semicolon-delimited.
bank <- read_delim(data_path, delim = ";", show_col_types = FALSE) |>
  clean_names() |>
  mutate(y = factor(y, levels = c("no", "yes")))

required_columns <- c("y")
missing_columns <- setdiff(required_columns, names(bank))
if (length(missing_columns) > 0) {
  stop(
    paste("Missing required columns:", paste(missing_columns, collapse = ", ")),
    call. = FALSE
  )
}
if (anyNA(bank$y)) {
  stop("Target contains missing or unrecognised labels.", call. = FALSE)
}

# Remove post-outcome information before any split or model fitting.
model_data <- bank |>
  select(-any_of(c("duration"))) |>
  filter(!is.na(y)) |>
  droplevels()

split <- initial_split(model_data, prop = 0.8, strata = y)
train_data <- training(split)
test_data <- testing(split)

# Baseline: predict the majority class observed in the training set only.
majority_class <- names(which.max(table(train_data$y)))
baseline_accuracy <- mean(test_data$y == majority_class)

# All learned preprocessing is estimated inside each resampling fold.
model_recipe <- recipe(y ~ ., data = train_data) |>
  step_string2factor(all_nominal_predictors()) |>
  step_unknown(all_nominal_predictors()) |>
  step_novel(all_nominal_predictors()) |>
  step_dummy(all_nominal_predictors()) |>
  step_zv(all_predictors()) |>
  step_normalize(all_numeric_predictors())

model_spec <- logistic_reg() |>
  set_engine("glm") |>
  set_mode("classification")

model_workflow <- workflow() |>
  add_recipe(model_recipe) |>
  add_model(model_spec)

folds <- vfold_cv(train_data, v = 5, strata = y)
cv_results <- fit_resamples(
  model_workflow,
  resamples = folds,
  control = control_resamples(save_pred = TRUE)
)

final_fit <- last_fit(model_workflow, split = split)
test_predictions <- collect_predictions(final_fit)

class_metrics <- metric_set(accuracy, sens, spec)
classification_metrics <- class_metrics(
  test_predictions,
  truth = y,
  estimate = .pred_class
)
auc_metric <- roc_auc(test_predictions, truth = y, .pred_yes)
test_metrics <- bind_rows(classification_metrics, auc_metric)

comparison <- tibble(
  model = c("majority_class_baseline", "logistic_regression"),
  test_accuracy = c(
    baseline_accuracy,
    test_metrics |> filter(.metric == "accuracy") |> pull(.estimate)
  )
)

print(collect_metrics(cv_results))
print(test_metrics)
print(comparison)

write_csv(test_metrics, file.path(output_dir, "bank_marketing_test_metrics.csv"))
write_csv(comparison, file.path(output_dir, "bank_marketing_baseline_comparison.csv"))
saveRDS(final_fit, file.path(output_dir, "bank_marketing_logistic_workflow.rds"))

# Before interpreting results, assess calibration, class-specific errors,
# threshold consequences, subgroup performance and the limits of this dataset.
