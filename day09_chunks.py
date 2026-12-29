import numpy as np
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

docs = load_all("data")
print(f"Loaded {len(docs)} docs from data/")
for i, d in enumerate(docs):
    print(f"  [{i}] len={len(d.page_content)} meta={d.metadata}")

for size in (300, 1000, 2000):
    overlap = min(200, size // 5)
    chunks = split_docs(docs, chunk_size=size, chunk_overlap=overlap)
    non_empty = [c for c in chunks if c.page_content.strip()]
    sample = non_empty[0].page_content[:120].replace("\n", " ") if non_empty else "<EMPTY>"
    print(f"\nchunk_size={size}, overlap={overlap} -> total={len(chunks)}, non_empty={len(non_empty)}")
    print(f"  sample: {sample}")

emb = get_embeddings()
sentences = [
    "Processes have isolated memory spaces while threads share heap memory.",
    "Mutexes and semaphores coordinate concurrent threads to prevent race conditions.",
    "Context switching saves and restores CPU registers between tasks.",
    "Baking sourdough bread requires fermentation time and oven steam.",
    "Monsoon rains in southern India replenish reservoirs for agriculture.",
    "Filing annual tax returns before the deadline avoids late penalties.",
]
labels = ["OS1", "OS2", "OS3", "MISC1", "MISC2", "MISC3"]

vecs = np.array(emb.embed_documents(sentences), dtype=np.float32)
norms = np.linalg.norm(vecs, axis=1, keepdims=True)
sim = (vecs @ vecs.T) / (norms @ norms.T)

print("\nCosine Similarity Matrix:")
print("       " + " ".join(f"{l:>6}" for l in labels))
for r_label, row in zip(labels, sim):
    print(f"{r_label:<7}" + " ".join(f"{v:6.3f}" for v in row))
