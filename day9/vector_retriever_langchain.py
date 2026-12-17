from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams

embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

documents = [
    Document(
        page_content=(
            "Machine learning is a subset of AI that lets systems learn"
            " patterns from data."
        ),
        metadata={"topic": "ai"},
    ),
    Document(
        page_content=(
            "Deep learning uses multi-layered neural networks to model complex"
            " patterns."
        ),
        metadata={"topic": "ai"},
    ),
    Document(
        page_content=(
            "Vector databases store high-dimensional embeddings for fast"
            " semantic search."
        ),
        metadata={"topic": "databases"},
    ),
    Document(
        page_content=(
            "Python is a popular programming language for data science and"
            " backend APIs."
        ),
        metadata={"topic": "programming"},
    ),
]
# Creates an ephemeral, in-memory Qdrant vector database instance stored entirely in your computer's RAM rather than on disk or a remote server.
client = QdrantClient(":memory:")
client.create_collection(
    collection_name="study_notes",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE),
)

vector_store = QdrantVectorStore(
    client=client,
    collection_name="study_notes",
    embedding=embeddings,
)

vector_store.add_documents(documents)

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 2},
)

docs = retriever.invoke("What is machine learning??")

for i, doc in enumerate(docs, start=1):
    print(f"Document {i}")
    print(doc.page_content)
    print(doc.metadata)
