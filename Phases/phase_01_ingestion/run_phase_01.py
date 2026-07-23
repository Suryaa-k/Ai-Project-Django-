"""Phase 1: inspect the files loaded from knowledge/."""

from rag_core.config import KNOWLEDGE_DIR
from rag_core.loader import load_documents


documents = load_documents()

print(f"Knowledge folder: {KNOWLEDGE_DIR}")
print(f"Loaded {len(documents)} documents:\n")

for document in documents:
    print(f"- {document.source}: {len(document.text)} characters")
