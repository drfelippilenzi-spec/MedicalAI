import chromadb
from sentence_transformers import SentenceTransformer

modelo = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

client = chromadb.PersistentClient(path="vectordb")

collection = client.get_collection("medical")


def buscar_contexto(pergunta, n=8):

    embedding = modelo.encode(pergunta).tolist()

    resultado = collection.query(
        query_embeddings=[embedding],
        n_results=n
    )

    documentos = resultado["documents"][0]

    return "\n\n".join(documentos)