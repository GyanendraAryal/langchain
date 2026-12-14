# Old
# from langchain_community.document_loaders import TextLoader, PyPDFLoader

# New
from pathlib import Path
from langchain_core.documents import Document

# Single text file
text = Path("ai.txt").read_text(encoding="utf-8")
docs = [Document(page_content=text, metadata={"source": "ai.txt"})]

# Entire folder of .txt files
folder_docs = [
    Document(page_content=p.read_text(encoding="utf-8"), metadata={"source": str(p)})
    for p in Path("./my_docs").rglob("*.txt")
]


# print(len(docs))
# print(type(docs))
# print(docs[0].page_content)
# print(docs[0].metadata)
