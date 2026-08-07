from dotenv import load_dotenv
from pathlib import Path

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

from openai import OpenAI

import os

load_dotenv(Path(__file__).parent.parent / ".env")

# GPT
llm = OpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY")
)

deployment = os.getenv(
    "AZURE_OPENAI_DEPLOYMENT_NAME"
)

# Embeddings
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
    search_kwargs={"k": 2}
)

pergunta = input("Pergunta: ")

docs = retriever.invoke(pergunta)

contexto = "\n\n".join(
    doc.page_content
    for doc in docs
)

prompt = f"""
Responda usando somente o contexto.

Contexto:
{contexto}

Pergunta:
{pergunta}
"""

response = llm.responses.create(
    model=deployment,
    input=prompt
)

print("\nResposta:")
print(response.output_text)