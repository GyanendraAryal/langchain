from langchain_huggingface import HuggingFaceEmbeddings
from langchain_experimental.text_splitter import SemanticChunker
from dotenv import load_dotenv

embeddings = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

load_dotenv()

text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=2,
)

sample = """
# Agriculture

Agriculture is one of the oldest and most important industries in the world. Farmers grow crops such as rice, wheat, maize, and vegetables to provide food for communities. Modern farming increasingly uses technology to improve productivity and reduce waste.

# Medicine and Healthcare

Healthcare focuses on preventing diseases, diagnosing medical conditions, and providing treatment to patients. Hospitals, clinics, laboratories, and public health organizations work together to improve community health.

# Finance and Banking

Finance involves managing money, investments, assets, and financial risks. Individuals use financial planning to manage income, expenses, savings, and future goals. Businesses rely on financial management to maintain operations and support growth.
"""

docs = text_splitter.create_documents([sample])
print(len(docs))
for index, doc in enumerate(docs, start=0):
    print(docs[index].page_content)
