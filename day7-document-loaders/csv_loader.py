from pathlib import Path
from langchain_community.document_loaders import CSVLoader

target_path = Path(__file__).resolve().parent

loader = CSVLoader(file_path="students_2000.csv")
data = loader.lazy_load()
# print(len(data))
for doc in data:
    print(doc)[0]
