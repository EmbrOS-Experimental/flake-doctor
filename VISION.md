# FlakeDoctor — Vision

## Elevator Pitch
A **CI companion** that reproduces flaky tests, classifies likely causes, and drafts deterministic fixes.

## The Problem
Current tools help teams **mask** flakiness (rerun, reorder). Research shows flaky tests interfere with QA. The gap: a developer-friendly workflow that turns reruns into **evidence-based diagnosis and repair**, not just another rerun wrapper.

## User Stories
1. Red CI job triggers FlakeDoctor
2. Reruns test under varied seeds, orderings, timing conditions
3. Captures artifacts, clusters failures, reports root-cause hypothesis
4. Developer gets fix suggestion, not "please rerun CI"

## Core Features
- Rerun harness (varied seeds, orderings, timing)
- Failure clustering and artifact capture
- Root-cause hypothesis taxonomy:
  - Timing sensitivity
  - Order dependence
  - Network dependence
  - Hidden shared state
  - Unknown
- Fix suggestion mode (draft patch)
- GitHub Check / PR comment integration
- Adapters: pytest, pytest-rerunfailures, Jest, generic CLI

## What Makes It Different
- **Evidence-based diagnosis**: not just "test failed again"
- **Root-cause classification**: structured taxonomy
- **Fix suggestions**: draft patches, not just reports
- **Rerun budget controls**: won't become a compute sink

## Virality Hooks
- "Red CI wasn't your code — it was a hidden order dependency"
- "FlakeDoctor found a race condition in 4 minutes"
- Before/after: test pass rate improvement

## License
Apache-2.0

## Monetization
Hosted analytics, flaky-budget reporting, enterprise CI integrations, team dashboards tracking economic cost of flakiness
