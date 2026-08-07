import chromadb

client = chromadb.PersistentClient(
    path="./data/chroma"
)

collection = client.get_or_create_collection(
    name="estudos"
)

collection.add(
    documents=[
        "Java é uma linguagem orientada a objetos.",
        "Spring Boot é um framework Java.",
        "Azure é uma plataforma de cloud computing."
    ],
    ids=["1", "2", "3"]
)

resultado = collection.query(
    query_texts=["Framework para Java"],
    n_results=2
)

print(resultado)

