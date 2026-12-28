from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader


def load_all(folder: str = "data"):
    base = Path(folder)
    docs = []
    if not base.exists():
        return docs
    for path in sorted(base.iterdir()):
        if path.suffix.lower() == ".pdf":
            docs.extend(PyPDFLoader(str(path)).load())
        elif path.suffix.lower() == ".txt":
            docs.extend(TextLoader(str(path), encoding="utf-8").load())
    return docs


def load_web(url: str):
    return WebBaseLoader(url).load()
