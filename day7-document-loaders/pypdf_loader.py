# # from langchain_community.document_loaders import PyPDFLoader

# # loader = PyPDFLoader("Python.pdf")

# # docs = loader.load()
# # print(len(docs))
# # print(docs[0].metadata)
# # print(docs[0].page_content)

# from pathlib import Path
# from langchain_docling import DoclingLoader

# target_path = Path(__file__).resolve().parent.parent / "day1"

# loader = DoclingLoader(file_path="doc.pdf")
# docs = loader.lazy_load()
# for doc in docs:
#     print(doc, end="", flush=True)

from langchain_core.document_loaders import PyPDFLoader
from pathlib import Path

target_path = Path(__file__).resolve().parent.parent / "day1"


loader = PyPDFLoader("doc.pdf")

# Extract PDF pages into Documents
docs = loader.load()

# Display results
print("Total pages:", len(docs))
print("Document type:", type(docs))
print("First page content:")
print(docs[0].page_content)
print("Metadata:")
print(docs[0].metadata)
