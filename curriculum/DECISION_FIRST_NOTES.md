# Decision-first one-page notes: Kamama Data Analysis Academy

**Scope:** 24 weekly units, with paired Python and R practice. Each unit is designed as a printable one-page note with a plain-language main lane and a collapsible formalism lane.

**How to use each note:** inspect the artefact first, decide what it can support, read the explanation, then attempt the evidence task. The main lane should be understandable without the formalism panel. The formalism panel is optional extension, not a prerequisite for the core project.

**Source discipline:** artefacts in these notes come from the course's named datasets, unit briefs and published references. Where a dataset is synthetic or illustrative, it is labelled. No uncomputed result is presented as a finding.

## Unit 01: Analytical thinking, ethics and data lifecycle

**After this note, you can turn a broad question into a decision-ready analysis charter.**

### Start with the artefact

The Week 01 project asks whether electricity access and urban growth move together. Start with the World Bank indicator metadata, the country-year table and the source register. Write down the decision, unit (country-year), time window and indicator definition before loading data.

### Main lane: plain language

A chart of two country-level indicators describes countries, not individual households. Keep the unit of analysis visible from the question through the conclusion.

**Common wrong intuition:** Two national indicators moving together do not prove that one caused the other. Do not turn an ecological association into a claim about people.

**Produce:** analysis charter, source register and a limitations note.

<details>
<summary>Optional formalism lane</summary>

For observations i in population P, define outcome Y_i, exposure X_i, time window t and target estimand before choosing an estimator. A source register records provenance, retrieval date, licence and transformations.

</details>

---

## Unit 02: Python and R language foundations

**After this note, you can reproduce one country profile in both languages and explain any difference.**

### Start with the artefact

Use the course's Gapminder country-year dataset. Filter one country and a bounded year range, then produce the same population and life-expectancy table in pandas and dplyr. Compare row counts, missing values and units before comparing the printed numbers.

### Main lane: plain language

Python and R are two ways to express the same analytical decision. Matching output is a test of your reasoning, not a contest between languages.

**Common wrong intuition:** Same-looking code does not guarantee the same data: factor levels, missing-value defaults and date parsing can differ.

**Produce:** paired Python/R scripts, parity table and short explanation.

<details>
<summary>Optional formalism lane</summary>

A vectorised transformation f(X) should preserve the intended row grain. Define invariants such as row count, key uniqueness and NA policy, then test them in both implementations.

</details>

---

## Unit 03: Programming logic, functions and project structure

**After this note, you can turn repeated cleaning steps into a tested reusable function.**

### Start with the artefact

Start with the Week 03 data-quality report requirement: row count, column types, missingness, duplicates and numeric ranges. Use the Palmer Penguins dataset already referenced in the unit. Compare the report for an empty table and a normal table before generalising the function.

### Main lane: plain language

A useful function has one clear job, a stated input contract and an output someone else can check.

**Common wrong intuition:** A function that runs once is not necessarily reusable; the important test is how it behaves on empty, malformed and missing data.

**Produce:** tested quality_report function and tests.

<details>
<summary>Optional formalism lane</summary>

Model a function as f: X -> R with preconditions, postconditions and explicit failure states. Unit tests should cover boundary cases as well as the happy path.

</details>

---

## Unit 04: Spreadsheets, files, Git and reproducible projects

**After this note, you can rebuild an analysis from a clean checkout without relying on your desktop state.**

### Start with the artefact

Start with a committed project that contains a source register, data dictionary, script, output and README. Trace one file from its source to the final result, then inspect the Git diff to identify what changed.

### Main lane: plain language

A reproducible project lets another person rerun the work and understand which inputs produced the result.

**Common wrong intuition:** A file on your laptop is not a data source that the next analyst can reproduce.

**Produce:** clean-run log, project tree and reviewable Git commit.

<details>
<summary>Optional formalism lane</summary>

Treat the project as a directed acyclic workflow of versioned inputs and transformations. Record code revision, environment, data provenance and deterministic output paths.

</details>

---

## Unit 05: SQL, relational data and database design

**After this note, you can write a join that preserves the intended customer and invoice grain.**

### Start with the artefact

Use the Chinook SQLite schema. The query below produces country-level invoice revenue from the actual `Customer`, `Invoice` and `InvoiceLine` tables:

```sql
SELECT c.Country,
       COUNT(DISTINCT i.InvoiceId) AS invoices,
       SUM(il.UnitPrice * il.Quantity) AS revenue
FROM Customer c
JOIN Invoice i ON i.CustomerId = c.CustomerId
JOIN InvoiceLine il ON il.InvoiceId = i.InvoiceId
GROUP BY c.Country
ORDER BY revenue DESC;
```
Inspect the keys and compare row counts before and after each join.

### Main lane: plain language

The result is at country grain. Joining invoice lines multiplies an invoice into its component lines, so count distinct invoices while summing line amounts.

**Common wrong intuition:** A join that returns more rows is not automatically wrong; a join that silently changes the grain is.

**Produce:** SQL file, ERD, grain declaration and reconciliation tests.

<details>
<summary>Optional formalism lane</summary>

For relation R at grain K, a join with S preserves one row per K only when the join cardinality is constrained accordingly. Validate key uniqueness and aggregation semantics before interpreting totals.

</details>

---

## Unit 06: Data quality, cleaning and validation

**After this note, you can create a cleaning log that distinguishes a correction from an assumption.**

### Start with the artefact

Start with a field export containing a submission ID, date, county and numeric amount. Run the unit's duplicate, missingness and range checks before changing values. Record each transformation and retain the raw input unchanged.

### Main lane: plain language

Cleaning is a set of documented decisions. A blank, a zero and a malformed value mean different things and should not be collapsed.

**Common wrong intuition:** Deleting every row with any missing value is not a neutral cleaning rule.

**Produce:** raw-to-clean pipeline, DQA table and cleaning log.

<details>
<summary>Optional formalism lane</summary>

Let D_raw be immutable. Define a deterministic transform T and record each rule r_j; preserve an audit table containing rows affected, reason and validation result.

</details>

---

## Unit 07: Data wrangling, joins and tidy data

**After this note, you can combine tables without duplicating or losing the entities you intend to analyse.**

### Start with the artefact

Start from a country-year outcome table and a country metadata table. Declare the join key, check key uniqueness on the metadata side and inspect unmatched keys before calculating summaries.

### Main lane: plain language

A tidy table has one row per observational unit and one column per variable. A successful join must preserve or intentionally change that unit.

**Common wrong intuition:** A left join that increases row count is not just a formatting change; it can multiply outcomes.

**Produce:** joined analysis table, unmatched-key report and row-count reconciliation.

<details>
<summary>Optional formalism lane</summary>

For a many-to-one join R ⋈ S, require key uniqueness in S and verify |R ⋈ S| = |R| unless unmatched-key handling is explicitly defined.

</details>

---

## Unit 08: Exploratory data analysis and descriptive statistics

**After this note, you can decide what to inspect before fitting a model.**

### Start with the artefact

Start with the course's Gapminder country-year data. Build a table of missingness, range, quantiles and counts by year, then draw distributions rather than starting with a predictive algorithm.

### Main lane: plain language

EDA asks whether the data are plausible, how observations differ and which patterns deserve further investigation.

**Common wrong intuition:** A mean does not describe a skewed distribution, and a correlation does not identify a mechanism.

**Produce:** EDA report with diagnostics and a question list.

<details>
<summary>Optional formalism lane</summary>

Use robust summaries alongside moments: median and IQR, mean and standard deviation, plus stratified summaries where the data-generating process differs by group.

</details>

---

## Unit 09: Data visualisation, storytelling and dashboards

**After this note, you can choose a chart that makes a decision-relevant comparison clear.**

### Start with the artefact

Use the energy/CO2 indicator series from Our World in Data. A line chart should show change over ordered years; a scatter plot should show the relationship between two measured quantities. Add units, source and a title stating the finding only after checking the plot.

### Main lane: plain language

The chart form follows the question. The title should say what the evidence shows, not merely repeat the variable names.

**Common wrong intuition:** A dramatic axis or dual-axis chart can make a small movement look decisive.

**Produce:** accessible chart, caption and dashboard decision brief.

<details>
<summary>Optional formalism lane</summary>

For a plotted mapping x -> position and y -> position, label units, scale and aggregation. For group comparisons, show sample size and uncertainty when the decision depends on precision.

</details>

---

## Unit 10: Probability, sampling and distributions

**After this note, you can explain who could enter a sample and what uncertainty the estimate carries.**

### Start with the artefact

Start with the sampling frame for a household survey. Inspect which households are listed, which strata are represented and which are unreachable. Produce a sample allocation table before calculating a sample size.

### Main lane: plain language

A sample represents the frame from which it was drawn, not every person a programme would like to reach.

**Common wrong intuition:** A large sample cannot repair systematic exclusion from the sampling frame.

**Produce:** sampling protocol, frame coverage table and precision assumptions.

<details>
<summary>Optional formalism lane</summary>

For a proportion under simple random sampling, approximate SE(p_hat)=sqrt(p_hat(1-p_hat)/n); adjust for design effects, finite population and nonresponse where justified.

</details>

---

## Unit 11: Statistical inference, tests and intervals

**After this note, you can report an estimate with uncertainty instead of treating a p-value as a verdict.**

### Start with the artefact

Start with a group comparison from a defined population and outcome. Show the estimate, confidence interval, sample sizes and missing-data rule before reporting the test result.

### Main lane: plain language

The interval shows a range of estimates compatible with the model and data assumptions. The p-value is not the probability that the hypothesis is true.

**Common wrong intuition:** A result is not important merely because p is below 0.05, and a non-significant result is not proof of no effect.

**Produce:** analysis table and uncertainty-aware interpretation.

<details>
<summary>Optional formalism lane</summary>

For an estimate theta_hat with standard error SE, a large-sample 95% interval is theta_hat ± 1.96 SE when the approximation is appropriate; state the sampling and model assumptions.

</details>

---

## Unit 12: Regression modelling and diagnostics

**After this note, you can interpret a coefficient only after checking model form and residual behaviour.**

### Start with the artefact

Start with a fitted model report containing coefficients, standard errors, residual plot and the data range. Recreate the output in `statsmodels` and `lm`, then explain the meaning of one coefficient in the unit used by the predictor.

### Main lane: plain language

Regression describes a conditional relationship under the model. Diagnostics tell you where the model is a poor description of the data.

**Common wrong intuition:** A good R-squared does not mean the model is unbiased, causal or safe to extrapolate.

**Produce:** model summary, residual diagnostics and bounded interpretation.

<details>
<summary>Optional formalism lane</summary>

For y_i = beta_0 + beta_1 x_i + epsilon_i, interpret beta_1 conditional on included covariates, functional form, sampling design and error assumptions.

</details>

---

## Unit 13: Survey methods, experimental design and power

**After this note, you can choose a design that can answer the question within the field constraints.**

### Start with the artefact

Start with the decision question, eligible population, intervention assignment and outcome measurement schedule. Draw the unit of assignment and unit of analysis before calculating a sample size.

### Main lane: plain language

Randomisation, clustering, nonresponse and spillovers affect what a survey or experiment can identify.

**Common wrong intuition:** Power is not a guarantee that a study will find an effect; it is a calculation under chosen assumptions.

**Produce:** design protocol with assumptions, allocation and power inputs.

<details>
<summary>Optional formalism lane</summary>

For two independent means, a rough per-arm n depends on sigma^2, target effect delta, alpha and power. Cluster designs inflate variance by the design effect 1+(m-1)rho.

</details>

---

## Unit 14: Missing data, measurement error and sensitivity

**After this note, you can show how an analytical conclusion changes under plausible missing-data assumptions.**

### Start with the artefact

Start with a missingness table by variable, group and collection round. Compare observed cases, likely skip logic and invalid values; record what is unknown before selecting a remedy.

### Main lane: plain language

Missingness is about why a value is absent. A blank can be a legitimate skip, nonresponse or a system failure.

**Common wrong intuition:** Replacing every missing value with zero creates data that were never observed.

**Produce:** missingness report and sensitivity appendix.

<details>
<summary>Optional formalism lane</summary>

Distinguish MCAR, MAR and MNAR as assumptions about missingness mechanisms. Compare complete-case estimates with justified multiple imputation or sensitivity scenarios.

</details>

---

## Unit 15: Supervised machine learning

**After this note, you can choose a model by its decision cost and performance on unseen cases.**

### Start with the artefact

Start with the project target, a labelled dataset and a simple baseline. Inspect the target definition and the point in time when each predictor would be available, then split before preprocessing.

### Main lane: plain language

A classifier is a decision aid whose errors have different costs. Compare it with a baseline and with the operational rule it may replace.

**Common wrong intuition:** A high training score is evidence of fit to training data, not generalisation.

**Produce:** baseline comparison, leakage review and evaluation report.

<details>
<summary>Optional formalism lane</summary>

Estimate expected loss L = sum_i C(y_i, y_hat_i) and evaluate on held-out observations drawn under a design that reflects deployment.

</details>

---

## Unit 16: Unsupervised learning and dimension reduction

**After this note, you can decide whether a discovered group is stable and useful.**

### Start with the artefact

Start with a cluster profile table showing feature ranges, cluster sizes and missingness. Compare the segmentation with a domain question before assigning a label such as 'high risk'.

### Main lane: plain language

An algorithm finds structure under chosen features and distance rules; people decide whether that structure is meaningful.

**Common wrong intuition:** A cluster label is not a natural type or a validated decision category.

**Produce:** cluster profile, stability check and cautious interpretation.

<details>
<summary>Optional formalism lane</summary>

K-means minimises within-cluster sum of squares sum_k sum_{i in C_k} ||x_i-mu_k||^2 and depends on scaling, initialisation and chosen k.

</details>

---

## Unit 17: Time-series analysis and forecasting

**After this note, you can evaluate a forecast using a time-aware holdout and a useful baseline.**

### Start with the artefact

Start with an ordered series and a forecast report. Plot the series, identify seasonality and breaks, and compare the model with a naive or seasonal-naive forecast on later dates.

### Main lane: plain language

Forecasts are judged on future periods, not random rows sampled from the past.

**Common wrong intuition:** Randomly shuffling time-series rows can leak future information into training.

**Produce:** forecast plot, rolling-origin errors and operating limits.

<details>
<summary>Optional formalism lane</summary>

Use rolling-origin evaluation: fit through time t, forecast t+h and compare with the observed value; summarise error by horizon and period.

</details>

---

## Unit 18: Text analysis and unstructured data

**After this note, you can turn a text collection into a traceable analytical corpus.**

### Start with the artefact

Start with a document register: source, date, language, consent or licence, cleaning steps and document ID. Inspect a sample before tokenising or classifying it.

### Main lane: plain language

Text analysis depends on what was collected, whose language is represented and how the text was prepared.

**Common wrong intuition:** A sentiment score is not a direct measurement of a person's true attitude.

**Produce:** document register, coding protocol and validated text output.

<details>
<summary>Optional formalism lane</summary>

A document-term matrix X has rows as documents and columns as terms; preprocessing and vocabulary selection define the feature space and must be reported.

</details>

---

## Unit 19: Geospatial and spatial statistics

**After this note, you can check coordinate quality and spatial scale before mapping an indicator.**

### Start with the artefact

Start with a map layer and a data table keyed to the same geography. Verify coordinate reference systems, geometry validity, join coverage and whether the result reveals sensitive locations.

### Main lane: plain language

A map is an analysis of geography as well as data. The boundary and scale can change the pattern you see.

**Common wrong intuition:** Points plotted on a map are not automatically representative of the surrounding population.

**Produce:** reproducible map, CRS note and spatial limitations.

<details>
<summary>Optional formalism lane</summary>

Spatial operations require a defined CRS; distances and areas should use an appropriate projected coordinate system. Account for spatial dependence when standard errors assume independence.

</details>

---

## Unit 20: Causal inference and programme evaluation

**After this note, you can write a causal conclusion that is no stronger than the design.**

### Start with the artefact

Start with the evaluation question, treatment, comparison group, outcome, time window and causal diagram. Compare before-after change with a design that has a defensible counterfactual.

### Main lane: plain language

The counterfactual is what would have happened to the treated group without treatment. No single regression command creates it.

**Common wrong intuition:** A difference after a programme is not automatically a programme effect.

**Produce:** DAG, estimand statement, diagnostics and bounded claim.

<details>
<summary>Optional formalism lane</summary>

Define an estimand such as ATT=E[Y(1)-Y(0)|D=1]. State identification assumptions, overlap, interference and sensitivity to unmeasured confounding.

</details>

---

## Unit 21: Advanced models: GLM, multilevel and survival

**After this note, you can match the outcome scale and data structure to the model.**

### Start with the artefact

Start with an outcome dictionary: binary, count, continuous or time-to-event; identify clustering by site, team or household and whether follow-up ends before an event.

### Main lane: plain language

A model should match how the outcome is recorded and how observations are related.

**Common wrong intuition:** Do not use ordinary linear regression for every kind of outcome just because it runs.

**Produce:** model choice memo, diagnostics and scale-aware interpretation.

<details>
<summary>Optional formalism lane</summary>

For binary outcomes use an appropriate link such as logit(p)=X beta; for clustered observations use random effects or robust inference suited to the design; for survival data define time origin and censoring.

</details>

---

## Unit 22: Bayesian inference and computational statistics

**After this note, you can explain how prior assumptions and data combine in a posterior.**

### Start with the artefact

Start with a prior predictive plot and the observed data summary. Ask whether the prior predicts plausible outcomes before seeing the observations.

### Main lane: plain language

Bayesian updating combines prior information with the likelihood. The posterior still depends on the model and the assumptions.

**Common wrong intuition:** A prior is not a subjective substitute for checking model fit.

**Produce:** prior predictive check, posterior summary and sensitivity note.

<details>
<summary>Optional formalism lane</summary>

p(theta|y) proportional to p(y|theta)p(theta). Report prior, likelihood, posterior summaries, posterior predictive checks and sensitivity to reasonable prior alternatives.

</details>

---

## Unit 23: Reproducible research, data engineering and CI/CD

**After this note, you can make the analysis run from a clean environment with testable inputs and outputs.**

### Start with the artefact

Start with a repository commit, environment lock file, data provenance record and a CI result. Rerun the analysis from a clean checkout and compare expected artifacts.

### Main lane: plain language

Reproducibility is a property of the complete workflow, not a claim made because code is on GitHub.

**Common wrong intuition:** A script that only runs in the author's working directory is not portable.

**Produce:** clean-run instructions, workflow tests and artifact manifest.

<details>
<summary>Optional formalism lane</summary>

Represent the pipeline as a DAG of versioned inputs and transformations; use tests for schemas, key uniqueness, output invariants and environment dependencies.

</details>

---

## Unit 24: Doctoral capstone: research publication and defence

**After this note, you can defend a complete research product with traceable evidence and limits.**

### Start with the artefact

Start with the submitted manuscript, analysis plan, data/code archive, key table and reviewer-style questions. Trace each headline statement to a result and each result to a reproducible code path.

### Main lane: plain language

A capstone is a connected argument: question, design, evidence, analysis, limitations and contribution.

**Common wrong intuition:** A sophisticated method cannot compensate for a weak research question or untraceable evidence.

**Produce:** reproducible manuscript, repository and defence deck.

<details>
<summary>Optional formalism lane</summary>

Align estimand, design, estimator and inference; document deviations from the preregistered plan and distinguish confirmatory from exploratory claims.

</details>

---

## Cohort feedback and revision loop

No learner-question register was identified in the current repository snapshot. This release therefore does not claim that any question has already been asked twice.

After each cohort, facilitators should capture de-identified questions with the module, date, cohort, learner level, number of distinct learners asking, the misconception behind the question, and the note section changed. When the same conceptual question is raised by at least two learners in one cohort, add it to the next note revision as a FAQ or misconception check. Keep individual learner names, emails, grades and other personal data out of the public log.

Revision rule:
1. Capture the question in the learner's own words without identifying details.
2. Group equivalent questions by concept, not wording.
3. Count distinct learners, not repeated mentions by one learner.
4. At count 2 or more, add a short answer and a worked decision example to the next note revision.
5. Record the edit, date and course version.

This is an instructional feedback mechanism. It is not a record of beneficiary or research participant feedback.

