import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document

url = "https://docs.langchain.com/oss/python/integrations/document_loaders"
response = requests.get(
    url,
    timeout=20,
)
response.raise_for_status()
# parse html
soup = BeautifulSoup(response.text, "html.parser")

# Extract text
content = soup.get_text(separator="\n", strip=True)

# create langchain document
docs = [
    Document(
        page_content=content,
        metadata={"source": url},
    )
]

print("Total docs: ", len(docs))
print(docs[0].page_content)
print(docs[0].metadata)
