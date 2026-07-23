# Phase 2 — Chunking

This phase adds `chunker.py`. A whole document may contain several ideas, so it
is split into 100-word windows. Neighboring windows share 20 words; that
overlap reduces the chance that an idea is lost at a chunk boundary.

Run:

```bash
python3 phases/phase_02_chunking/run_phase_02.py
```

Notice that all Phase 1 files are still present and unchanged. Phase 2 only
adds the chunker, this explanation, and a new runner.
