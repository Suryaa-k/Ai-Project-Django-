# Phase 1 — Ingestion

RAG starts with data. `loader.py` reads every non-empty `.md` and `.txt` file
inside the top-level `knowledge/` folder. There is no upload screen: to add
knowledge, place a file in that folder and rerun the program.

Run from the project root:

```bash
python3 phases/phase_01_ingestion/run_phase_01.py
```

At this point there is no chunking, search, or AI call. The program only knows
how to turn files into `Document` objects.
