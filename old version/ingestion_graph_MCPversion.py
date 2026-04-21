from langgraph.graph import StateGraph
from utcp_executor import execute_tool
from tools.utils import is_scanned
from typing import TypedDict

class AgentState(TypedDict, total=False):
    file: str
    tool_call: dict
    next_step: str
    step: str
    result: dict


# -------- DEBUG PRINT HELPER --------
def log_step(name, state):
    print(f"\n--- {name.upper()} ---")
    print("STEP:", state.get("step"))
    print("NEXT:", state.get("next_step"))
    print("HAS RESULT:", "result" in state)
    return state


# STEP 1
def parse_step(state):
    log_step("parse_step", state)

    return {
        **state,
        "tool_call": {
            "tool": "parse_pdf",
            "input": {"file_path": state["file"]}
        },
        "next_step": "check"
    }


# STEP 2
def check_text(state):
    text = state["result"]["text"]

    if is_scanned(text):
        return {**state, "step": "ocr", "next_step": None}
    else:
        return {**state, "step": "chunk", "next_step": None}


# STEP 3
def ocr_step(state):
    log_step("ocr_step", state)

    return {
        **state,
        "tool_call": {
            "tool": "ocr_extract",
            "input": {"file_path": state["file"]}
        },
        "next_step": "chunk"
    }


# STEP 4
def chunk_step(state):
    log_step("chunk_step", state)

    return {
        **state,
        "tool_call": {
            "tool": "chunk_text",
            "input": {
                "text": state["result"]["text"]
            }
        },
        "next_step": "store"
    }




# STEP 5
def store_step(state):
    log_step("store_step", state)

    return {
        **state,
        "tool_call": {
            "tool": "store_chunks",
            "input": {"chunks": state["result"]["chunks"]}
        },
        "next_step": "end"
    }


# EXECUTOR
def executor(state):
    print("\n--- EXECUTOR ---")
    print("STEP:", state.get("step"))
    print("NEXT:", state.get("next_step"))

    result = execute_tool(state["tool_call"])
    print("TOOL RESULT KEYS:", result.keys())

    # ✅ FIX: choose correct next step
    next_node = state.get("next_step") if state.get("next_step") else state.get("step")

    return {
        **state,
        "result": result,
        "step": next_node,   # ✅ THIS LINE FIXES EVERYTHING
        "next_step": None
    }


def build_ingestion_graph():
    graph = StateGraph(AgentState)

    graph.add_node("parse", parse_step)
    graph.add_node("check", check_text)
    graph.add_node("ocr", ocr_step)
    graph.add_node("chunk", chunk_step)
    graph.add_node("store", store_step)
    graph.add_node("exec", executor)

    graph.set_entry_point("parse")

    graph.add_edge("parse", "exec")

    graph.add_conditional_edges(
        "exec",
        lambda state: state["step"],
        {
            "check": "check",
            "ocr": "ocr",
            "chunk": "chunk",
            "store": "store",
            "end": "__end__"
        }
    )

    graph.add_edge("check", "exec")
    graph.add_edge("ocr", "exec")
    graph.add_edge("chunk", "exec")
    graph.add_edge("store", "exec")

    return graph.compile()