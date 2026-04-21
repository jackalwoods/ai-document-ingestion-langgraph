# AI Document Ingestion Pipeline (LangGraph)

## Overview
This project implements a document ingestion pipeline using **LangGraph** with OCR fallback and vector storage.

## Features
- PDF parsing
- OCR for scanned documents
- Intelligent branching (LangGraph)
- Text chunking
- Vector storage

## Architecture
Parse → Check (scanned?) → OCR → Chunk → Store (ChromaVDB)

## Tech Stack
- LangGraph (workflow orchestration)
- LangChain (text processing)
- Python

## Run

```bash
pip install -r requirements.txt
python ingestion_graph.py
python test_retrieval.py