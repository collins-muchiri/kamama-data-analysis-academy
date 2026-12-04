# Accessibility and Inclusive Learning

This guide sets the minimum accessibility standard for Academy content. It is a design checklist, not a claim of formal accessibility certification.

## Content and navigation
- Use one descriptive H1 title and nested headings in logical order.
- Use descriptive link text rather than "click here".
- Provide text equivalents for diagrams and meaningful alt text for informative images.
- Use tables only for tabular information; provide a linear reading order.
- Explain abbreviations and technical terms on first use.

## Data visualisation
- Do not encode meaning by colour alone.
- Use colour-safe palettes, labels, line styles, symbols or patterns.
- Include a text description of the main finding and the chart's units, source and denominator.
- Check legibility at normal zoom and in grayscale.

## Notebooks and practical work
- Keep essential instructions in Markdown cells, not only in images or spoken video.
- Include a script-based alternative to notebook interaction.
- Provide expected outputs and explain how to recover from common errors.
- Keep introductory examples small enough for CPU-only execution.
- Mark network, GPU and memory requirements before the activity.

## Video and connectivity
Videos are optional reinforcement. The written lesson and project instructions must cover all assessed learning outcomes. Where a creator provides captions or transcripts, link to them. Do not rehost third-party video content.

## Manual review checklist
- [ ] Keyboard-only navigation tested for web content.
- [ ] Heading order and link purpose reviewed.
- [ ] Informative images have text alternatives.
- [ ] Charts are understandable without colour.
- [ ] Notebook instructions are available as text.
- [ ] Low-bandwidth and offline alternatives are stated.
- [ ] Screen-reader review completed for interactive content, or its limitations are disclosed.

Record the reviewer, date, affected files and unresolved issues in a GitHub issue. Automated checks cannot certify usability for assistive-technology users.
