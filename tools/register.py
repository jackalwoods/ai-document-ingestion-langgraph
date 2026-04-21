from mcp_registry import register_tool

from tools.pdf_parser import parse_pdf
from tools.chunker import chunk_text
from tools.vector_store import store_chunks
from tools.ocr import ocr_extract


# Register parse_pdf
register_tool(
    "parse_pdf",
    parse_pdf,
    {"required": ["file_path"]}
)

# Register OCR
register_tool(
    "ocr_extract",
    ocr_extract,
    {"required": ["file_path"]}
)

# Register chunking
register_tool(
    "chunk_text",
    chunk_text,
    {"required": ["text"]}
)

# Register vector storage
register_tool(
    "store_chunks",
    store_chunks,
    {"required": ["chunks"]}
)