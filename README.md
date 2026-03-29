# Yenn – AI Chatbot App (Flutter + FastAPI + Ollama + RAG)

Yenn is a full-stack AI chatbot system consisting of a **Flutter mobile application** and a **FastAPI backend**, designed to run AI models locally using Ollama and support document-based conversations using Retrieval-Augmented Generation (RAG).

The project focuses on creating a **self-hosted, extensible, and modular AI assistant** with real-time chat, document uploads, and customizable backend connectivity.

---

## 🚀 Features

### 📱 Flutter Mobile App

* Clean chatbot interface
* Connect to custom backend (local or remote)
* Chat with AI models
* Model selection support
* Persistent settings (saved backend URL)
* File upload support (for RAG)
* Markdown rendering for responses

### ⚙️ FastAPI Backend

* REST API for chat and document handling
* Ollama integration (local LLM execution)
* RAG pipeline for document-based responses
* Embedding + vector storage using ChromaDB
* Modular architecture for scalability
* Streaming-ready response design

---

## 🧠 System Architecture

```text
Flutter App  --->  FastAPI Backend  --->  Ollama (LLM)
                         |
                         ---> Embeddings (Sentence Transformers)
                         |
                         ---> Vector DB (ChromaDB)
                         |
                         ---> Uploaded Documents
```

---

## 🏗️ Project Structure

```text
.
├── flutter_app/        # Flutter frontend
│   ├── lib/
│   ├── assets/
│   ├── android/
│   ├── ios/
│   └── pubspec.yaml
│
├── backend/            # FastAPI backend
│   ├── api/            # API routes
│   ├── core/           # Core logic (Ollama, streaming)
│   ├── rag/            # RAG pipeline (chunking, retrieval)
│   ├── documents/      # File processing
│   ├── web/            # Optional web UI
│   ├── db/             # Local storage (ignored in git)
│   ├── main.py         # Entry point
│   └── requirements.txt
│
├── README.md
└── .gitignore
```

---

## 🛠️ Tech Stack

### Frontend

* Flutter (Dart)
* HTTP package
* Shared Preferences
* File Picker
* Markdown rendering

### Backend

* FastAPI
* Ollama (local LLM runtime)
* ChromaDB (vector database)
* Sentence Transformers (embeddings)
* Python

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/yenn.git
cd yenn
```

---

### 2️⃣ Backend Setup

```bash
cd backend

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # Linux/Mac

pip install -r requirements.txt
```

Run the server:

```bash
uvicorn backend.main:app --reload
```

Backend will run at:

```
http://127.0.0.1:8000
```

---

### 3️⃣ Flutter App Setup

```bash
cd flutter_app

flutter pub get
flutter run
```

---

## 🔐 Environment Variables

Create a `.env` file inside the `backend/` folder:

```env
OLLAMA_URL=http://localhost:11434
DEFAULT_MODEL=gemma3:12b
API_KEY=your_api_key_here
BOT_PERSONA=anime_maid
UPLOAD_DIR=db/uploads
CHROMA_DIR=db/chroma_store
```

⚠️ Do NOT upload `.env` to GitHub.

---

## 📡 API Endpoints (Overview)

| Endpoint     | Description                  |
| ------------ | ---------------------------- |
| `/health`    | Server health check          |
| `/chat`      | Chat with AI model           |
| `/upload`    | Upload documents             |
| `/documents` | Manage uploaded files        |
| `/models`    | List available Ollama models |

---

## 📂 RAG Pipeline Overview

1. Upload document
2. Chunk text into smaller parts
3. Convert chunks into embeddings
4. Store in ChromaDB
5. Retrieve relevant chunks during query
6. Send context + prompt to LLM

---

## 📱 App Flow

1. User sets backend URL
2. Selects or loads AI model
3. Sends message
4. Backend processes:

   * Optional RAG retrieval
   * Sends to Ollama
5. Response displayed in chat UI

---

## ⚠️ Important Notes

* This project runs **fully locally** (no external API required)
* Ollama must be installed and running
* Large models may require high RAM/VRAM
* Backend storage folders (`db/`) are ignored in Git

---

## 🧪 Future Improvements

* Streaming responses in Flutter UI
* Authentication system (JWT)
* Multi-user support
* Voice input/output
* Better UI/UX animations
* Cloud deployment support

---

## 📸 Screenshots

*Add your app screenshots here*

---

## 📦 Release

APK builds can be found under GitHub Releases.

---

## 📜 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* Ollama for local LLM execution
* FastAPI for backend framework
* Flutter for cross-platform UI
* ChromaDB for vector storage

---

## 👨‍💻 Author

Developed by **ABDUL HANAN ASIF**

---
