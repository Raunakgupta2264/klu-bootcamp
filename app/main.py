"""
FastAPI backend for the TechCorp AI Agent.
Endpoints: health, chat, history, sessions, ingest.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.agent import TechCorpAgent
from app.database import ingest_documents, get_vectorstore
from app.config import OLLAMA_MODEL, CHROMA_DB_DIR
from app.models import (
    ChatRequest,
    ChatResponse,
    HistoryResponse,
    HistoryMessage,
    SessionInfo,
    HealthResponse,
    IngestResponse,
)

# ---------------------------------------------------------------------------
# Application lifespan — initialise agent once at startup
# ---------------------------------------------------------------------------
agent: TechCorpAgent | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global agent
    print("🚀 Starting TechCorp AI Agent...")
    agent = TechCorpAgent()
    print("✅ Agent ready.")
    yield
    print("👋 Shutting down.")


app = FastAPI(
    title="TechCorp AI Agent",
    description=(
        "An AI-powered assistant for TechCorp employees. "
        "Ask questions about company policies, leave, benefits, and more."
    ),
    version="1.0.0",
    lifespan=lifespan,
)

# CORS — allow all origins for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------

@app.get("/health", response_model=HealthResponse, tags=["System"])
async def health_check():
    """Check if the API, model, and vector store are operational."""
    try:
        vs = get_vectorstore()
        collection_count = vs._collection.count()
        vs_status = f"ok ({collection_count} vectors)"
    except Exception as e:
        vs_status = f"error: {e}"

    return HealthResponse(
        status="healthy",
        model=OLLAMA_MODEL,
        vectorstore=vs_status,
    )


@app.post("/chat", response_model=ChatResponse, tags=["Chat"])
async def chat(request: ChatRequest):
    """
    Send a question to the TechCorp AI Agent.
    Optionally pass a session_id to continue an existing conversation.
    """
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialised yet.")

    try:
        result = await agent.chat(
            question=request.question,
            session_id=request.session_id,
        )
        return ChatResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/history/{session_id}", response_model=HistoryResponse, tags=["Chat"])
async def get_history(session_id: str):
    """Retrieve chat history for a specific session."""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialised yet.")

    if session_id not in agent.sessions:
        raise HTTPException(status_code=404, detail=f"Session '{session_id}' not found.")

    session = agent.sessions[session_id]
    data = session.to_dict()
    return HistoryResponse(
        session_id=data["session_id"],
        created_at=data["created_at"],
        message_count=data["message_count"],
        history=[HistoryMessage(**m) for m in data["history"]],
    )


@app.get("/sessions", response_model=list[SessionInfo], tags=["Chat"])
async def list_sessions():
    """List all active chat sessions."""
    if agent is None:
        raise HTTPException(status_code=503, detail="Agent not initialised yet.")
    return [SessionInfo(**s) for s in agent.list_sessions()]


@app.post("/ingest", response_model=IngestResponse, tags=["System"])
async def ingest():
    """
    Re-ingest documents from data/documents/ into ChromaDB.
    Use this after adding or updating policy documents.
    """
    try:
        vs = ingest_documents()
        count = vs._collection.count()
        return IngestResponse(
            status="success",
            documents_loaded=count,
            chunks_created=count,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
