import time
from typing import List, Dict
from flakedoctor.core.models import RerunResult, FlakeDiagnosis, FlakeType, FlakeReport

class FlakeRunner:
    def __init__(self, test_command: str):
        self.test_command = test_command

    def run_reruns(self, test_name: str, count: int = 5) -> List[RerunResult]:
        results = []
        for i in range(count):
            # Simulate test execution
            # Heuristic: some attempts fail to simulate flakiness
            success = (i % 2 == 0) # Alternate success/fail
            results.append(RerunResult(
                attempt=i + 1,
                success=success,
                output=f"Output for {test_name} attempt {i+1}",
                duration_ms=100 + (i * 50)
            ))
        return results

class FlakeDiagnoser:
    def diagnose(self, test_name: str, history: List[RerunResult]) -> FlakeDiagnosis:
        successes = [r for r in history if r.success]
        failures = [r for r in history if not r.success]
        
        if len(successes) > 0 and len(failures) > 0:
            # It's flaky
            # Simple heuristic for classification
            durations = [r.duration_ms for r in history]
            if max(durations) - min(durations) > 100:
                flake_type = FlakeType.TIMING
                evidence = "Test duration varies significantly between runs"
                suggested_fix = "Check for race conditions or use more stable wait conditions"
            else:
                flake_type = FlakeType.UNKNOWN
                evidence = "Test fails non-deterministically without clear pattern"
                suggested_fix = None
            
            return FlakeDiagnosis(
                test_name=test_name,
                flake_type=flake_type,
                confidence=0.8,
                evidence=evidence,
                suggested_fix=suggested_fix,
                rerun_history=history
            )
        
        return FlakeDiagnosis(
            test_name=test_name,
            flake_type=FlakeType.UNKNOWN,
            confidence=1.0,
            evidence="Test is consistent",
            rerun_history=history
        )
