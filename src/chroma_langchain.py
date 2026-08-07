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

vector_store.add_texts([
    """
    Java é uma linguagem orientada a objetos.
    Foi criada pela Sun Microsystems.
    """,
    """
    Spring Boot é um framework Java.
    Facilita a criação de APIs REST.
    """,
    """
    Azure é uma plataforma de cloud computing da Microsoft.
    """
])

resultado = vector_store.similarity_search(
    "Framework",
    k=1
)

for doc in resultado:
    print(doc.page_content)