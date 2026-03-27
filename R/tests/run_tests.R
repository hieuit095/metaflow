if (!requireNamespace("reticulate", quietly = TRUE)) {
  stop("The 'reticulate' package is required to run tests. Install it with: install.packages('reticulate')")
}
library(reticulate)

pkg_path <- normalizePath(file.path(dirname(parent.frame(2)$ofile), ".."), winslash = "/")

if (!virtualenv_exists("r-metaflow")) {
  virtualenv_create("r-metaflow")
}
virtualenv_install("r-metaflow", c(pkg_path, "pandas", "numpy"))
use_virtualenv("r-metaflow")

source("testthat.R")
source("run_integration_tests.R")