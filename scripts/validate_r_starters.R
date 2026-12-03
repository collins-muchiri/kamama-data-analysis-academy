# Parse every R starter without executing data retrieval or analysis.
root <- normalizePath(".", winslash = "/", mustWork = TRUE)
units_dir <- file.path(root, "units")
units <- list.dirs(units_dir, full.names = TRUE, recursive = FALSE)
units <- units[grepl("^[0-9]{2}-", basename(units))]

if (length(units) != 24L) {
  stop(sprintf("Expected 24 unit directories; found %d", length(units)), call. = FALSE)
}

failures <- character()
for (unit in units) {
  path <- file.path(unit, "starter.R")
  if (!file.exists(path)) {
    failures <- c(failures, sprintf("%s: missing starter.R", basename(unit)))
    next
  }
  result <- tryCatch({
    parse(path, keep.source = TRUE)
    NULL
  }, error = function(e) conditionMessage(e))
  if (!is.null(result)) {
    failures <- c(failures, sprintf("%s/starter.R: %s", basename(unit), result))
  }
}

if (length(failures)) {
  cat(paste0("R starter validation failed:\n - ", paste(failures, collapse = "\n - "), "\n"))
  quit(status = 1L)
}
cat(sprintf("R starter validation passed: %d files parsed.\n", length(units)))
