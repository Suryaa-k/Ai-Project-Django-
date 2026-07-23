"""Load knowledge files from the folder configured in code."""

from dataclasses import dataclass
from pathlib import Path

from .config import KNOWLEDGE_DIR, SUPPORTED_EXTENSIONS


@dataclass(frozen=True)
class Document:
    """One source file and its text."""

    source: str
    text: str


def load_documents(folder: Path = KNOWLEDGE_DIR) -> list[Document]:
    """Read every supported file below *folder* in a stable order."""

    if not folder.exists():
        raise FileNotFoundError(f"Knowledge folder does not exist: {folder}")

    documents = []
    for path in sorted(folder.rglob("*")):
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS:
            text = path.read_text(encoding="utf-8").strip()
            if text:
                documents.append(
                    Document(source=path.relative_to(folder).as_posix(), text=text)
                )

    if not documents:
        raise ValueError(f"No .md or .txt knowledge files found in: {folder}")

    return documents


# ---------------------------------------------------------------------------
# OPTIONAL PREBUILT TOOL ALTERNATIVE: LangChain document loaders
# Install: pip install langchain-community
#
# from langchain_community.document_loaders import DirectoryLoader, TextLoader
#
# tool_documents = []
# for pattern in ("**/*.md", "**/*.txt"):
#     tool_loader = DirectoryLoader(
#         str(KNOWLEDGE_DIR),
#         glob=pattern,
#         loader_cls=TextLoader,
#         loader_kwargs={"encoding": "utf-8"},
#     )
#     tool_documents.extend(tool_loader.load())
#
# LangChain documents expose .page_content and .metadata["source"]. The active
# code above keeps a smaller Document class so the ingestion mechanics remain
# visible before introducing a framework.
# ---------------------------------------------------------------------------
