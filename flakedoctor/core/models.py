from enum import Enum
from typing import Optional, Dict, Any, List
from pydantic import BaseModel, Field
from datetime import datetime

class FlakeType(str, Enum):
    TIMING = "timing"
    ORDER_DEPENDENCE = "order_dependence"
    NETWORK = "network"
    SHARED_STATE = "shared_state"
    UNKNOWN = "unknown"

class RerunResult(BaseModel):
    attempt: int
    success: bool
    output: str
    duration_ms: int
    seed: Optional[int] = None
    env: Dict[str, str] = {}

class FlakeDiagnosis(BaseModel):
    test_name: str
    flake_type: FlakeType
    confidence: float
    evidence: str
    suggested_fix: Optional[str] = None
    rerun_history: List[RerunResult] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)

class FlakeReport(BaseModel):
    diagnoses: List[FlakeDiagnosis] = []
    total_reruns: int
    success_rate: float
