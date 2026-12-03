# Week 17: Time-Series Analysis & Forecasting

**Level:** Advanced  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Trend, seasonality and noise; stationarity; decomposition; lag features; rolling windows; ARIMA; exogenous regressors; backtesting; prediction intervals; forecast metrics; concept drift.

## Free learning resources
[Forecasting: Principles and Practice (3e)](https://otexts.com/fpp3/) · [statsmodels TSA](https://www.statsmodels.org/stable/user-guide.html) · [fable](https://fable.tidyverts.org/)

## Video lesson
**Time Series Forecasting in Python - Tutorial for Beginners** — freeCodeCamp.org (course by Marco Peixeiro) · ~1h 32m

Covers baselines, ARIMA, cross-validation, exogenous variables, prediction intervals and forecast evaluation.

Link: https://www.youtube.com/watch?v=fxx_E0ojKrc

## Learning outcomes
Build honest time-based validation; compare naïve and statistical baselines; report forecast intervals and operational consequences.

## Project brief
Forecast a climate or service-demand series for one location. Compare seasonal-naïve and ARIMA/ETS forecasts with rolling-origin evaluation.

### Dataset and source
NOAA climate time series or World Bank monthly/annual indicators where frequency is suitable; retain date metadata and station/country identifiers.

Source: https://www.ncei.noaa.gov/cdo-web/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Plot series and calendar gaps. 2) Define forecast horizon. 3) Create naïve baseline. 4) Fit ARIMA/ETS. 5) Backtest using rolling origins. 6) Plot intervals and explain forecast use limits.

### Checkpoints
No random train/test split for ordered time; all transformations are fit within each training window; prediction intervals are present.

### Expected deliverables
forecast notebook; backtest table; forecast chart; operational note.

## Tools
Python: pandas, statsmodels, sktime; R: forecast, fable, tsibble.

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
