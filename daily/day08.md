# Day 8: Load Documents and Summarise Them

## Loaded Sources & Metadata
- **PDF (`data/os_notes.pdf`):** 2 documents (`total_pages: 2`, `page: 0`, `page_label: 1`)
- **TXT (`data/process_vs_thread.txt`):** 1 document (`source: data/process_vs_thread.txt`)
- **Web (`https://en.wikipedia.org/wiki/Thread_(computing)`):** 1 document (`title: Thread (computing) - Wikipedia`, `language: en`)

## Stuff vs. Map-Reduce Comparison
- **Stuff (Web page — 1.14s):** Produced a complete 5-bullet beginner summary covering definition, process containment, use cases, scheduling models (1:1, M:1, M:N), and history.
- **Map-Reduce (PDF — 1.06s):** Returned a generic fallback prompt because the synthetic `pypdf` writer output did not expose extractable text to `PyPDFLoader`, meaning `page_content` was empty.
- **Takeaway:** Stuff is faster for single short/truncated inputs up to the character cap, while Map-Reduce scales across multi-page documents once text extraction is verified.

## Project Changes
- Added `studybuddy/loaders.py` (`load_all`, `load_web`)
- Added `summarise_chain`, `summarise_stuff`, and `summarise_map_reduce` (with empty-page guard) to `studybuddy/chains.py`
- Added **Summarise my notes** sidebar action to `app.py`
- Added `day08_summarise.py` and sample files in `data/`
