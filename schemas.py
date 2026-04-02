from pydantic import BaseModel, Field
from typing import List

class CDRRequest(BaseModel):
    msisdn: List[str] = Field(..., example=["8801XXXXXXXXX"])
    start_date: str
    end_date: str

class CDRResponse(BaseModel):
    status: str
    count: int
    data: list