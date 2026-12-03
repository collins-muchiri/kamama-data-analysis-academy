# Contributing

Thank you for improving the course.

## Before opening an issue
- Search existing issues and unit briefs.
- State the unit, learning outcome and learner level affected.
- Provide a reproducible example where relevant.

## Pull request workflow
1. Fork the repository and create a branch such as `unit-07-join-audit`.
2. Make one coherent change per pull request.
3. Add or update the relevant Python and R examples where the topic is shared.
4. Keep examples runnable with documented dependencies.
5. Add tests or a manual validation checklist.
6. Run the checks locally, render affected Quarto pages and inspect the output.
7. Open a pull request describing the change, rationale and evidence.

## Standards
- Prefer official documentation and primary research sources.
- Use clear English, explain technical terms and state assumptions.
- Include a source and licence note for every dataset.
- Never commit private, identifiable, confidential or restricted data.
- Never commit credentials, API tokens, `.env`, Kaggle access files or personal access tokens.
- Do not copy video or textbook content into the repository; link to the original source.
- Use neutral, accessible charts and meaningful alt text.
- Python: PEP 8; use functions and type hints where helpful.
- R: tidyverse style or a consistent base-R style; use roxygen comments for package code.
- Make notebooks executable from top to bottom with a clean kernel.

## Review checklist
- [ ] Learning outcome is clear.
- [ ] Resource links are relevant and accessible without paid subscription.
- [ ] Dataset licence and attribution are documented.
- [ ] Python and R implementations are both addressed.
- [ ] Tests/checkpoints are supplied.
- [ ] No secrets or sensitive data are present.
