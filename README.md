# Grid07 Cognitive Engine Assignment

## Overview
This project implements:
- Vector-based persona routing
- LangGraph-based autonomous content generation
- RAG-based conversational defense with prompt injection protection

---

## Phase 1: Persona Routing
- Uses ChromaDB for vector similarity
- Routes posts to relevant bots using embeddings

---

## Phase 2: LangGraph Engine
- Node 1: Topic selection
- Node 2: Mock search tool
- Node 3: Post generation
- Outputs strict JSON format

---

## Phase 3: Combat Engine
- Uses full conversation context (RAG-style)
- Implements prompt injection defense
- Maintains persona consistency

---

## Tech Stack
- Python
- LangChain / LangGraph
- ChromaDB
- Ollama (Llama3)

---

## How to Run

```bash
python phase1.py
python phase2.py
python phase3.py