"""Split documents into overlapping pieces that are small enough to retrieve."""

from dataclasses import dataclass

from .loader import Document


@dataclass(frozen=True)
class Chunk:
    id: str
    source: str
    text: str


def chunk_documents(
    documents: list[Document], chunk_size: int = 100, overlap: int = 20
) -> list[Chunk]:

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be at least 0 and smaller than chunk_size")

    chunks = []
    step = chunk_size - overlap

    for document in documents:
        words = document.text.split()
        for number, start in enumerate(range(0, len(words), step), start=1):
            window = words[start : start + chunk_size]
            if not window:
                continue

            chunks.append(
                Chunk(
                    id=f"{document.source}::chunk-{number}",
                    source=document.source,
                    text=" ".join(window),
                )
            )

            if start + chunk_size >= len(words):
                break

    return chunks


# ---------------------------------------------------------------------------
# OPTIONAL PREBUILT TOOL ALTERNATIVE: tiktoken + LangChain text splitter
# Install: pip install tiktoken langchain-text-splitters
#
# import tiktoken
# from langchain_text_splitters import RecursiveCharacterTextSplitter
#
# # tiktoken performs real model tokenization instead of Python's text.split().
# encoding = tiktoken.get_encoding("cl100k_base")
# token_ids = encoding.encode(documents[0].text)
# original_text = encoding.decode(token_ids)
#
# # This splitter measures chunk size and overlap in tokens, not words.
# tool_splitter = RecursiveCharacterTextSplitter.from_tiktoken_encoder(
#     encoding_name="cl100k_base",
#     chunk_size=100,
#     chunk_overlap=20,
# )
# tool_chunks = tool_splitter.create_documents(
#     [document.text for document in documents],
#     metadata=[{"source": document.source} for document in documents],
# )
# ---------------------------------------------------------------------------
