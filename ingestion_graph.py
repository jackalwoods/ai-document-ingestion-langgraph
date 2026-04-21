from langgraph.graph import StateGraph
from typing import TypedDict
from tools.pdf_parser import parse_pdf
from tools.chunker import chunk_text
from tools.vector_store import store_chunks
from tools.ocr import ocr_extract
from tools.utils import is_scanned


class AgentState(TypedDict, total=False):
    file: str
    text: str
    chunks: list
    db: object
    step: str


# -------- DEBUG --------
def log_step(name, state):
    print(f"\n--- {name.upper()} ---")
    print("STEP:", state.get("step"))
    print("KEYS:", list(state.keys()))
    return state


# STEP 1: Parse
def parse_step(state):
    log_step("parse", state)

    result = parse_pdf(state["file"])

    return {
        **state,
        "text": result["text"],
        "step": "check"
    }


# STEP 2: Check scanned
def check_step(state):
    log_step("check", state)

    if is_scanned(state["text"]):
        return {**state, "step": "ocr"}
    else:
        return {**state, "step": "chunk"}


# STEP 3: OCR
def ocr_step(state):
    log_step("ocr", state)

    result = ocr_extract(state["file"])

    return {
        **state,
        "text": result["text"],
        "step": "chunk"
    }


# STEP 4: Chunk
def chunk_step(state):
    log_step("chunk", state)

    result = chunk_text(state["text"])

    return {
        **state,
        "chunks": result["chunks"],
        "step": "store"
    }


# STEP 5: Store
def store_step(state):
    log_step("store", state)

    result = store_chunks(state["chunks"])

    return {
        **state,
        "db": result["db"],
        "step": "end"
    }


# -------- BUILD GRAPH --------
def build_ingestion_graph():
    graph = StateGraph(AgentState)

    graph.add_node("parse", parse_step)
    graph.add_node("check", check_step)
    graph.add_node("ocr", ocr_step)
    graph.add_node("chunk", chunk_step)
    graph.add_node("store", store_step)

    graph.set_entry_point("parse")

    graph.add_conditional_edges(
        "parse",
        lambda state: state["step"],
        {"check": "check"}
    )

    graph.add_conditional_edges(
        "check",
        lambda state: state["step"],
        {"ocr": "ocr", "chunk": "chunk"}
    )

    graph.add_conditional_edges(
        "ocr",
        lambda state: state["step"],
        {"chunk": "chunk"}
    )

    graph.add_conditional_edges(
        "chunk",
        lambda state: state["step"],
        {"store": "store"}
    )

    graph.add_conditional_edges(
        "store",
        lambda state: state["step"],
        {"end": "__end__"}
    )

    return graph.compile()