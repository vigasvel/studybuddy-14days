import time
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from studybuddy.chains import summarise_map_reduce, summarise_stuff

PDF_PATH = "data/os_notes.pdf"
TXT_PATH = "data/process_vs_thread.txt"
WEB_URL = "https://en.wikipedia.org/wiki/Thread_(computing)"

pdf_docs = PyPDFLoader(PDF_PATH).load()
txt_docs = TextLoader(TXT_PATH, encoding="utf-8").load()
web_docs = WebBaseLoader(WEB_URL).load()

print("PDF:", len(pdf_docs), pdf_docs[0].metadata)
print("TXT:", len(txt_docs), txt_docs[0].metadata)
print("WEB:", len(web_docs), web_docs[0].metadata)

t0 = time.perf_counter()
web_summary = summarise_stuff(web_docs[0].page_content)
print("\n--- STUFF (WEB) ---")
print(web_summary)
print(f"Time: {time.perf_counter() - t0:.2f}s")

t1 = time.perf_counter()
pdf_summary = summarise_map_reduce(pdf_docs)
print("\n--- MAP-REDUCE (PDF) ---")
print(pdf_summary)
print(f"Time: {time.perf_counter() - t1:.2f}s")
