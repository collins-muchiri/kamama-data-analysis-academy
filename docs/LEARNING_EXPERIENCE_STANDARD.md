# Learning Experience Standard

**Applies to:** Kamama Data Analysis Academy  
**Purpose:** Preserve the paired Python/R model while making each unit teachable, assessable and verifiable.

## Required learner sequence

1. **Orient:** read the unit purpose, prerequisites, effort estimate, data needs and expected deliverable.
2. **Frame:** identify the analytical question, population, unit of analysis, outcome and decision context.
3. **Understand:** learn the statistical or computational idea before focusing on language-specific syntax.
4. **Observe:** follow a worked example in a primary language with expected output and interpretation.
5. **Practice:** complete a guided task, an independent task and a cross-language replication.
6. **Verify:** run checks, compare Python/R results and explain any differences.
7. **Apply:** complete the unit project with a source register, cleaning decisions and limitations.
8. **Reflect and publish:** record progress, peer-review the work and retain a reproducible portfolio artifact.

## Paired-language teaching rule

Do not require beginners to learn two programming syntaxes at full depth at the same time. Learners may select a primary language for the guided first pass. The second language is used for deliberate replication and comparison. By the end of a unit, the learner should be able to explain the analytical method independently of either language.

## Unit acceptance checklist

Each unit should provide:
- Measurable learning outcomes, prerequisites and effort estimate.
- One shared problem statement and dataset/source specification.
- A concept explanation, assumptions and common failure modes.
- A worked Python example and a worked R example, or a clear staged path to them.
- A guided exercise and an independent assessment in both languages where appropriate.
- Expected outputs, tests or manual acceptance criteria.
- A project brief, deliverables, rubric and reflection questions.
- Data provenance, licensing, privacy and limitations.
- Further reading and optional video material with a text alternative.

## Assessment standard

Each unit should assess:
- Conceptual understanding and method selection.
- Correct Python or R implementation.
- Comparison and interpretation of the two implementations.
- Data quality, assumptions and uncertainty.
- Reproducibility, communication and responsible use.

A code output is not sufficient evidence without a defensible explanation.

## Validation levels

- **Static:** required paths, notebook JSON, Markdown links and Python syntax.
- **Parse:** every R starter parses in a supported R runtime.
- **Execution:** selected deterministic starter workflows run against small fixtures.
- **Reproducibility:** a fresh clone can rebuild an output using documented setup and sources.
- **Human review:** statistical interpretation, ethics, chart accessibility and research claims.

CI must describe precisely what it checks. Network retrieval of external datasets must not be mistaken for an offline execution pass.

## Accessibility

Use semantic Markdown, clear link labels, alt text, non-colour cues, chart descriptions and low-bandwidth text alternatives. State whether an activity requires internet, substantial memory or GPU. Video lessons are optional supplements; all assessed objectives must remain achievable from repository materials.

## Release gate

A release requires passing static and parse checks, reviewed assessment alignment, a clean reproduction path for the capstone, updated learner navigation and disclosed limitations.
