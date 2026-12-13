# Architecture Overview ⚖️

NyayaVanni is a full-stack AI-powered legal document intelligence platform built on a **React + FastAPI** architecture, complemented by a browser extension for Terms of Service analysis.

---

## 🛠️ Tech Stack

| Layer | Technology | Purpose |
|---|---|---|
| Frontend | React 19 + Vite | User interface |
| Styling | Tailwind CSS v4 | Responsive design & dark/light theming |
| HTTP Client | Fetch / Axios | Frontend to Backend API calls |
| Backend | FastAPI (Python 3.11) | REST & SSE API server |
| AI Engine | Google Gemini AI | Legal analysis, classification, and chat |
| OCR | Tesseract + PyMuPDF + Pillow | Text extraction and scan quality checks |
| Vector Search | FAISS | RAG-based legal corpus retrieval |
| Storage & Search | SQLite + FTS5 | Session records, analysis cache, full-text search |

---

## 📂 Project Structure

```text
NyayaVanni/
├── backend/
│   ├── api/routes.py                  # All /api/* route definitions
│   ├── config/rate_limits.py          # Configurable SlowAPI rate limits
│   ├── data/                          # Legal corpus & FAISS index files
│   ├── middleware/                    # Upload limit, rate limit, security headers, request ID
│   ├── models/                        # Pydantic request/response & LLM schemas
│   ├── services/                      # OCR, Gemini AI, RAG, search, encryption, audit
│   └── main.py                        # FastAPI app entry point & lifespan hooks
├── frontend/
│   └── src/
│       ├── components/                # Reusable UI components
│       ├── pages/                     # Page-level route components
│       ├── contexts/                  # Global state (Theme, Language, ConversationHistory)
│       ├── hooks/                     # Custom React hooks
│       └── utils/                     # IndexedDB, graph layout & session helpers
├── extension/                         # Browser extension for on-page ToS analysis
├── docs/                              # Architecture, development, testing & FAQ guides
├── tests/                             # Backend pytest integration & unit tests
└── main.py                            # Root uvicorn entry point
```

---

## 🔄 Request Lifecycle & Middleware

FastAPI processes inbound requests through:

1. `RequestIDMiddleware` — assigns/propagates `X-Request-ID`
2. `SecurityHeadersMiddleware` — adds CSP, `X-Frame-Options`, `X-Content-Type-Options`, etc.
3. `SlowAPIMiddleware` — enforces IP-based rate limits (`rate_limit_handler` returns HTTP 429)
4. `LimitUploadSizeMiddleware` — enforces global 11 MB request body limit (HTTP 413)
5. `CORSMiddleware` — restricts origins via `FRONTEND_URL`

---

## 📡 Core API Routes

| Method | Endpoint | Request Format | Description |
|---|---|---|---|
| GET | `/` | none | Backend health check |
| GET | `/api/session` | none | Create or reuse active session cookie/token |
| POST | `/api/upload` | `multipart/form-data` | Validate and store uploaded legal document |
| POST | `/api/analyze/{document_id}` | query + optional file | Run OCR, RAG, classification, knowledge graph & Gemini analysis |
| POST | `/api/analyze-text` | `application/json` | Analyze raw text directly (browser extension / text flow) |
| POST | `/api/chat/{document_id}` | `application/json` | Stream document-grounded chat response |
| POST | `/api/chat/general` | `application/json` | General Indian legal Q&A chat |
| GET | `/api/chat/stream` | query params | Stream chat tokens via Server-Sent Events (SSE) |
| POST | `/api/diff-analysis` | `multipart/form-data` | Compare two document versions for legal risk differences |
| POST | `/api/generate-document` | `application/json` | Generate a downloadable NDA PDF |
| GET | `/api/search` | query params | Session-scoped SQLite FTS5 full-text search with PII redaction |
| DELETE | `/api/documents/{document_id}` | none | Delete document, cached analysis, and search index entry |
| POST | `/api/contact` | `application/json` | Submit contact form inquiry |

---

## 🔐 Security Design

- `GEMINI_API_KEY` and `DOCUMENT_ENCRYPTION_KEY` are stored only in `backend/.env` — never exposed to the frontend
- Uploaded documents are validated by extension, size (10 MB file cap / 11 MB request body cap), and magic bytes
- All document and search endpoints require a valid session (`session_id` cookie or `X-Session-Id` header) and enforce document ownership
- Prompt inputs are wrapped in delimiter tags with system instructions isolated from untrusted user text

---

## ⚙️ Environment Configuration

Backend (`backend/.env`):
```env
GEMINI_API_KEY=your_gemini_api_key
FRONTEND_URL=http://localhost:5173
```

Frontend (`frontend/.env`):
```env
VITE_API_URL=http://localhost:8000
```
