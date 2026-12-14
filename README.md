# RAG Backend API

A modular Retrieval-Augmented Generation (RAG) backend built with FastAPI, Qdrant, Redis, SQLite, and Groq LLM.

The application supports document ingestion, semantic search, conversational question answering, and multi-turn interview booking.

## System Architecture

The following diagram illustrates the overall architecture and how the main components interact.

```mermaid
flowchart TB
    Client["Client / Swagger UI"]

    subgraph API["FastAPI Application"]
        direction TB
        Upload["Document Upload API"]
        Chat["Conversational Chat API"]
        Booking["Interview Booking API"]
    end

    subgraph Ingestion["Document Ingestion Pipeline"]
        Extract["Text Extraction"]
        Chunk["Chunking<br/>Fixed / Recursive"]
        Embed["Sentence Transformer<br/>Embeddings"]
    end

    subgraph RAG["Conversational RAG Pipeline"]
        Retrieve["Semantic Retrieval"]
        Prompt["Context + Conversation History"]
        Generate["Groq LLM<br/>Answer Generation"]
    end

    subgraph BookingFlow["Interview Booking Pipeline"]
        ExtractDetails["LLM Detail Extraction"]
        Validate["Pydantic Validation"]
    end

    Qdrant[("Qdrant<br/>Vector Database")]
    Redis[("Redis<br/>Conversation Memory")]
    SQLite[("SQLite<br/>Metadata & Bookings")]
    Groq["Groq API<br/>openai/gpt-oss-20b"]

    Client --> API

    Upload --> Extract --> Chunk --> Embed
    Embed --> Qdrant
    Upload --> SQLite

    Chat --> Retrieve
    Retrieve --> Qdrant
    Chat --> Redis
    Retrieve --> Prompt
    Redis --> Prompt
    Prompt --> Generate
    Generate --> Groq
    Groq --> Chat
    Chat --> Client
    Chat --> Redis

    Booking --> ExtractDetails
    ExtractDetails --> Groq
    ExtractDetails --> Validate
    Validate --> Redis
    Validate --> SQLite
    Booking --> Client
```

## Features

### 1. Document Ingestion
- Upload PDF and TXT documents.
- Extract text from uploaded documents.
- Support fixed-size and recursive chunking strategies.
- Generate embeddings using Sentence Transformers.
- Store document chunks and vectors in Qdrant.
- Store document metadata in SQLite.

### 2. Conversational RAG
- Retrieve relevant document chunks using semantic similarity search.
- Generate contextual answers using Groq LLM.
- Maintain multi-turn conversation history using Redis.
- Support session-based conversations.
- Custom RAG implementation without RetrievalQAChain.

### 3. Interview Booking
- Collect interview details through natural language messages.
- Extract name, email, interview date, and time using an LLM.
- Maintain pending booking information across multiple messages using Redis.
- Validate and persist completed bookings in SQLite.

## Technology Stack

| Component | Technology |
|---|---|
| Backend Framework | FastAPI |
| Programming Language | Python |
| LLM Provider | Groq |
| LLM Model | openai/gpt-oss-20b |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | Qdrant |
| Conversation Memory | Redis |
| Relational Database | SQLite |
| ORM | SQLAlchemy |
| Document Processing | PyPDF |
| Testing | Pytest |
| Containerization | Docker |

## Project Structure

```text
rag-backend/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── bookings.py
│   │       ├── chat.py
│   │       └── documents.py
│   ├── core/
│   │   └── config.py
│   ├── db/
│   │   └── database.py
│   ├── integrations/
│   │   ├── groq_client.py
│   │   ├── qdrant_client.py
│   │   └── redis_client.py
│   ├── models/
│   │   ├── booking.py
│   │   └── document.py
│   ├── schemas/
│   │   ├── booking.py
│   │   └── chat.py
│   ├── services/
│   │   ├── booking.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── ingestion.py
│   │   └── rag.py
│   └── main.py
├── tests/
├── .env.example
├── .gitignore
├── docker-compose.yml
├── init_db.py
├── requirements.txt
└── README.md
```

## Prerequisites

Make sure you have the following installed:

- Python 3.12+
- Docker Desktop
- Git
- A Groq API key

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sampadathapachhetri/rag-backend.git
cd rag-backend
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Configure the following variables:

```env
APP_NAME=Palm Mind RAG API
DEBUG=True

GROQ_API_KEY=your_groq_api_key_here

QDRANT_URL=http://localhost:6333
QDRANT_COLLECTION=palmind_documents

REDIS_URL=redis://localhost:6379/0

DATABASE_URL=sqlite:///./palmind.db

EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

Replace the placeholder with your own Groq API key.

**Important:** Never commit your `.env` file or expose API keys publicly.

### 5. Start the supporting services

Start Qdrant and Redis using Docker Compose:

```bash
docker compose up -d
```

### 6. Initialize the database

```bash
python init_db.py
```

### 7. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at:

`http://localhost:8000`

## API Documentation

FastAPI provides interactive API documentation through Swagger UI.

Once the application is running, visit:

`http://localhost:8000/docs`

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API health |
| POST | `/api/v1/documents/upload` | Upload and process documents |
| POST | `/api/v1/chat/` | Ask questions using RAG |
| POST | `/api/v1/bookings/` | Collect and save interview bookings |

Use Swagger UI to inspect request schemas and test the endpoints.

## Running Tests

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

The tests cover document chunking, ingestion, embeddings, Qdrant operations, Redis, Groq integration, conversational RAG, and interview booking.

## Design Principles

- Modular architecture with separation of concerns.
- Reusable service and integration layers.
- Type hints and function annotations.
- Pydantic-based request validation.
- Custom retrieval and generation pipeline.
- Session-based conversational memory.
- Environment-based configuration management.

## License

This project was developed as part of a technical assessment.