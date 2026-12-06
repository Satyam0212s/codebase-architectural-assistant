from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import Language, RecursiveCharacterTextSplitter


EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
SUPPORTED = {".py": Language.PYTHON, ".java": Language.JAVA}
SKIP_DIRS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules",
    "target", "build", "dist", ".chroma",
}


def index_repository(root_path: str, persist_dir: str = ".chroma") -> int:
    root = Path(root_path).expanduser().resolve()
    if not root.is_dir():
        raise ValueError(f"Folder not found: {root}")

    documents = []
    for file_path in root.rglob("*"):
        if not file_path.is_file() or file_path.suffix.lower() not in SUPPORTED:
            continue
        if any(part in SKIP_DIRS for part in file_path.parts):
            continue
        if file_path.stat().st_size > 1_000_000:
            continue

        source = file_path.read_text(encoding="utf-8", errors="replace")
        splitter = RecursiveCharacterTextSplitter.from_language(
            language=SUPPORTED[file_path.suffix.lower()],
            chunk_size=1200,
            chunk_overlap=150,
            add_start_index=True,
        )
        relative_path = file_path.relative_to(root).as_posix()
        docs = splitter.create_documents(
            [source],
            metadatas=[{"path": relative_path, "language": file_path.suffix[1:]}],
        )

        for doc in docs:
            start = int(doc.metadata.get("start_index", 0))
            doc.metadata["start_line"] = source.count("\n", 0, start) + 1
            doc.metadata["end_line"] = (
                doc.metadata["start_line"] + doc.page_content.count("\n")
            )
        documents.extend(docs)

    if not documents:
        raise ValueError("No Python (.py) or Java (.java) files found.")

    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    # Replace the prior index so removed or changed files do not leave stale chunks.
    try:
        Chroma(
            collection_name="codebase",
            persist_directory=persist_dir,
            embedding_function=embeddings,
        ).delete_collection()
    except Exception:
        pass

    store = Chroma(
        collection_name="codebase",
        persist_directory=persist_dir,
        embedding_function=embeddings,
    )
    store.add_documents(documents)
    return len(documents)


def open_index(persist_dir: str = ".chroma") -> Chroma:
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return Chroma(
        collection_name="codebase",
        persist_directory=persist_dir,
        embedding_function=embeddings,
    )