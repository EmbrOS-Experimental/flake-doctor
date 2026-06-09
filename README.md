<div align="center">

# 🩺 FlakeDoctor

**Automated Diagnosis and Repair for Flaky Tests**

[![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.10%2B-brightgreen.svg)](https://python.org)
[![Tests](https://img.shields.io/badge/tests-flaky--free-brightgreen.svg)](https://flakedoctor.io)

*Stop rerunning your CI. Start fixing your tests.*

[Features](#features) • [Quick Start](#quick-start) • [Diagnosis Engine](#diagnosis-engine) • [Fix Suggestions](#fix-suggestions) • [CI Integration](#ci-integration)

</div>

---

## The Problem

Flaky tests are the silent killer of developer productivity.
- You spend hours waiting for a "lucky" green CI run.
- You lose trust in your test suite.
- You merge bugs because "that test always fails, just ignore it".

Current tools focus on **masking** flakiness (rerun 3 times). FlakeDoctor focuses on **diagnosing and repairing** it.

## The Solution

FlakeDoctor is a **CI companion** that automatically detects when a test is flaky, reproduces it under controlled conditions, classifies the root cause (timing, order, shared state), and **drafts a deterministic fix**.

```bash
# Analyze a failing test
flakedoctor analyze --test tests/test_auth.py::test_race_condition

# Output:
# [FLAKY] Confidence: 95%
# [TYPE]   Timing Sensitivity
# [EVIDENCE] Test duration varies by 150ms between success and failure.
# [FIX]    Suggested fix: Replace 'time.sleep(1)' with 'wait_for_condition()'
# [DRAFT]  Patch generated: flakedoctor_fix.patch
```

## Features

| Feature | Description |
|---------|-------------|
| 🔬 **Automated Reproduction** | Reruns tests under varied seeds, orderings, and timing conditions |
| 🏷️ **Root-Cause Taxonomy** | Classifies flakiness: Timing, Order, Network, or Shared State |
| 🛠️ **Fix Suggestions** | Generates draft patches to make tests deterministic |
| 📊 **Failure Clustering** | Groups similar failures together to find the true root cause |
| 🤖 **GitHub Checks** | Report flakiness directly in your PR with evidence-based diagnosis |
| 🔌 **Pytest Integration** | Pluggable support for your existing test runner |

## Quick Start

### 1. Install

```bash
pip install flake-doctor
```

### 2. Analyze a Test

```bash
flakedoctor analyze --test path/to/test.py
```

### 3. CI Workflow

Integrate FlakeDoctor into your GitHub Actions to catch flakiness before it hits `main`:

```yaml
steps:
  - uses: actions/checkout@v4
  - run: pytest || flakedoctor analyze --last-failed
```

## Diagnosis Engine

FlakeDoctor doesn't just rerun tests. It uses a **multi-dimensional stress test** to find the breaking point:
- **Seed Variation**: Checks if random seeds affect the outcome.
- **Order Shuffling**: Detects hidden dependencies between tests.
- **Timing Jitter**: Injects small delays to surface race conditions.
- **Resource Constraints**: Runs tests under low CPU/Memory to find timing bugs.

## Fix Suggestions

For common flaky patterns (like `time.sleep` or race conditions), FlakeDoctor can generate a **draft patch**. You can review the fix and apply it with one command:

```bash
flakedoctor fix --apply <diagnosis-id>
```

## Failure Clustering

If you have 100 failing tests, FlakeDoctor clusters them by stack trace and output similarity. Often, 100 failures are caused by just **one** flaky setup step.

## Built By

FlakeDoctor is part of the [EmbrOS](https://embros.xyz) toolkit for AI developers.

---

<div align="center">

**Treat the disease, not the symptom. ⭐**

[🌐 embros.xyz](https://embros.xyz)

</div>

---

🐦 Follow on X: [@probert_mihai](https://x.com/probert_mihai)
