import os
from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

USER_AGENT = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"

loader = WebBaseLoader("https://www.langchain.com/")
docs = loader.load()
model = ChatOpenAI(model="gpt-6-luna")
parser = StrOutputParser()
prompt = PromptTemplate(
    template="Answer the following \n{question} from the following {text}",
    input_variables=["question", "text"],
)

chain = prompt | model | parser
results = chain.stream({"question": "What is langchain?", "text": docs[0].page_content})

for chunk in results:
    print(chunk, end="", flush=True)
