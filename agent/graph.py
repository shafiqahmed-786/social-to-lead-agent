from langgraph.graph import StateGraph, END
from agent.state import AgentState

from agent.nodes import (
    detect_intent,
    handle_greeting,
    answer_product_question,
    ask_for_lead_details,
    capture_lead_from_user_input,
    execute_lead_capture,
)

def build_graph(retriever):
    graph = StateGraph(AgentState)

    # Nodes
    graph.add_node("intent_detection", detect_intent)
    graph.add_node("greeting", handle_greeting)
    graph.add_node(
        "product_answer",
        lambda state: answer_product_question(state, retriever)
    )
    graph.add_node("ask_lead", ask_for_lead_details)
    graph.add_node("lead_input", capture_lead_from_user_input)
    graph.add_node("capture_lead", execute_lead_capture)

    # Entry point
    graph.set_entry_point("intent_detection")

    # Conditional routing
    graph.add_conditional_edges(
        "intent_detection",
        lambda state: (
            "lead_input"
            if state.get("collecting_lead") and state.get("awaiting_lead_input")
            else state["intent"]
        ),
        {
            "greeting": "greeting",
            "product_or_pricing_inquiry": "product_answer",
            "high_intent_lead": "ask_lead",
            "lead_input": "lead_input",
        }
    )

    # Edges
    graph.add_edge("greeting", END)
    graph.add_edge("product_answer", END)

    graph.add_edge("ask_lead", END)          # 👈 stop after asking
    graph.add_edge("lead_input", "capture_lead")
    graph.add_edge("capture_lead", END)

    return graph.compile()
