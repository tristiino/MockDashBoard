from pydantic import BaseModel
from typing import List

class AppMeta(BaseModel):
    id: str
    name: str