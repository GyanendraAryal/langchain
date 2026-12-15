from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
# Python Programming

Introduction to Python.

## Variables and Data Types

Variables store data.

### Numeric Types

Integers and floats.

### Sequence Types

Strings, lists, and tuples.

## Control Flow

Controls program execution.
"""
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.MARKDOWN,
    chunk_size=40,
    chunk_overlap=4,
)

chunks = splitter.split_text(text)
print(f"{len(chunks)} chunks available.")
for index, chunk in enumerate(chunks, start=1):
    print(f"{index}'s chunk {chunk}")
