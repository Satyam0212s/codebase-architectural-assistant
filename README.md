# 🏗️ Codebase Architectural Assistant

**Ask questions about a codebase and get answers grounded in its source files.**

Codebase Architectural Assistant is a Streamlit mini project that uses structure-aware Retrieval-Augmented Generation (RAG) to help developers understand Python and Java repositories. It indexes code into searchable chunks, retrieves relevant excerpts for each question, and returns an answer with source file and line references.

## ✨ Features

- **Repository input:** Index a local folder or upload a repository ZIP.
- **Language-aware chunking:** Split Python and Java code with language-specific separators to preserve useful code structure.
- **Local semantic search:** Create embeddings with Hugging Face’s `all-MiniLM-L6-v2` model and store them in ChromaDB.
- **Grounded answers:** Retrieve relevant code excerpts before generating an answer.
- **Source citations:** Show file paths and line ranges to help verify answers.
- **Streamlit interface:** Use a simple web UI to index a project and ask questions.

## 🧭 How it works

```mermaid
flowchart LR
    A[Local folder or ZIP] --> B[Find supported source files]
    B --> C[Language-aware chunking]
    C --> D[Local Hugging Face embeddings]
    D --> E[(ChromaDB vector index)]
    F[User question] --> G[Similarity search]
    E --> G
    G --> H[Relevant code excerpts]
    H --> I[Groq API]
    I --> J[Answer with source citations]
```

The vector index and embeddings are stored locally in `.chroma/`. **Answer generation uses the Groq API**, which receives the question and retrieved code excerpts. This project therefore uses local embeddings and search, but is not fully offline.

## 🗂️ Project structure

```text
codebase-arch-rag/
├── app.py             # Streamlit user interface and RAG workflow
├── ingest.py          # Source discovery, chunking, embeddings, and indexing
├── llm.py             # Groq API answer generation
├── requirements.txt   # Python dependencies
├── .gitignore         # Excludes secrets and generated files
└── README.md
```

## 🚀 Setup on Windows

Open this project folder in VS Code. In its PowerShell terminal, run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual environment activation, allow scripts for **this terminal session only**, then activate:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

## 🔐 Configure the Groq API key

Create an API key in [Groq Console](https://console.groq.com/keys). In the project root, create a `.env` file and add:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `your_groq_api_key` with your actual key. Keep `.env` private; it is excluded by `.gitignore`. Never commit or share your real key.

## ▶️ Run the application

With the virtual environment active, run:

```powershell
python -m streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

1. Enter the path to a local repository **or** upload a ZIP file.
2. Select **Groq** as the answer model.
3. Select **Index repository** and wait for indexing to finish.
4. Ask a question about the indexed code.

Example questions:

- “Give me an overview of this project.”
- “Which files handle the main workflow?”
- “How does data move from input to storage?”
- “Where is authentication handled?”

## 📁 Generated data and Git

The `.chroma/` folder contains the generated local vector index. It is excluded from Git and can be recreated by indexing the repository again. The `.venv/` folder contains the local Python environment and is excluded too.

## 🔒 Privacy and limitations

- The API key stays in your local `.env` file when that file is kept out of Git.
- Retrieved source excerpts are sent to Groq for answer generation. Only index code you have permission to share with that service.
- Answers depend on the code chunks retrieved for a question. Check the cited files and line ranges, especially for security or design decisions.
- The app answers questions about the indexed repository; it is not a general-purpose coding assistant.

## 🛠️ Built with

Python · Streamlit · LangChain text splitters · Hugging Face Sentence Transformers · ChromaDB · Groq API
