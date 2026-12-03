# Week 16: Unsupervised Learning & Dimension Reduction

**Level:** Advanced  
**Estimated effort:** 10 hours  
**Complete both implementations:** Python and R

## Topics
Distance metrics; scaling; k-means; hierarchical clustering; density methods; PCA; embeddings; cluster validation; stability; interpretation and limitations.

## Free learning resources
[scikit-learn clustering](https://scikit-learn.org/stable/modules/clustering.html) · [FactoMineR](https://cran.r-project.org/package=FactoMineR) · [StatQuest video index](https://statquest.org/video-index/)

## Video lesson
**Principal Component Analysis (PCA) clearly explained (2015)** - StatQuest with Josh Starmer · ~21m

Explains variance, principal components, loadings and scree plots; use the linked updated step-by-step follow-up when implementing.

Link: https://www.youtube.com/watch?v=_UVHneBUBW0

## Learning outcomes
Apply scaling and dimension reduction appropriately; compare clustering approaches; assess stability and avoid naming clusters as natural truths.

## Project brief
Create and compare PCA plus two clustering approaches on penguin measurements. Interpret loadings and stability; test how standardisation changes results.

### Dataset and source
Palmer Penguins numeric measurements; optionally include a synthetic high-dimensional dataset to demonstrate the curse of dimensionality.

Source: https://allisonhorst.github.io/palmerpenguins/

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Define numeric features and missingness handling. 2) Standardise. 3) Fit PCA. 4) Select cluster number using multiple diagnostics. 5) Compare algorithms/stability. 6) Label clusters cautiously and show uncertainty.

### Checkpoints
Scaling choice justified; cluster labels are not treated as ground truth; stability and sensitivity are shown.

### Expected deliverables
PCA and clustering notebook; biplot; stability chart; interpretation memo.

## Tools
Python: scikit-learn, scipy; R: stats, cluster, factoextra, FactoMineR.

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
