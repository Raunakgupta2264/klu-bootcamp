"""
Central configuration for the TechCorp AI Agent application.
"""

import os

# --- Paths ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCUMENTS_DIR = os.path.join(BASE_DIR, "data", "documents")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "chroma_db")

# --- Ollama / LLM ---
OLLAMA_MODEL = "qwen2:0.5b"
OLLAMA_BASE_URL = "http://localhost:11434"

# --- ChromaDB / Embeddings ---
COLLECTION_NAME = "techcorp_policies"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# --- RAG ---
RETRIEVER_K = 3  # Number of documents to retrieve

# --- FastAPI ---
API_HOST = "0.0.0.0"
API_PORT = 8000
