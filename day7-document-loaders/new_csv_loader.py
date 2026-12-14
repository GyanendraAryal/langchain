import csv
from langchain_core.documents import Document

docs = []

with open("students_2000.csv", mode="r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row_number, row in enumerate(reader, start=1):
        content = "\n".join(f"{key}:{value}" for key, value in row.items())
    docs.append(
        Document(
            page_content=content,
            metadata={"source": "students_2000.csv", "row": row_number},
        )
    )
print("Total docs: ", len(docs))
if docs:
    print(docs[0].page_content)
    print(docs[0].metadata)
