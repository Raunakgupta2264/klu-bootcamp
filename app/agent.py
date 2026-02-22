"""
TechCorp AI Agent — manages conversation sessions and RAG-based Q&A.
"""

import uuid
from datetime import datetime, timezone
from typing import Optional

from langchain_core.messages import HumanMessage, AIMessage

from app.rag import build_rag_chain, get_retriever, _format_docs, get_llm, SYSTEM_PROMPT
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


class ChatSession:
    """Represents a single conversation session with history."""

    def __init__(self, session_id: Optional[str] = None):
        self.session_id = session_id or str(uuid.uuid4())
        self.created_at = datetime.now(timezone.utc).isoformat()
        self.history: list[dict] = []  # [{"role": "human"|"ai", "content": ..., "timestamp": ...}]

    def add_message(self, role: str, content: str):
        self.history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        })

    def get_langchain_history(self) -> list:
        """Convert history to LangChain message objects."""
        messages = []
        for msg in self.history:
            if msg["role"] == "human":
                messages.append(HumanMessage(content=msg["content"]))
            else:
                messages.append(AIMessage(content=msg["content"]))
        return messages

    def to_dict(self) -> dict:
        return {
            "session_id": self.session_id,
            "created_at": self.created_at,
            "message_count": len(self.history),
            "history": self.history,
        }


class TechCorpAgent:
    """
    The main agent that handles user queries via RAG.
    Manages multiple chat sessions in-memory.
    """

    def __init__(self):
        self.sessions: dict[str, ChatSession] = {}
        self._retriever = get_retriever(k=3)
        self._llm = get_llm()
        self._prompt = ChatPromptTemplate.from_messages([
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="chat_history", optional=True),
            ("human", "{question}"),
        ])
        self._chain = self._prompt | self._llm | StrOutputParser()

    # ------------------------------------------------------------------ #
    # Session management
    # ------------------------------------------------------------------ #

    def get_or_create_session(self, session_id: Optional[str] = None) -> ChatSession:
        if session_id and session_id in self.sessions:
            return self.sessions[session_id]
        session = ChatSession(session_id=session_id)
        self.sessions[session.session_id] = session
        return session

    def list_sessions(self) -> list[dict]:
        return [
            {
                "session_id": s.session_id,
                "created_at": s.created_at,
                "message_count": len(s.history),
            }
            for s in self.sessions.values()
        ]

    # ------------------------------------------------------------------ #
    # Chat
    # ------------------------------------------------------------------ #

    async def chat(self, question: str, session_id: Optional[str] = None) -> dict:
        """
        Process a user question:
        1. Retrieve relevant documents (k=3).
        2. Build prompt with context + chat history.
        3. Generate answer via Ollama.
        4. Store messages in session history.
        """
        session = self.get_or_create_session(session_id)

        # Retrieve top-k documents
        retrieved_docs = self._retriever.invoke(question)
        context = _format_docs(retrieved_docs)

        # Build input for the chain
        chain_input = {
            "context": context,
            "question": question,
            "chat_history": session.get_langchain_history(),
        }

        # Invoke LLM
        answer = await self._chain.ainvoke(chain_input)

        # Record in session
        session.add_message("human", question)
        session.add_message("ai", answer)

        # Source info
        sources = [
            {
                "content": doc.page_content[:200] + "..." if len(doc.page_content) > 200 else doc.page_content,
                "source": doc.metadata.get("source", "unknown"),
            }
            for doc in retrieved_docs
        ]

        return {
            "session_id": session.session_id,
            "question": question,
            "answer": answer,
            "sources": sources,
        }
