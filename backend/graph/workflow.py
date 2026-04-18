from langgraph.graph import StateGraph

from backend.graph.state import GraphState

from backend.agents.validation_agent import validation_agent
from backend.agents.document_processor import document_processor
from backend.agents.confidence_scorer import confidence_scorer
from backend.agents.summary_agent import summary_agent


def build_workflow():
    graph = StateGraph(GraphState)

    graph.add_node("validate", validation_agent)
    graph.add_node("process", document_processor)
    graph.add_node("score", confidence_scorer)
    graph.add_node("summary", summary_agent)

    graph.set_entry_point("validate")

    graph.add_edge("validate", "process")
    graph.add_edge("process", "score")
    graph.add_edge("score", "summary")

    return graph.compile()