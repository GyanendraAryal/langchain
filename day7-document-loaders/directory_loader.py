from pathlib import Path
from langchain_community.document_loaders import (
    DirectoryLoader,
    TextLoader,
    PyPDFLoader,
)

target_location = Path(__file__).resolve().parent.parent / "day1"

loader = DirectoryLoader(
    str(target_location),
    glob="**/*.pdf",
    loader_cls=PyPDFLoader,
)
# print(len(docs))
# print(docs)
docs = loader.lazy_load()
for document in docs:
    print(document.metadata)
