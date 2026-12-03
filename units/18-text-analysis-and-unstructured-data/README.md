# Week 18: Text Analysis & Unstructured Data

**Level:** Advanced  
**Estimated effort:** 11 hours  
**Complete both implementations:** Python and R

## Topics
Text acquisition and rights; tokenisation; normalisation; TF-IDF; n-grams; topic models; sentiment limitations; named-entity recognition; evaluation; privacy and de-identification; image/audio metadata overview.

## Free learning resources
[NLTK Book](https://www.nltk.org/book/) · [spaCy course](https://course.spacy.io/) · [quanteda](https://quanteda.io/) · [Hugging Face course](https://huggingface.co/learn)

## Video lesson
**Natural Language Processing with spaCy & Python - Course for Beginners** — freeCodeCamp.org (course by Dr. William Mattingly) · ~2h 40m

Covers spaCy pipelines, linguistic annotation, NER, word vectors, matching and custom components.

Link: https://www.youtube.com/watch?v=dIUTsFT2MeQ

## Learning outcomes
Create a transparent text-analysis workflow; distinguish exploratory text features from validated measurements; evaluate annotation and model error.

## Project brief
Analyse a small corpus of public-domain texts or public policy documents. Compare term-frequency and TF-IDF patterns, then run a simple classifier with held-out evaluation.

### Dataset and source
NLTK Gutenberg public-domain texts for foundational methods; alternatively use UCI SMS Spam Collection after reviewing its data-use terms and appropriate citation.

Source: https://www.nltk.org/book/ch02.html

**Licence check:** inspect the source page and its exact terms before downloading or sharing. The repository excludes raw data by default. Keep personal, health, beneficiary or other sensitive records out of this public course.

### Project steps
1) Record source and reuse rights. 2) Prepare text. 3) Build baseline features. 4) Fit a simple model. 5) Review false positives/negatives. 6) Write an ethics note on language, dialect, privacy and representativeness.

### Checkpoints
No private messages or personal records; train/test split is document-level; results do not claim to infer personal attributes or intent.

### Expected deliverables
text-analysis notebook; corpus manifest; evaluation report; ethical-use note.

## Tools
Python: nltk, spaCy, scikit-learn; R: quanteda, tidytext, text2vec.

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
