from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_text_splitters import CharacterTextSplitter

reader = PdfReader("/Users/ganendraaryal/Desktop/Projects/Langchain/day1/doc.pdf")
# convert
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

print(len(docs[0].page_content))

splitter = CharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=0,
    separator="",
)
chunks = splitter.split_documents(docs)
print(type(chunks))
print(len(chunks))

for chunk in chunks:
    print(chunk.page_content)
    print(chunk.metadata)
