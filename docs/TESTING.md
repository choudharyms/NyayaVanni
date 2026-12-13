# TESTING.md — NyayaVanni ⚖️

A complete reference for running existing tests, understanding the test structure, and writing new tests for the NyayaVanni project.

---

## Table of Contents

1. [Testing Stack](#1-testing-stack)
2. [Folder Structure](#2-folder-structure)
3. [Prerequisites](#3-prerequisites)
4. [Running Backend Tests](#4-running-backend-tests)
5. [Running Frontend Tests & Validation](#5-running-frontend-tests--validation)
6. [Test File Overview](#6-test-file-overview)
7. [How `conftest.py` Works](#7-how-conftestpy-works)
8. [Writing New Tests](#8-writing-new-tests)
9. [Known Notes & Gotchas](#9-known-notes--gotchas)
10. [CI Testing Pipeline](#10-ci-testing-pipeline)

---

## 1. Testing Stack

| Tool | Scope | Purpose |
| --- | --- | --- |
| `pytest` | Backend | Primary test runner for all FastAPI and service tests |
| `fastapi.testclient.TestClient` | Backend | Simulates HTTP requests to the FastAPI app without a live server |
| `pytest monkeypatch` | Backend | Mocks external services (e.g. Gemini API) so tests run without real API keys |
| `vitest` + `@testing-library/react` | Frontend | Unit and accessibility tests for React components, contexts, and utilities |

---

## 2. Folder Structure

```text
NyayaVanni/
├── pytest.ini                  # Sets pythonpath = . and testpaths = tests
├── tests/                      # Backend test suite
│   ├── conftest.py             # Shared TestClient / client fixtures
│   ├── test_analyze_text.py
│   ├── test_chat.py
│   ├── test_confidence.py
│   ├── test_diff_analysis.py
│   ├── test_document_generation.py
│   ├── test_gemini_parse.py
│   ├── test_gemini_timeouts.py
│   ├── test_legal_processor.py
│   ├── test_ocr.py
│   ├── test_rate_limits.py
│   ├── test_reading_time.py
│   ├── test_search.py
│   ├── test_search_service_session_scope.py
│   ├── test_services_fixes.py
│   ├── test_sqlite_concurrency.py
│   ├── test_storage_cache.py
│   └── test_upload_body_limit_middleware.py
└── frontend/
    └── src/
        ├── accessibility.test.jsx
        ├── components/SearchBar.test.jsx
        ├── contexts/ThemeContext.test.jsx
        └── utils/graphLayout.test.js
```

---

## 3. Prerequisites

Before running backend tests, activate the backend virtual environment from the repository root and ensure `pytest` and `httpx` are installed:

```bash
# Windows
backend\venv\Scripts\activate

# Linux / macOS
source backend/venv/bin/activate

pip install -r backend/requirements.txt
pip install pytest httpx ruff
```

> **Note:** Backend tests do **not** require a real `GEMINI_API_KEY`. External API calls are mocked using `monkeypatch`.

---

## 4. Running Backend Tests

Run pytest from the **repository root** (`pytest.ini` automatically sets `pythonpath = .`):

```bash
# Run all backend tests
pytest --tb=short

# Run a specific test file
pytest tests/test_chat.py -v

# Run a specific test by name
pytest tests/test_chat.py::test_general_chat_returns_200 -v

# Stop on first failure
pytest -x
```

---

## 5. Running Frontend Tests & Validation

Run these commands from `frontend/`:

```bash
cd frontend
npm install
npm run lint
npm run build
npm test -- --run
```

For production-preview validation after building:

```bash
npm run preview
```

---

## 6. Test File Overview

### Backend (`tests/`)
- `test_analyze_text.py` — `POST /api/analyze-text` validation, session checks, and `ConfidenceService` integration
- `test_chat.py` — `POST /api/chat/general` happy path, empty-message validation, multilingual handling, and chat history
- `test_confidence.py` — `ConfidenceService.generate` unit tests with mocked Gemini embeddings
- `test_diff_analysis.py` — `POST /api/diff-analysis` upload magic-byte rejection
- `test_document_generation.py` — `POST /api/generate-document` session enforcement
- `test_gemini_parse.py` — `_parse_structured_response` JSON extraction (raw, fenced, embedded)
- `test_gemini_timeouts.py` — Gemini `DeadlineExceeded` handling across analysis, chat, classifier, and diff endpoints
- `test_legal_processor.py` — `LegalQueryOptimizer` abbreviation expansion and prompt sanitization
- `test_ocr.py` — PDF text extraction and resource cleanup
- `test_rate_limits.py` — SlowAPI rate-limiting verification (with isolated limiter resets)
- `test_reading_time.py` — `_estimate_reading_time` unit tests and endpoint output
- `test_search.py` & `test_search_service_session_scope.py` — SQLite FTS5 search, cache expiry, and session isolation
- `test_services_fixes.py` — Encryption round-trip, skew detection, privacy redaction, and case audit helpers
- `test_sqlite_concurrency.py` & `test_storage_cache.py` — SQLite concurrency policy, session-scoped analysis caching, and schema migrations
- `test_upload_body_limit_middleware.py` — `LimitUploadSizeMiddleware` chunked and `Content-Length` payload enforcement

### Frontend (`frontend/src/`)
- `accessibility.test.jsx` — Verifies form inputs and buttons have accessible names
- `components/SearchBar.test.jsx` — SearchBar rendering, typing, and clear behavior
- `contexts/ThemeContext.test.jsx` — System preference, stored theme override, and toggle persistence
- `utils/graphLayout.test.js` — Knowledge graph column layout math and empty-input handling

---

## 7. How `conftest.py` Works

`tests/conftest.py` imports `app` from `backend.main` (resolved via `pythonpath = .` in `pytest.ini`) and provides shared `client` and `test_client` fixtures backed by `fastapi.testclient.TestClient`.

> **Important:** Do not call `app.include_router()` inside `conftest.py` or test files — the router is already mounted in `backend/main.py`.

---

## 8. Writing New Tests

```python
def test_my_endpoint(test_client, monkeypatch):
    monkeypatch.setattr(
        "backend.api.routes.some_service_function",
        lambda *args, **kwargs: "mocked response",
    )

    response = test_client.post("/api/your-endpoint", json={"key": "value"})
    assert response.status_code == 200
```

Rules for new tests:
- Always mock external Gemini API calls using `monkeypatch`
- Import modules from `backend.*` (never modify `sys.path` to import top-level `main`)
- Reuse the `test_client` fixture from `conftest.py`
- Reset any global shared state (such as `limiter.reset()`) in fixtures if your test mutates it

---

## 9. Known Notes & Gotchas

- **FAISS index persistence:** A cached FAISS index may be loaded from `backend/data/faiss_index.bin`; tests should mock `retrieve_relevant_laws` when testing route handlers.
- **`google.generativeai` deprecation warning:** Emitted by upstream SDK import; tests still pass and migration to `google.genai` is tracked separately.

---

## 10. CI Testing Pipeline

CI runs automatically via `.github/workflows/ci.yml` on every push and pull request to `main`:
1. **Backend (`FastAPI — Lint & Test`)**: Python 3.11, installs `tesseract-ocr` and dependencies, runs `ruff check backend/`, and executes `pytest --tb=short`.
2. **Frontend (`React — Lint & Build`)**: Node.js 20, runs `npm ci`, `npm run lint`, and `npm run build`.

---

For local environment setup, see [DEVELOPMENT.md](./DEVELOPMENT.md).
For contribution guidelines, see [CONTRIBUTING.md](../CONTRIBUTING.md).
