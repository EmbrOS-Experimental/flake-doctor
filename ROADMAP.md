# FlakeDoctor — Roadmap

## Priority Score: 85/100
Impact: 4.0 | Novelty: 4.0 | Virality: 4.5

### Month 1: Rerun Engine
- [ ] pytest rerun + reorder harness
- [ ] JUnit XML ingestion
- [ ] Failure clustering

### Month 2: Diagnosis
- [ ] Root-cause taxonomy (5 categories)
- [ ] Evidence report with artifacts
- [ ] GitHub Check integration

### Month 3: Fix Suggestions
- [ ] Draft patch mode for common patterns
- [ ] Jest adapter
- [ ] Generic CLI adapter

## Effort
- Solo MVP: 2.5–4 PM
- Team of 3: 4.5–6 PM (~5–7 weeks elapsed)

## Demo Plan
1. Find a real flaky test in a popular repo
2. Run FlakeDoctor → get diagnosis
3. Apply suggested fix → test passes consistently
4. Post: "Found and fixed a hidden order dependency in 5 minutes"
