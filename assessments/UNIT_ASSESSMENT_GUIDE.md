# Unit Assessment Standard

This guide supplements the shared rubric and quiz bank. It ensures that a unit assessment checks what a learner can explain and do, not only whether they remember terminology.

## Minimum evidence for every unit

1. **Knowledge:** a short question set tied to that unit's learning outcomes.
2. **Practical implementation:** an independent Python or R task with an expected result.
3. **Replication:** a second-language implementation or a written explanation of why the activity is intentionally language-specific.
4. **Interpretation:** a concise finding with assumptions and limitations.
5. **Reproducibility:** source, dependencies, seed (where relevant) and clean-run steps.

## Suggested scoring

| Criterion | Weight |
|---|---:|
| Method and conceptual reasoning | 20% |
| Implementation correctness | 25% |
| Python/R consistency or justified differences | 15% |
| Data quality, assumptions and validation | 15% |
| Interpretation and communication | 15% |
| Reproducibility and governance | 10% |

Apply the existing course assessment rubric where its criterion definitions are more specific. This guide is a common minimum, not a replacement for advanced-unit criteria.

## Feedback rules

- Identify the outcome that has or has not been demonstrated.
- Explain why a wrong answer is wrong.
- Distinguish conceptual misunderstanding, language syntax, data issue and environment issue.
- Give one concrete next practice step.
- Do not award full credit for code that runs but produces an unsupported or misinterpreted conclusion.

## Practical design examples

- SQL: include duplicate keys and require the learner to demonstrate join cardinality.
- Inference: require an assumption check and an interpretation of uncertainty.
- Machine learning: test leakage, baseline comparison and held-out evaluation.
- Geospatial: require coordinate reference system validation and a text description of map limitations.
- Causal inference: require an estimand, identification assumptions and a sensitivity discussion.
- Capstone: require a clean rerun, data provenance and peer-review response.
