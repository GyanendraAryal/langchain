from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document

folder_path = Path("/Users/ganendraaryal/Desktop/Projects/Langchain/day1")

docs = []

for pdf_file in folder_path.glob("*.pdf"):
    reader = PdfReader(pdf_file)

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        docs.append(
            Document(
                page_content=text,
                metadata={
                    "source": str(pdf_file),
                    "page": page_number,
                },
            )
        )

print("Total docs: ", len(docs))
if docs:
    print(docs[0].page_content)
    print(docs[0].metadata)
