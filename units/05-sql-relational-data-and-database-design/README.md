# Week 05: SQL, Relational Data & Database Design

**Level:** Beginner → Intermediate  
**Estimated effort:** 12 hours  
**Complete both implementations:** Python and R

## Topics
Relational modelling, primary/foreign keys, normalisation, SELECT/WHERE, joins, aggregation, CTEs, subqueries, window functions, views, indexes, transactions and query plans.

## Free learning resources
[PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html) · [SQLBolt](https://sqlbolt.com/) · [DuckDB documentation](https://duckdb.org/docs/) · [SQLite tutorial](https://www.sqlite.org/lang.html)

## Video lesson
**SQL Tutorial - Full Database Course for Beginners** — freeCodeCamp.org (course by Mike Dane) · ~4h 15m

Covers relational concepts, table design, queries, joins, nested queries, triggers and ER diagrams.

Link: https://www.youtube.com/watch?v=HXV3zeQKqGY

## Learning outcomes
Design a small relational schema; write correct joins and aggregations; explain grain and avoid duplicate-count errors; query SQL from Python/R.

## Project brief
Build a service-delivery analytics mart from the Chinook schema or an open multi-table equivalent. Answer five questions using SQL first, then call the queries from Python and R.

### Dataset and source
Chinook sample music-store database (SQLite); use the official sample database and its documentation.

Source: https://github.com/lerocha/chinook-database

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Inspect tables and keys. 2) Draw an ERD. 3) Write joins and grouped measures. 4) Add a window-function ranking. 5) Create a view. 6) Export result tables to both languages.

### Checkpoints
No unintended fan-out; row counts and totals explained; SQL queries are parameterised; schema and ERD are committed.

### Expected deliverables
schema.sql; analysis_queries.sql; ERD.png; Python/R database connection examples; query findings.

## Tools
SQLite or PostgreSQL; DuckDB; Python: sqlite3/SQLAlchemy; R: DBI/RSQLite/duckdb.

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
