from typing import TypedDict

class GraphState(TypedDict):
    job_id: str
    manuscript_id: str
    file_url: str

    content_document_id: str
    vector_collection: str

    genre: str
    summary: str
    themes: list[str]
    characters: list[str]
    
    editing_feedback: dict
    structure_feedback: dict

    critic_feedback: dict
    critic_score: float

    # cover_prompt: str
    # pricing_suggestion: dict
    # marketing_assets: dict
    workflow_status: str
    error: str