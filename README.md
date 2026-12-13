# NyayaVanni ⚖️  
### AI-Powered Legal Document Intelligence Platform

<p align="center">
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/React-Frontend-61DAFB?style=for-the-badge&logo=react&logoColor=black" />
  <img src="https://img.shields.io/badge/Gemini-AI-orange?style=for-the-badge&logo=google&logoColor=white" />
  <img src="https://img.shields.io/badge/TailwindCSS-Styling-38BDF8?style=for-the-badge&logo=tailwindcss&logoColor=white" />
  <img src="https://img.shields.io/badge/Open%20Source-GSSoC%202026-purple?style=for-the-badge" />
  <img src="https://img.shields.io/github/license/choudharyms/NyayaVanni?style=for-the-badge" />
  <img src="https://github.com/choudharyms/NyayaVanni/actions/workflows/ci.yml/badge.svg" />
</p>

<p align="center">
  <b>Understand complex legal documents in seconds using AI.</b>
  <br/>
  Upload contracts, notices, agreements, or scanned legal files and receive intelligent legal insights, OCR-powered extraction, clause analysis, and AI-generated explanations.
</p>

---

# 📑 Table of Contents

- [✨ Features](#features)
- [🖼️ Screenshots](#screenshots)
- [🛠️ Tech Stack](#tech-stack)
- [📂 Project Structure](#project-structure)
- [⚙️ Installation & Setup](#installation--setup)
- [🧪 Frontend Validation](#frontend-validation)
- [🔑 Environment Variables](#environment-variables)
- [📡 API Endpoints](#api-endpoints)
- [🔍 OCR Workflow](#ocr-workflow)
- [⚠️ OCR Failure Protection](#ocr-failure-protection)
- [🤝 Contributing](#contributing)
- [🔒 Security & Disclaimer](#security--disclaimer)
- [🗺️ Future Roadmap](#future-roadmap)
- [🐛 Troubleshooting](#troubleshooting)
- [❤️ Contributors](#-contributors)
- [📚 Documentation](#-documentation)
- [📄 License](#-license)

---

# ✨ Features

## 📄 AI Legal Document Analysis

NyayaVanni intelligently analyzes legal documents and provides:

- Document type detection
- Key party identification
- Important dates extraction
- Simplified legal summaries
- Legal clause understanding

### 📑 Supported Document Types

- Agreements
- Contracts
- Legal notices
- Consumer complaints
- Financial/legal documents
- Scanned PDFs and images

---

## ⚖️ AI Risk Assessment

Automatically identifies:

- High-risk clauses
- Legal obligations
- Financial liabilities
- Penalty conditions
- Potential legal consequences

### ✅ Provides

- Risk severity analysis
- Recommended actions
- Easy-to-understand explanations

---

## 💬 Smart AI Legal Chat

Chat directly with uploaded legal documents.

### Example Questions

- “What are my risks in this contract?”
- “What is the termination clause?”
- “Who is liable for damages?”
- “Summarize this document.”

### ⚡ Powered By

- Gemini AI
- Context-aware legal retrieval
- RAG-based querying

---

## 🔍 OCR Support

Supports OCR for:

- Scanned PDFs
- Images
- Low-quality legal scans
- Handwritten-friendly preprocessing

### 📂 Supported Formats

- PDF
- PNG
- JPG
- JPEG

---

## 🧠 Intelligent Clause Extraction

Extracts:

- Payment clauses
- Liability clauses
- Arbitration clauses
- Termination clauses
- Legal obligations
- Penalty sections

---

## 🌙 Modern UI/UX

- Responsive design
- Clean dashboard
- Dark/Light mode support
- Beginner-friendly interface
- Fast document uploads

---

# 🖼️ Screenshots

## 📤 Document Upload Interface

<p align="center">
  <img src="screenshots/upload.png" width="900"/>
</p>

---

## 📊 AI Legal Analysis Dashboard

<p align="center">
  <img src="screenshots/dashboard.png" width="900"/>
</p>

---

## 💬 AI Legal Chat Assistant

<p align="center">
  <img src="screenshots/chat.png" width="900"/>
</p>

---

## ⚠️ Risk Assessment UI

<p align="center">
  <img src="screenshots/risk.png" width="900"/>
</p>

---

# 🛠️ Tech Stack

## 🔹 Backend

| Technology | Purpose |
|---|---|
| FastAPI | Backend framework |
| Gemini AI | AI-powered legal analysis |
| FAISS | Vector similarity search |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | OCR engine |
| Pillow | Image preprocessing |
| Python | Core backend language |

---

## 🔹 Frontend

| Technology | Purpose |
|---|---|
| React 19 | Frontend framework |
| Vite | Build tool |
| Tailwind CSS | Styling |
| Axios | API requests |
| Lucide React | Icons |

---

# 📂 Project Structure

```text
NyayaVanni/
│
├── .github/                        # GitHub templates & CI workflows
│   ├── ISSUE_TEMPLATE/             # Bug report & feature request templates
│   └── workflows/                  # GitHub Actions (backend & frontend CI)
│
├── backend/                        # FastAPI backend package
│   ├── api/routes.py               # API route definitions (/api/*)
│   ├── config/rate_limits.py       # Rate limit configuration
│   ├── data/                       # Legal corpus & FAISS index files
│   ├── middleware/                 # Rate limit, request ID, security, upload limit
│   ├── models/                     # Pydantic request, response & LLM schemas
│   ├── scripts/                    # Manual API smoke test script
│   ├── services/                   # OCR, Gemini AI, RAG, search, encryption, audit
│   ├── main.py                     # FastAPI application entry point
│   └── requirements.txt            # Python dependencies
│
├── frontend/                       # React 19 + Vite + Tailwind CSS frontend
│   ├── public/                     # Static public assets & service worker
│   └── src/                        # React source code & Vitest unit tests
│       ├── components/             # Reusable UI components
│       ├── contexts/               # React context providers (Theme, Language, History)
│       ├── hooks/                  # Custom React hooks
│       ├── pages/                  # Page-level route components
│       └── utils/                  # Helper utilities (IndexedDB, layout, session)
│
├── extension/                      # Browser extension for ToS analysis
├── docs/                           # Architecture, dev setup, testing & FAQ guides
├── designs/                        # UI/UX design files and mockups
├── screenshots/                    # Application screenshots for docs
├── tests/                          # Backend pytest integration & unit tests
│
├── main.py                         # Root uvicorn entry point (re-exports app)
├── pytest.ini                      # Pytest configuration
├── ruff.toml                       # Ruff linter configuration
├── docker-compose.yml              # Local multi-container setup
├── render.yaml                     # Render deployment configuration
├── CHANGELOG.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
└── README.md
```

---

# ⚙️ Installation & Setup

# 🖥️ Prerequisites

Before running the project install:

- Python 3.10+
- Node.js 18+
- Git
- Tesseract OCR

---

# 🔧 Backend Setup

## 1️⃣ Clone Repository

```bash
git clone https://github.com/choudharyms/NyayaVanni.git
cd NyayaVanni
```

---

## 2️⃣ Create Virtual Environment (from Repository Root)

### Windows

```bash
python -m venv backend\venv
backend\venv\Scripts\activate
```

### Linux/Mac

```bash
python3 -m venv backend/venv
source backend/venv/bin/activate
```

---

## 3️⃣ Install Dependencies

```bash
pip install -r backend/requirements.txt
```

---

## 4️⃣ Configure Environment Variables

Copy `backend/.env.example` to `backend/.env` and set your `GEMINI_API_KEY`:

```env
GEMINI_API_KEY=your_gemini_api_key
```

---

## 5️⃣ Run Backend Server

Run from the repository root so the `backend` package resolves cleanly:

```bash
uvicorn backend.main:app --reload
```

Or using the root entrypoint:

```bash
python main.py
```

Backend runs at:

```text
http://127.0.0.1:8000
```

---

# 💻 Frontend Setup

## 1️⃣ Navigate to Frontend

```bash
cd frontend
```

---

## 2️⃣ Install Dependencies

```bash
npm install
```

---

## 3️⃣ Configure Frontend Environment

Create `.env`

```env
VITE_API_URL=http://127.0.0.1:8000
```

---

## 4️⃣ Run Frontend

```bash
npm run dev
```

Frontend runs at:

```text
http://localhost:5173
```

---

# 🧪 Frontend Validation

Run these commands from the `frontend/` directory before submitting UI changes.

## 1️⃣ Install dependencies

```bash
npm install
```

## 2️⃣ Check code quality

```bash
npm run lint
```

## 3️⃣ Verify the production build

```bash
npm run build
```

## 4️⃣ Preview the built UI locally

```bash
npm run preview
```

Open the preview URL shown in the terminal and manually verify the touched UI flow.

## 5️⃣ Run UI tests

```bash
npm test -- --run
```

## Current UI test status

The frontend uses Vitest and React Testing Library for unit testing. You can run the test suite once with `npm test -- --run` (or in watch mode with `npm test`). New components should include unit tests under `frontend/src/`.

---

# 🔑 Environment Variables

## Backend `.env`

```env
GEMINI_API_KEY=your_api_key
```

---

## Frontend `.env`

```env
VITE_API_URL=http://127.0.0.1:8000
```

---

# 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| GET | `/api/session` | Create or reuse active session cookie/token |
| POST | `/api/upload` | Upload legal document (`PDF`, `PNG`, `JPG`, `JPEG`, `DOCX`) |
| POST | `/api/analyze/{document_id}` | Analyze uploaded document |
| POST | `/api/analyze-text` | Analyze raw text directly (used by browser extension) |
| POST | `/api/chat/{document_id}` | Stream chat responses with document context |
| POST | `/api/chat/general` | General Indian legal Q&A chat |
| GET | `/api/chat/stream` | Stream chat responses via Server-Sent Events (SSE) |
| POST | `/api/diff-analysis` | Compare two document versions for legal risk diffs |
| POST | `/api/generate-document` | Generate a downloadable NDA PDF |
| GET | `/api/search` | Full-text search across session documents |
| DELETE | `/api/documents/{document_id}` | Delete a document and its cached analysis |
| POST | `/api/contact` | Submit contact form inquiry |

---

# 🔍 OCR Workflow

```text
Document Upload
       ↓
PDF/Image Processing
       ↓
OCR/Text Extraction
       ↓
Text Validation
       ↓
AI Legal Analysis
       ↓
Risk Assessment & Clause Extraction
```

---

# ⚠️ OCR Failure Protection

NyayaVanni prevents AI hallucinations when OCR extraction fails.

## ✅ Validation Added

The backend now checks:

- Empty OCR output
- Extremely low text extraction
- Unreadable or corrupted documents
- Failed parsing attempts

If OCR fails:

- AI legal analysis is stopped
- Fake legal sections are NOT generated
- Users receive a clean fallback message

### Example Response

```json
{
  "status": "ocr_failed",
  "message": "Unable to extract readable text from the document."
}
```

---

# 🤝 Contributing

We welcome contributions from developers and open-source enthusiasts.

## 📌 Contribution Steps

### 1️⃣ Fork the repository

### 2️⃣ Create a new branch

```bash
git checkout -b fix/your-feature-name
```

### 3️⃣ Make your changes

### 4️⃣ Commit changes

```bash
git commit -m "fix: improve OCR validation flow"
```

### 5️⃣ Push branch

```bash
git push origin fix/your-feature-name
```

### 6️⃣ Open a Pull Request

---

# 🧹 Commit Message Convention

| Type | Example |
|---|---|
| feat | feat: add OCR confidence validation |
| fix | fix: prevent fake legal analysis |
| docs | docs: improve README formatting |
| style | style: improve dashboard UI |

---

# 🔒 Security & Disclaimer

## 🔐 Privacy Notice

- Uploaded documents are processed securely
- Sensitive legal information should be handled carefully
- Avoid uploading confidential government/legal records publicly

---

## ⚠️ AI Disclaimer

NyayaVanni provides AI-generated legal assistance for educational and informational purposes only.

It does NOT replace:

- Professional legal consultation
- Certified legal advice
- Court-approved legal interpretation

Always consult a qualified legal professional for official legal decisions.

---

# 🗺️ Future Roadmap

## 🚀 Planned Features

- Multi-language legal support
- Voice-based legal assistant
- PDF annotation support
- Case law recommendation engine
- Cloud document storage
- Advanced legal summarization
- AI-powered compliance checker
- Mobile application support

---

# 🐛 Troubleshooting

## ❌ GEMINI_API_KEY Missing

Make sure your backend `.env` contains:

```env
GEMINI_API_KEY=your_api_key
```

---

## ❌ Uvicorn Not Recognized

Activate virtual environment first from the repository root.

### Windows

```bash
backend\venv\Scripts\activate
```

Then run:

```bash
uvicorn backend.main:app --reload
```

---

## ❌ OCR Not Working

Install Tesseract OCR.

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install tesseract-ocr
```

### macOS

```bash
brew install tesseract
```

### Windows Download

https://github.com/UB-Mannheim/tesseract/wiki

After installation, add Tesseract to system PATH.

### Verify Installation

Ensure the `tesseract` executable is available in your system `PATH`, then run:

```bash
tesseract --version
```

---

## ❌ Frontend Cannot Connect to Backend

Check frontend `.env`

```env
VITE_API_URL=http://127.0.0.1:8000
```

---

# 🌟 Open Source Programs

Proudly contributing to:

- GirlScript Summer of Code (GSSoC)
- Open-source legal AI innovation

---

# ❤️ Contributors
Heartiest thanks to all the brilliant minds helping shape NyayaVanni!  Open source is all about collaboration, and this project wouldn't be where it is today without your invaluable contributions.

Big or small, your pull requests, issue reports, and feedback make a world of difference. Thank you for being a part of this journey! 💖

A huge thank you to everyone who has contributed to NyayaVanni! ❤️

<a href="https://github.com/choudharyms/NyayaVanni/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=choudharyms/NyayaVanni" />
</a>



---

# 📚 Documentation

Additional guides are organized in [`docs/`](./docs):

- [Architecture Overview](./docs/ARCHITECTURE.md)
- [Development Guide](./docs/DEVELOPMENT.md)
- [Testing Guide](./docs/TESTING.md)
- [Document Encryption Setup](./docs/ENCRYPTION_SETUP.md)
- [FAQ](./docs/FAQ.md)
- [Glossary](./docs/GLOSSARY.md)

---

# 📄 License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for more information.

---

# ⭐ Support the Project

If you found this project useful:

- ⭐ Star the repository
- 🍴 Fork the project
- 🐛 Report issues
- 🚀 Contribute improvements

---

<p align="center">
  Built with ❤️ using FastAPI, React, Gemini AI, and OCR Intelligence
</p>

