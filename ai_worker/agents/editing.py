from services.content_service import get_manuscript_content
from services.gemini_service import llm
from services.sample_service import get_representative_excerpts
from schemas.editing_schema import EditingAnalysisSchema
from prompts.editing_prompt import EDITING_PROMPT
from services.content_service import update_job

def editing_agent(state):
    try:
        document = get_manuscript_content(state["content_document_id"])
        chapters = document["chapters"]
        excerpts =get_representative_excerpts(chapters)
        structured_llm = llm.with_structured_output(EditingAnalysisSchema)
        result = structured_llm.invoke(
            EDITING_PROMPT.format(
                genre=state["genre"],
                summary=state["summary"],
                content=excerpts
            )
        )

        overall_score = (
            result.grammar_score + result.readability_score + result.style_score +
            result.tone_consistency_score
        ) / 4

        update_job(state["job_id"], {"current_step": "editing"})
        return {
            "editing_feedback": {
                "editing_score":round(overall_score,2),
                "grammar_score":result.grammar_score,
                "readability_score":result.readability_score,
                "style_score":result.style_score,
                "tone_consistency_score":result.tone_consistency_score,
                "strengths":result.strengths,
                "issues":result.issues,
                "recommendations":result.recommendations
            }
        }

    except Exception as error:

        return {
            "error":str(error)
        }