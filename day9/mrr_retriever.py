from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

docs = [
    Document(
        page_content="Machine learning is used in medical imaging to detect tumors in X-rays and MRI scans.",
        metadata={"id": 1},
    ),
    Document(
        page_content="Deep learning models help radiologists detect tumors in medical images.",
        metadata={"id": 2},
    ),
    Document(
        page_content="Machine learning powers recommendation systems on streaming and e-commerce platforms.",
        metadata={"id": 3},
    ),
    Document(
        page_content="Recommendation engines use collaborative filtering to suggest products to users.",
        metadata={"id": 4},
    ),
    Document(
        page_content="Fraud detection in banking relies on machine learning to flag suspicious transactions.",
        metadata={"id": 5},
    ),
    Document(
        page_content="Self-driving cars use machine learning for object detection and path planning.",
        metadata={"id": 6},
    ),
    Document(
        page_content="Natural language processing enables chatbots, translation, and sentiment analysis.",
        metadata={"id": 7},
    ),
]

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
vector_store = FAISS.from_documents(docs, embeddings)

query = "Machine learning applications"


def show(title, results):
    print(f"\n{title}")
    for d in results:
        print(f"  [{d.metadata['id']}] {d.page_content}")


# 1. Plain similarity search (no diversity)
similarity = vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 3})
show("Similarity (k=3)", similarity.invoke(query))

# 2. MMR with the settings from the snippet, plus fetch_k
#    fetch_k = size of the candidate pool MMR re-ranks (must be >= k)
mmr = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 3, "fetch_k": 6, "lambda_mult": 0.5},
)
show("MMR (k=3, fetch_k=6, lambda_mult=0.5)", mmr.invoke(query))

# 3. Relevance-only vs diversity-only
for lam in (1.0, 0.0):
    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 3, "fetch_k": 6, "lambda_mult": lam},
    )
    show(f"MMR (lambda_mult={lam})", retriever.invoke(query))
