from pydantic import BaseModel
from typing import List, Optional, Literal

RunStatus = Literal["PASSED","FAILED","BLOCKED","PARTIAL","RUNNING"]

class TestRunDTO(BaseModel):
    id: str
    app_id: str
    suite: str
    status: RunStatus
    executed: int
    passed: int
    failed: int
    blocked: int
    flaky: int
    duration_sec: int
    env: str
    browser: str
    version: str
    started_at: str
    ended_at: Optional[str] = None

class Artifact(BaseModel):
    type: str
    url: str

class ByStatus(BaseModel):
    status: str
    count: int

class TopFailure(BaseModel):
    test_id: str
    name: str
    failures: int

class RunDetailDTO(TestRunDTO):
    by: str
    artifacts: List[Artifact]
    by_status: List[ByStatus]
    top_failures: List[TopFailure]

class RunResultDTO(BaseModel):
    test_id: str
    name: str
    status: Literal["PASSED","FAILED","BLOCKED","FLAKY"]
    duration_sec: float
    retries: int
    error_message: Optional[str] = None
    screenshots: list[str]
    logs_url: Optional[str] = None