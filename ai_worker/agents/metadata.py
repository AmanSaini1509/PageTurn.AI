import json
from services.content_service import get_manuscript_content
from services.gemini_service import llm
from prompts.metadata_prompt import METADATA_PROMPT
from schemas.metadata_schema import MetadataSchema
from services.content_service import update_job

def metadata_agent(state):
    try:
        document = get_manuscript_content(state["content_document_id"])
        chapters = document["chapters"]

        sample_text = ""

        for chapter in chapters[:3]:
            sample_text += chapter["content"][:5000] + "\n\n"

        prompt = METADATA_PROMPT.format(content=sample_text)
        structured_llm = llm.with_structured_output(MetadataSchema)
        response = structured_llm.invoke(prompt)

        update_job(state["job_id"], {"current_step": "extracting"})
        return {
            "genre": response.genre,
            "themes": response.themes,
            "characters": response.characters,
            "summary": response.summary
        }
    
    except Exception as error:
        return {
            "error": str(error)
        }