from pydantic import BaseModel

class KpiSummaryDTO(BaseModel):
    total_tests: int
    executed: int
    passed: int
    failed: int
    blocked: int
    skipped: int
    flaky: int
    pass_rate: float
    avg_duration_sec: float
    last_run_at: str  # ISO-8601