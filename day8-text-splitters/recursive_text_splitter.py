from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

reader = PdfReader("doc.pdf")

docs = []
for page_number, page in enumerate(reader.pages, start=1):
    docs.append(
        Document(
            page_content=page.extract_text() or "",
            metadata={
                "source": "doc.pdf",
                "page": page_number,
            },
        )
    )

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
    add_start_index=1,
    separators=["\n\n", "\n", " ", ""],
)
chunks = splitter.split_documents(docs)
print(f"{len(docs)} doc's loaded.")
for chunk in chunks:
    print(chunk.page_content)
    print(chunk.metadata)
