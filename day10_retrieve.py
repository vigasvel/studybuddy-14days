from studybuddy.kb import build_index, get_retriever

store = build_index()
print("Indexed doc count:", len(store.get()["ids"]))
print("Second call count:  ", len(build_index().get()["ids"]))

questions = [
    "How is a process memory space isolated from another process?",
    "How do threads share resources inside a process?",
    "Why do threads need synchronization like locks or semaphores?",
    "What is the trade-off between creating a process and a thread?",
    "What causes race conditions in concurrent execution?",
]

print("\n--- 5-Question Retrieval Check (k=3) ---")
for q in questions:
    hits = store.similarity_search(q, k=3)
    print(f"\nQ: {q}")
    for i, doc in enumerate(hits, start=1):
        src = doc.metadata.get("source")
        page = doc.metadata.get("page", "n/a")
        preview = doc.page_content[:110].replace("\n", " ")
        print(f"  [{i}] {src} | page={page} | {preview}")

sample_q = questions[2]
print("\n--- k=2 vs k=6 (similarity) ---")
for k in (2, 6):
    docs_k = get_retriever(k=k, search_type="similarity").invoke(sample_q)
    print(f"k={k} -> returned {len(docs_k)} chunks")

print("\n--- similarity vs MMR (k=4) ---")
sim_docs = get_retriever(k=4, search_type="similarity").invoke(sample_q)
mmr_docs = get_retriever(k=4, search_type="mmr").invoke(sample_q)
print("Similarity previews:", [d.page_content[:60].replace("\n", " ") for d in sim_docs])
print("MMR previews:       ", [d.page_content[:60].replace("\n", " ") for d in mmr_docs])
