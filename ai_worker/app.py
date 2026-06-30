from fastapi import FastAPI
from graph.workflow import graph

app = FastAPI()
@app.get("/")
async def starter_page():
    return {"message": "Green"}

@app.post("/analyze")
async def analyze(payload: dict):
    result = graph.invoke({
        "job_id": payload["job_id"],
        "manuscript_id": payload["manuscript_id"],
        "file_url": payload["file_url"],

        "content_document_id": "",
        "vector_collection": "",

        "genre": "",
        "summary": "",
        "themes": [],
        "characters": [],

        "editing_feedback": [],
        "structure_feedback": [],

        "critic_score": 0,

        "cover_prompt": "",

        "pricing_suggestion": {},

        "marketing_assets": {},

        "workflow_status": "",

        "error": ""

    })

    return {
        "status": "success",
        "result": result
    }