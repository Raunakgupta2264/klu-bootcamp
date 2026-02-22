# 🤖 TechCorp AI Agent

An AI-powered employee assistant for **TechCorp** built with **LangChain**, **Ollama (qwen2:0.5b)**, **ChromaDB**, and **FastAPI**.

Employees can ask questions about company policies, leave entitlements, HR processes, compensation, IT guidelines, and more — the agent retrieves relevant policy documents via RAG and responds with accurate, cited answers.

---

## 🏗️ Architecture

```
User Query
    │
    ▼
FastAPI (/chat)
    │
    ▼
TechCorpAgent
    │
    ├── Retriever (ChromaDB, k=3)
    │       └── Embedded TechCorp policy documents
    │
    ├── System Prompt + Chat History
    │
    └── ChatOllama (qwen2:0.5b)
            │
            ▼
        AI Response (with source citations)
```

---

## 📋 Prerequisites

| Tool | Version | Notes |
|------|---------|-------|
| **Python** | 3.10+ | Required |
| **Ollama** | Latest | [Install Ollama](https://ollama.com) |
| **qwen2:0.5b** | — | `ollama pull qwen2:0.5b` |

> Make sure Ollama is running (`ollama serve`) before starting the agent.

---

## 🚀 Quick Start

### 1. Clone & Set Up Virtual Environment

```bash
cd TechCorp_agent_application

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate Synthetic Data

```bash
python -m data.synthetic_data
```

This creates 10 policy documents in `data/documents/`.

### 4. Ingest Documents into ChromaDB

You can either ingest via the API after starting the server, or use the Python shell:

```python
from app.database import ingest_documents
ingest_documents()
```

### 5. Start the Server

```bash
python run.py
```

The API will be available at **http://localhost:8000**.

### 6. Open Swagger UI

Navigate to **http://localhost:8000/docs** in your browser to explore and test all endpoints interactively.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/health` | Health check — model & vectorstore status |
| `POST` | `/chat` | Send a question to the AI agent |
| `GET` | `/history/{session_id}` | Retrieve chat history for a session |
| `GET` | `/sessions` | List all active chat sessions |
| `POST` | `/ingest` | Re-ingest documents into ChromaDB |

### Example: Chat Request

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "How many casual leaves do I get per year?"}'
```

**Response:**

```json
{
  "session_id": "abc-123-...",
  "question": "How many casual leaves do I get per year?",
  "answer": "According to TechCorp's Leave Policy, you are entitled to 12 casual leave (CL) days per calendar year...",
  "sources": [
    {
      "content": "TECHCORP — LEAVE POLICY ... Casual Leave (CL): 12 days...",
      "source": "data/documents/leave_policy.txt"
    }
  ]
}
```

### Example: Continue a Conversation

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"question": "Can I carry them forward?", "session_id": "abc-123-..."}'
```

---

## 📂 Project Structure

```
TechCorp_agent_application/
├── app/
│   ├── __init__.py        # Package init
│   ├── main.py            # FastAPI app & endpoints
│   ├── agent.py           # TechCorpAgent with session management
│   ├── rag.py             # RAG chain & system prompt
│   ├── database.py        # ChromaDB ingestion & retriever
│   ├── models.py          # Pydantic request/response schemas
│   └── config.py          # Central configuration
├── data/
│   ├── synthetic_data.py  # Synthetic document generator
│   └── documents/         # Generated .txt policy files
├── chroma_db/             # Persisted vector store (auto-created)
├── requirements.txt
├── run.py                 # Entry point
└── README.md
```

---

## ⚙️ Configuration

All settings are in `app/config.py`:

| Setting | Default | Description |
|---------|---------|-------------|
| `OLLAMA_MODEL` | `qwen2:0.5b` | Ollama model name |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server URL |
| `RETRIEVER_K` | `3` | Number of documents to retrieve |
| `CHUNK_SIZE` | `500` | Text chunk size for splitting |
| `CHUNK_OVERLAP` | `50` | Overlap between chunks |
| `API_PORT` | `8000` | FastAPI server port |

---

## 📄 Synthetic Data

The project includes 10 pre-built policy documents:

1. **Leave Policy** — casual, sick, earned, maternity/paternity leave
2. **Work From Home Policy** — eligibility, core hours, equipment
3. **Code of Conduct** — ethics, anti-harassment, confidentiality
4. **IT Security Policy** — passwords, devices, data classification
5. **Compensation & Benefits** — salary, bonuses, insurance, perks
6. **Performance Review** — review cycle, ratings, PIP, promotions
7. **Onboarding Guide** — week-by-week checklist for new hires
8. **Holiday Calendar 2026** — 16 fixed + 2 restricted holidays
9. **Expense Reimbursement** — limits, approval workflow, timelines
10. **Employee Handbook & FAQ** — general company info and common questions

---

## 🛠️ Tech Stack

- **LangChain** — orchestration, document loading, text splitting, chains
- **LangChain-Ollama** — ChatOllama LLM + OllamaEmbeddings
- **ChromaDB** — local vector store for document embeddings
- **FastAPI** — async REST API
- **Pydantic** — request/response validation
- **Ollama** — local LLM inference (qwen2:0.5b)
