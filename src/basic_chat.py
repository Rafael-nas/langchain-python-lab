from dotenv import load_dotenv
from pathlib import Path
from openai import OpenAI
import os

load_dotenv(Path(__file__).parent.parent / ".env")

client = OpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")

print("Digite 'sair' para encerrar.")

while True:
    pergunta = input("\nVocê: ")

    if pergunta.lower() == "sair":
        break

    resposta = client.responses.create(
        model=deployment,
        input=pergunta
    )

    print(f"\nIA: {resposta.output_text}")