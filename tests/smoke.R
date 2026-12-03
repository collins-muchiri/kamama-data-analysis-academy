root <- normalizePath(".", mustWork = TRUE)
unit_dirs <- list.dirs(file.path(root, "units"), recursive = FALSE, full.names = TRUE)
stopifnot(length(unit_dirs) == 24)
for (d in unit_dirs) {
  stopifnot(file.exists(file.path(d, "README.md")))
  stopifnot(file.exists(file.path(d, "starter.R")))
  stopifnot(file.exists(file.path(d, "starter.py")))
}
cat("R course structure check passed: 24 dual-track units.\n")
