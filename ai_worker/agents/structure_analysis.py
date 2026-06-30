from services.content_service import get_manuscript_content
from services.gemini_service import llm
from prompts.structure_prompt import STRUCTURE_PROMPT
from schemas.structure_schema import StructureAnalysisSchema
from services.content_service import update_job

def structure_analysis_agent(state):
    try:
        document = get_manuscript_content(state["content_document_id"])
        chapters = document["chapters"]
        middle_index = len(chapters) // 2
        selected = chapters[:3] + chapters[middle_index:middle_index + 3] + chapters[-3:]

        chapter_text = ""
        for chapter in selected:
            chapter_text += f"""
TITLE:
{chapter['title']}

CONTENT:
{chapter['content'][:3000]}
"""
             
        structured_llm = llm.with_structured_output(StructureAnalysisSchema)
        response = structured_llm.invoke(
            STRUCTURE_PROMPT.format(
                genre=state["genre"],
                themes=", ".join(state["themes"]),
                summary=state["summary"],
                chapters=chapter_text
            ))
        update_job(state["job_id"], {"current_step": "structuring"})
        
        return {
            "structure_feedback": {
                "structure_score":response.structure_score,
                "pacing_score":response.pacing_score,
                "theme_consistency_score":response.theme_consistency_score,
                "strengths":response.strengths,
                "weaknesses":response.weaknesses,
                "weak_chapters":response.weak_chapters,
                "recommendations":response.recommendations
            }
        }
    
    except Exception as error:
        return {
            "error": str(error)
        }