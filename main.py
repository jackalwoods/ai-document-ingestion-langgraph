# main.py

# Import graph builder (our agent workflow)
from graph import build_graph

# Import MCP registry to register tools
from mcp_registry import register_tool

# Import all tools
from tools.pdf_parser import parse_pdf
from tools.chunker import chunk_text
from tools.extractor import extract_clauses
from tools.ocr import ocr_extract
from tools.vector_store import store_chunks
from tools.retriever import retrieve


# -------------------------------
# STEP 1: Register all tools (MCP Style)
# -------------------------------
# Each tool is registered with:
# name + function + required inputs schema

register_tool("parse_pdf", parse_pdf, {"required": ["file_path"]})
register_tool("chunk_text", chunk_text, {"required": ["text"]})
register_tool("extract_clauses", extract_clauses, {"required": ["docs"]})
register_tool("ocr_extract", ocr_extract, {"required": ["file_path"]})
register_tool("store_chunks", store_chunks, {"required": ["chunks"]})
register_tool("retrieve", retrieve, {"required": ["query", "db"]})


# -------------------------------
# STEP 2: Build LangGraph agent
# -------------------------------
app = build_graph()


# -------------------------------
# STEP 3: Run pipeline
# -------------------------------
# Input: PDF file path
result = app.invoke({
    "file": "sample.pdf"
})


# -------------------------------
# STEP 4: Print final output
# -------------------------------
print(result)