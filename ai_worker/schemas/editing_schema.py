from pydantic import BaseModel
from typing import List

class EditingFinding(BaseModel):
    claim: str
    evidence: str
    chapter_indexes: List[int]
    confidence: float

class EditingAnalysisSchema(BaseModel):
    grammar_score: float
    readability_score: float
    style_score: float
    tone_consistency_score: float
    strengths: List[EditingFinding]
    issues: List[EditingFinding]
    recommendations: List[str]
