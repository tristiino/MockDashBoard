from pydantic import BaseModel, Field
from typing import Generic, List, Optional, TypeVar, Literal

T = TypeVar("T")

class Paginated(BaseModel, Generic[T]):
    items: List[T]
    page: int = 1
    per_page: int = 25
    total: int
    total_pages: int

class ErrorDetail(BaseModel):
    field: str
    issue: str

class ErrorResponse(BaseModel):
    code: Literal["VALIDATION_ERROR","NOT_FOUND","INTERNAL_ERROR"]
    message: str
    details: Optional[List[ErrorDetail]] = None
    trace_id: Optional[str] = None