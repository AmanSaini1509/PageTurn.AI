# PageTurn.AI — Multi-Agent Manuscript Analysis Platform

PageTurn.AI is an asynchronous, multi-agent AI platform that processes novel-length manuscripts to produce deep structure, pacing, style/editing, and publication-grade critic analysis. 

The project consists of two core components:
1. **Node.js Express API Backend (`src/`)**: Manages authentication, file uploads to Cloudinary, task orchestration via BullMQ and Redis, and serves endpoints.
2. **Python AI Worker (`ai_worker/`)**: Exposes a FastAPI endpoint running a stateful **LangGraph** workflow that manages multiple LLM agents (Ingestion, Metadata, Structure, Editing, Critic, and Finalizer) powered by Google Gemini.

---

## 🛠️ One-Time Setup Instructions

Before running the application, developers must initialize dependencies and environment files.

### 1. Root & Node.js API Setup
In the root directory of the project:

```bash
# 1. Install Node.js dependencies
npm install

# 2. Create the Node.js environment file
cp .env.example .env
```
Open `.env` and fill in your MongoDB, Redis, and Cloudinary API credentials.

---

### 2. Python AI Worker Setup

Navigate to the `ai_worker` directory to initialize the Python environment.

#### Option A: Using Standard Python `venv` & `pip`
```bash
cd ai_worker

# 1. Create the virtual environment
python -m venv .venv

# 2. Activate the virtual environment
# On Windows (Powershell):
.venv\Scripts\Activate.ps1
# On macOS/Linux:
source .venv/bin/activate

# 3. Install requirements
pip install -r requirement.txt

# 4. Create the Python environment file
cp .env.example .env
```

#### Option B: Using `uv` (Recommended / Fast)
If you have [uv](https://github.com/astral-sh/uv) installed:
```bash
cd ai_worker

# Create environment and sync dependencies
uv venv
uv pip install -r requirement.txt

# Create the Python environment file
cp .env.example .env
```

Open `ai_worker/.env` and add your `GOOGLE_API_KEY` (Gemini API key) and MongoDB configuration.

---

## 🚀 Running the Project (Unified Commands)

Once both the Node.js dependencies and the Python virtual environment are initialized, you can start **both** servers simultaneously from the root directory using a single command:

### On Windows
```bash
npm run dev
```

### On macOS / Linux
```bash
npm run dev:unix
```

This uses the `concurrently` package to start:
* The Express server at `http://localhost:5000` (auto-reloads on edits)
* The FastAPI worker at `http://localhost:8000` (auto-reloads on edits)

---

## 📂 Project Structure

```
perfect/
├── src/                    # Node.js API Backend
│   ├── config/             # DB, BullMQ, Cloudinary configs
│   ├── controllers/        # Route controllers
│   ├── middlewares/        # JWT auth, role validation
│   ├── models/             # Mongoose schemas (Job, Manuscript, Analysis, User)
│   ├── routes/             # Express API routes
│   └── workers/            # BullMQ background workers (manuscriptWorker.js)
├── ai_worker/              # Python LangGraph Worker
│   ├── agents/             # Agent Node Logic (Ingestion, Critic, Editing, etc.)
│   ├── graph/              # LangGraph Workflow and State setup
│   ├── prompts/            # System Prompts
│   ├── schemas/            # Pydantic schemas (Metadata, Editing, Structure, Critic)
│   ├── services/           # DB, PDF parsing, Vector store, Gemini integrations
│   └── app.py              # FastAPI application server
├── package.json            # Node project configuration & startup scripts
└── README.md               # Setup and execution guide
```
