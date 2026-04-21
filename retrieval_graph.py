# retrieval_graph.py

from langgraph.graph import StateGraph
from utcp_executor import execute_tool


class AgentState(dict):
    pass


# STEP 1: Retrieve relevant docs
def retrieve_step(state):
    return {
        "tool_call": {
            "tool": "retrieve",
            "input": {
                "query": state["query"],
                "db": "chroma"   # or from state if dynamic
            }
        },
        "next_step": "generate"
    }


# STEP 2: Generate answer using Ollama
def generate_step(state):
    return {
        "tool_call": {
            "tool": "ollama_generate",
            "input": {
                "query": state["query"],
                "context": state["result"]["docs"]
            }
        },
        "next_step": "end"
    }


# EXECUTOR
def executor(state):
    result = execute_tool(state["tool_call"])

    return {
        "result": result,
        "step": state["next_step"]
    }


def build_retrieval_graph():
    graph = StateGraph(AgentState)

    graph.add_node("retrieve", retrieve_step)
    graph.add_node("generate", generate_step)
    graph.add_node("exec", executor)

    graph.set_entry_point("retrieve")

    graph.add_edge("retrieve", "exec")

    graph.add_conditional_edges(
        "exec",
        lambda state: state["step"],
        {
            "generate": "generate",
            "end": "__end__"
        }
    )

    graph.add_edge("generate", "exec")

    return graph.compile()