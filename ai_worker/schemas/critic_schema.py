from pydantic import BaseModel
from typing import List

class CriticVerification(BaseModel):
    claim: str
    verdict: str
    reason: str
    confidence: float

class CriticSchema(BaseModel):
    overall_score: float
    approved: bool
    executive_summary: str
    verified_findings: List[CriticVerification]
    rejected_findings: List[CriticVerification]
    priority_fixes: List[str]