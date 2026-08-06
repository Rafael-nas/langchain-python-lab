from dotenv import load_dotenv
from pathlib import Path
from langchain_openai import ChatOpenAI
from pypdf import PdfReader
import os

load_dotenv(Path(__file__).parent.parent / ".env")

reader = PdfReader(
    "docs/documento.pdf"
)

text = ""

for page in reader.pages:
    text += page.extract_text()

client = ChatOpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
)
    

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

print("Digite 'sair' para encerrar.")

history = [
    {
        "role": "system",
        "content": """
        Você é um especialista em Python,
        Azure e IA Generativa.
        Responda em português.
        """
    }
]


while True:
    question = text + "\n\n" + input("Você: ")

    if question.lower() == "sair":
            break

    history.append({
        "role": "user",
        "content": question
    })

    response = client.invoke(
        input=history
    )

    answer = response.content

    print(f"IA: {answer}")

    history.append({
        "role": "assistant",
        "content": answer
    })