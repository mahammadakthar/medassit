# MedAssist — AI-Powered Health Advocacy Platform

MedAssist is an AI-powered health advocacy platform that empowers patients to understand their health, navigate the healthcare system, and make informed decisions through intelligent agents backed by medical literature.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS, Zustand |
| Backend | Python, FastAPI, SQLAlchemy, Alembic |
| AI/LLM | Groq API (Llama 3.3 70B), LangChain |
| Vector DB | ChromaDB (local, embedded) |
| Database | SQLite (local) |
| External APIs | PubMed, OpenFDA, RxNorm, ClinicalTrials.gov, CDC, MedlinePlus, WHO ICD-11 |

## Quick Start

### Prerequisites

- Node.js 18+
- Python 3.11+
- [uv](https://docs.astral.sh/uv/) package manager

### Backend

```bash
cd backend
uv venv
source .venv/bin/activate
uv pip install -e ".[dev]"
cp .env.example .env       # Add your GROQ_API_KEY
python -m app.db.init_db    # Initialize database
alembic upgrade head        # Run migrations
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173) in your browser.

## Project Structure

```
MedAssist/
├── frontend/          # React + TypeScript + Vite
├── backend/           # FastAPI + Python
│   ├── app/
│   │   ├── api/       # REST endpoints
│   │   ├── agents/    # LangChain AI agents
│   │   ├── core/      # Config, security, middleware
│   │   ├── db/        # Database session & ChromaDB
│   │   ├── models/    # SQLAlchemy ORM models
│   │   ├── schemas/   # Pydantic validation schemas
│   │   ├── services/  # Business logic layer
│   │   └── tools/     # LangChain tools (PubMed, FDA, etc.)
│   └── alembic/       # Database migrations
└── docs/              # Architecture & planning documents
```

## Documentation

See the [`/docs`](./docs/) directory for detailed planning documents:

- [Architecture](./docs/ARCHITECTURE.md)
- [Data Models](./docs/DATA_MODELS.md)
- [API Specification](./docs/API_SPEC.md)
- [Design System](./docs/DESIGN.md)
- [Agent Prompts](./docs/AGENT_PROMPTS.md)
- [Error Handling](./docs/ERROR_HANDLING.md)
- [Security](./docs/SECURITY.md)
- [Debugging Guide](./docs/DEBUGGING.md)
- [Deployment](./docs/DEPLOYMENT.md)
- [Task Breakdown](./docs/TASK_BREAKDOWN.md)

## ⚕️ Disclaimer

MedAssist provides health information for educational purposes only. It is **not** a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider.
