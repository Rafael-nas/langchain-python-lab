from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(Path(__file__).parent.parent / ".env")

embeddings = OpenAIEmbeddings(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_EMBEDDING_API_KEY"),
    model="text-embedding-3-small"
)

vector_store = Chroma(
    collection_name="estudos",
    embedding_function=embeddings,
    persist_directory="./data/chroma"
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 1}
)

docs = retriever.invoke(
    "Framework Java"
)

for doc in docs:
    print(doc.page_content)