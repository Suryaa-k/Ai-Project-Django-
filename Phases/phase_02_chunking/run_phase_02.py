

from rag_core.chunker import chunk_documents
from rag_core.loader import load_documents


documents = load_documents()
chunks = chunk_documents(documents)

print(f"Loaded {len(documents)} documents and created {len(chunks)} chunks.\n")

for chunk in chunks:
    preview = chunk.text[:].replace("\n", " ")
    print(f"- {chunk.id}: {preview}")
