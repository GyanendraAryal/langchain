import wikipedia
from langchain_community.retrievers import WikipediaRetriever

wikipedia.set_user_agent(
    "LangChainStudyApp/1.0 (https://github.com; contact@example.com)"
)

# Use WikipediaRetriever (matching the import on line 2)
retriever = WikipediaRetriever(
    top_k_results=2,
    lang="en",
)

docs = retriever.invoke("Artificial Intelligence")

for i, doc in enumerate(docs, start=1):
    print(f"--- Document {i} ---")
    print(doc.page_content[:200])
