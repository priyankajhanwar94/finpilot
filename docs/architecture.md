
# FinPilot Architecture

## 1. Overview

FinPilot is an AI-powered Banking Investigation Assistant.
It helps banking operations employees investigate delayed
payments and retrieve relevant banking policies.

## 2. Technology Stack

- Frontend: Angular
- Backend: Python + FastAPI
- Database: PostgreSQL
- ORM: SQLAlchemy
- Validation: Pydantic
- LLM: Gemini
- Vector Database: ChromaDB
- Observability: LangSmith

## 3. High-Level Architecture

Angular communicates with the FastAPI backend through REST APIs.

FastAPI handles:
- Request validation
- Business logic
- Authentication and authorization
- Database operations
- AI orchestration

PostgreSQL stores structured transaction data.

Gemini handles natural-language understanding,
tool selection and response generation.

ChromaDB stores document embeddings for semantic retrieval.

## 4. Main Business Workflow

1. User submits a natural-language question.
2. Backend receives the request.
3. Gemini determines whether a database tool is required.
4. Backend validates and executes the requested tool.
5. Database returns matching transaction records.
6. Gemini generates an evidence-based explanation.
7. Backend returns the response to Angular.

## 5. Security

- Backend enforces authorization.
- Tool arguments are validated.
- Synthetic banking data only.
- No actual payment execution.

Angular
   |
   | HTTP Request
   v
FastAPI
   |
   | Authentication / Authorization
   |
   +-----------> PostgreSQL
   |
   +-----------> Gemini
                    |
                    | Tool call request
                    v
                 FastAPI
                    |
                    v
                PostgreSQL