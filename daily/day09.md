# Day 9: Split Text and Turn It Into Embeddings

## Chunking Comparison (`data/`)
- Loaded 3 documents: `os_notes.pdf` pages 1–2 (`len=0` each) and `process_vs_thread.txt` (`len=353`).
- `chunk_size=300, overlap=60`: 2 non-empty chunks
- `chunk_size=1000, overlap=200`: 1 non-empty chunk
- `chunk_size=2000, overlap=200`: 1 non-empty chunk
- **Chosen default:** `chunk_size=1000`, `chunk_overlap=200` in `studybuddy/kb.py` (`split_docs`) so compact study notes stay together without losing context overlap on multi-page sources.

## Embeddings & Cosine Similarity
- Model: `sentence-transformers/all-MiniLM-L6-v2` via `get_embeddings()` in `studybuddy/kb.py`.
- Paste the printed 6x6 matrix and note the most surprising similarity pair here before committing.
