"""Paths shared by every phase."""

from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
SUPPORTED_EXTENSIONS = {".md", ".txt"}
