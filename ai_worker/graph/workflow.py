from langgraph.graph import StateGraph
from graph.state import GraphState
from agents.ingestion import ingestion_agent
from agents.metadata import metadata_agent
from agents.structure_analysis import structure_analysis_agent
from agents.editing import editing_agent
from agents.critic_agent import critic_agent
from services.content_service import update_job

def finalizer_agent(state):

    update_job(
        state["job_id"],
        {
            "currentStep": "completed"
        }
    )
    return {
        "workflow_status": "completed"
    }

builder = StateGraph(GraphState)

builder.add_node("ingestion", ingestion_agent)
builder.add_node("metadata", metadata_agent)
builder.add_node("structure_analysis", structure_analysis_agent)
builder.add_node("editing", editing_agent)
builder.add_node("critic", critic_agent)
builder.add_node("finalizer", finalizer_agent)

builder.add_edge("ingestion", "metadata")
builder.add_edge("metadata", "structure_analysis")
builder.add_edge("metadata", "editing")
builder.add_edge("structure_analysis","critic")
builder.add_edge("editing","critic")
builder.add_edge("critic", "finalizer")

builder.set_entry_point("ingestion")
builder.set_finish_point("finalizer")

graph = builder.compile()