from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(Path(__file__).parent.parent / ".env")

client = OpenAIEmbeddings(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_EMBEDDING_API_KEY"),
    model="text-embedding-3-small"
)


resultado = client.embed_query(
    "LangChain é um framework para aplicações com LLMs"
)

print(resultado[:10])
print(f"Dimensão do vetor: {len(resultado)}")