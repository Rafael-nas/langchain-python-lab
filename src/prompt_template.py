from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

load_dotenv(Path(__file__).parent.parent / ".env")

client = ChatOpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

template = """
Explique o assunto abaixo para um estudante de tecnologia.

Assunto: {tema}

Responda em no máximo 5 linhas.
"""

tema = input("Digite um tema: ")

prompt = template.format(
    tema=tema
)

response = client.invoke(
    input=prompt
)

print(response.content)