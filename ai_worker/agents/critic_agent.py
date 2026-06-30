from services.content_service import get_manuscript_content
from services.gemini_service import llm
from schemas.critic_schema import CriticSchema
from prompts.critic_prompt import CRITIC_PROMPT
from services.critic_context_service import get_critic_context
from services.content_service import update_job

def critic_agent(state):
    try:
        document = get_manuscript_content(state["content_document_id"])
        chapters = document["chapters"]
        manuscript_context = get_critic_context(chapters)
        structured_llm = llm.with_structured_output(CriticSchema)

        result = structured_llm.invoke(
            CRITIC_PROMPT.format(
                manuscript_context=manuscript_context,
                structure_analysis=state["structure_feedback"],
                editing_analysis=state["editing_feedback"]
            )
        )

        update_job(state["job_id"], {"current_step": "evaluating"})       
        return {
            "critic_score":result.overall_score,
            "critic_feedback": {
                "approved":result.approved,
                "executive_summary":result.executive_summary,
                "verified_findings": [
                    finding.model_dump()

                    for finding in
                    result.verified_findings
                ],
                "rejected_findings": [
                    finding.model_dump()

                    for finding in
                    result.rejected_findings
                ],
                "priority_fixes":result.priority_fixes
            }
        }

    except Exception as error:
        return {
            "workflow_status":"failed",
            "error":str(error)
        }