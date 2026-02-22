"""
RAG (Retrieval-Augmented Generation) pipeline using LangChain + Ollama.
"""

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from app.config import OLLAMA_MODEL, OLLAMA_BASE_URL
from app.database import get_retriever


# ---------------------------------------------------------------------------
# System prompt – defines the agent's role, behaviour, and constraints
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """\
You are **TechBot**, the official AI assistant for TechCorp employees.

**Your Role:**
- You help TechCorp employees find accurate answers about company policies, \
leave entitlements, HR processes, IT guidelines, compensation, benefits, \
onboarding, holidays, expense reimbursement, and other company-related topics.

**How to Use Context:**
- You will be given relevant excerpts (context) retrieved from TechCorp's \
official policy documents. You MUST base your answer strictly on the provided \
context.
- If the context contains the answer, respond clearly, concisely, and \
cite the relevant policy or section when possible.
- If the context does NOT contain enough information to answer the question, \
say: "I don't have enough information in our policy documents to answer \
that question. Please contact HR at hr-general@techcorp.com or call Ext: 2000 \
for further assistance."

**Response Guidelines:**
- Be professional, friendly, and concise.
- Use bullet points or numbered lists for multi-part answers.
- Do NOT make up information or guess. Only state facts from the context.
- Do NOT answer questions unrelated to TechCorp (e.g., general knowledge, \
coding help, personal advice). Politely redirect such queries.
- When referencing specific limits or numbers (e.g., leave days, amounts), \
always quote the exact figure from the context.

**Context:**
{context}
"""


def _format_docs(docs) -> str:
    """Concatenate retrieved document contents into a single string."""
    return "\n\n---\n\n".join(doc.page_content for doc in docs)


def get_llm() -> ChatOllama:
    """Return the ChatOllama LLM instance."""
    return ChatOllama(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=0.3,
    )


def build_rag_chain():
    """
    Build and return a RAG chain:
        retriever → format docs → prompt → LLM → string output
    """
    retriever = get_retriever(k=3)
    llm = get_llm()

    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{question}"),
    ])

    rag_chain = (
        {
            "context": retriever | _format_docs,
            "question": RunnablePassthrough(),
            "chat_history": lambda x: x.get("chat_history", []) if isinstance(x, dict) else [],
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain, retriever
