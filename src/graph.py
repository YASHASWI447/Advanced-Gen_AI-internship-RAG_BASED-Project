from langgraph.graph import StateGraph, END
from src.llm import generate_answer
from src.hitl import human_fallback

class State(dict):
    pass

def build_graph(retriever):

    # 🔹 Retrieve
    def retrieve(state):
        query = state.get("query", "")
        docs = retriever.invoke(query)
        state["query"] = query
        state["docs"] = docs or []
        return state

    # 🔹 Answer (FIXED HERE)
    def answer(state):
        query = state.get("query", "")
        docs = state.get("docs", [])   # ✅ define docs here

        context = "\n".join([d.page_content for d in docs]) if docs else ""

        if not context.strip():
            state["answer"] = "No relevant information found in document."
            return state

        state["answer"] = context[:300]
        return state

    # 🔹 Decision (simple)
    def decision(state):
        return "end"

    # 🔹 HITL (not used now)
    def hitl(state):
        state["answer"] = human_fallback()
        return state

    # Graph
    graph = StateGraph(State)

    graph.add_node("retrieve", retrieve)
    graph.add_node("answer", answer)
    graph.add_node("hitl", hitl)

    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "answer")

    graph.add_conditional_edges(
        "answer",
        decision,
        {
            "end": END,
            "hitl": "hitl"
        }
    )

    return graph.compile()