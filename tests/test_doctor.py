import pytest
from flakedoctor.core.models import FlakeType, RerunResult
from flakedoctor.harness.runner import FlakeRunner, FlakeDiagnoser

def test_flake_runner_simulates_reruns():
    runner = FlakeRunner("pytest")
    results = runner.run_reruns("test_auth", count=3)
    assert len(results) == 3
    assert results[0].success == True
    assert results[1].success == False

def test_flake_diagnoser_timing():
    diagnoser = FlakeDiagnoser()
    history = [
        RerunResult(attempt=1, success=True, duration_ms=100, output=""),
        RerunResult(attempt=2, success=False, duration_ms=250, output="")
    ]
    diagnosis = diagnoser.diagnose("test_timing", history)
    assert diagnosis.flake_type == FlakeType.TIMING
    assert diagnosis.confidence == 0.8
    assert "duration" in diagnosis.evidence

def test_flake_diagnoser_consistent():
    diagnoser = FlakeDiagnoser()
    history = [
        RerunResult(attempt=1, success=True, duration_ms=100, output=""),
        RerunResult(attempt=2, success=True, duration_ms=105, output="")
    ]
    diagnosis = diagnoser.diagnose("test_stable", history)
    assert diagnosis.flake_type == FlakeType.UNKNOWN
    assert diagnosis.evidence == "Test is consistent"
