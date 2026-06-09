# FlakeDoctor — Architecture

## Stack
- **Language**: Python (pytest ecosystem)
- **Rerun Engine**: pytest + pytest-rerunfailures patterns
- **Report Ingestion**: JUnit XML
- **Execution**: Docker containers
- **Interface**: GitHub Check / PR comment

## Data Flow
```
CI Failure (JUnit XML) → FlakeDoctor Engine
                              ↓
                    Rerun with varied conditions
                    (seed, order, timing, isolation)
                              ↓
                    Failure Clustering + Artifact Capture
                              ↓
                    Root-Cause Hypothesis
                              ↓
                    Fix Suggestion (optional patch)
                              ↓
                    GitHub Check + PR Comment
```

## MVP Scope (2.5–4 PM solo, 4.5–6 PM team of 3)
1. pytest rerun + reorder harness
2. JUnit XML parsing
3. Evidence report with cause taxonomy
4. GitHub Check output

## Risks & Mitigations
| Risk | Mitigation |
|------|------------|
| Overstate certainty | "Unknown" is a valid output, evidence-heavy reports |
| Compute sink | Cap rerun budgets, configurable limits |
| Framework lock-in | Adapter pattern: pytest first, then Jest, generic CLI |
