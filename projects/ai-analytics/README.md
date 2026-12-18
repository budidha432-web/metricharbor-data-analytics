# AI-Assisted Analytics | Responsible Use Cases

## Objective
Explore how AI can accelerate analytics workflows while keeping business definitions, validation and accountability with the analyst.

## Use cases
- Natural-language explanation of SQL and query errors.
- Drafting data dictionaries, test cases and documentation.
- Suggesting anomaly candidates for human review.
- Summarizing dashboard trends with links to underlying metrics.
- Generating first-draft SQL that is reviewed and tested before use.

## Guardrails
- Never send confidential, personal or regulated data to an unapproved model.
- Treat generated SQL and explanations as untrusted drafts.
- Validate calculations against source data and signed-off KPI definitions.
- Cite the data/time window and distinguish correlation from causation.
- Keep a human accountable for decisions and production changes.
- Do not fabricate findings when evidence is missing.

## Evaluation
Measure correctness, reproducibility, coverage, latency and analyst review effort. Test against known-answer examples and edge cases before operational use.
