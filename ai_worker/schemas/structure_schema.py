from pydantic import BaseModel
from typing import List

class StructureFinding(BaseModel):
    claim: str
    evidence: str
    chapter_indexes: List[int]
    confidence: float

class StructureAnalysisSchema(BaseModel):
    pacing_score: float
    structure_score: float
    theme_consistency_score: float
    strengths: List[StructureFinding]
    weaknesses: List[StructureFinding]
    weak_chapters: List[str]
    recommendations: List[str]