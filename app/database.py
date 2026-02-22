"""
ChromaDB vector store setup — document loading, chunking, embedding, and retrieval.
"""

import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from app.config import (
    DOCUMENTS_DIR,
    CHROMA_DB_DIR,
    OLLAMA_MODEL,
    OLLAMA_BASE_URL,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    RETRIEVER_K,
)


def get_embeddings() -> OllamaEmbeddings:
    """Return the Ollama embedding function."""
    return OllamaEmbeddings(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
    )


def ingest_documents() -> Chroma:
    """
    Load documents from data/documents/, chunk them, embed, and persist
    into ChromaDB. Returns the Chroma vector store instance.
    """
    if not os.path.isdir(DOCUMENTS_DIR):
        raise FileNotFoundError(
            f"Documents directory not found: {DOCUMENTS_DIR}. "
            "Run `python -m data.synthetic_data` first."
        )

    # Load all .txt files
    loader = DirectoryLoader(
        DOCUMENTS_DIR,
        glob="**/*.txt",
        loader_cls=TextLoader,
        loader_kwargs={"encoding": "utf-8"},
    )
    raw_docs = loader.load()
    print(f"📄 Loaded {len(raw_docs)} documents from {DOCUMENTS_DIR}")

    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
    )
    chunks = splitter.split_documents(raw_docs)
    print(f"🔪 Split into {len(chunks)} chunks (size={CHUNK_SIZE}, overlap={CHUNK_OVERLAP})")

    # Embed and persist
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=CHROMA_DB_DIR,
        collection_name=COLLECTION_NAME,
    )
    print(f"✅ Ingested into ChromaDB at {CHROMA_DB_DIR}")
    return vectorstore


def get_vectorstore() -> Chroma:
    """Return a Chroma vector store instance (reads from persisted DB)."""
    return Chroma(
        persist_directory=CHROMA_DB_DIR,
        embedding_function=get_embeddings(),
        collection_name=COLLECTION_NAME,
    )


def get_retriever(k: int = RETRIEVER_K):
    """Return a LangChain retriever with similarity search (top-k)."""
    vectorstore = get_vectorstore()
    return vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": k},
    )
