# Day 10: Vector Stores and Retrievers

## Index Setup
- Persisted Chroma store at `./chroma_db` (`chroma_db/` added to `.gitignore`), collection `studybuddy`.
- Completed `build_index()` (idempotent guard via `store.get(limit=1).get("ids")`) and `get_retriever()` in `studybuddy/kb.py`.
- Indexed chunks: `1` on first call, `1` on second call (`data\process_vs_thread.txt`; `data\os_notes.pdf` had 0 extracted characters).

## 5-Question Retrieval Check (k=3)
| Question | Top Source | Page | Relevant | Notes |
| --- | --- | --- | --- | --- |
| How is a process memory space isolated from another process? | `data\process_vs_thread.txt` | n/a | Yes | Matches own memory space note |
| How do threads share resources inside a process? | `data\process_vs_thread.txt` | n/a | Yes | Matches shared memory space note |
| Why do threads need synchronization like locks or semaphores? | `data\process_vs_thread.txt` | n/a | Yes | Matches synchronization note |
| What is the trade-off between creating a process and a thread? | `data\process_vs_thread.txt` | n/a | Yes | Isolation vs. concurrency overhead |
| What causes race conditions in concurrent execution? | `data\process_vs_thread.txt` | n/a | Yes | Shared state without synchronization |

## k=2 vs. k=6 and Similarity vs. MMR
- `k=2` vs. `k=6`: Both returned `1` chunk because `./chroma_db` currently holds `1` non-empty chunk.
- Similarity vs. MMR (`k=4`): Both returned the same single chunk; diversity differences require multi-chunk or text-extractable PDF notes.
