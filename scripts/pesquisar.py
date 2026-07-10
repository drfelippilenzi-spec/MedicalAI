from pathlib import Path
import sys

import chromadb
from sentence_transformers import SentenceTransformer

BASE = Path.home() / "MedicalAI"
DB = BASE / "vectordb"

modelo = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

cliente = chromadb.PersistentClient(path=str(DB))
colecao = cliente.get_collection("medical")

if len(sys.argv) < 2:
    print("\nUso:")
    print('python pesquisar.py "sua pergunta"\n')
    sys.exit()

pergunta = " ".join(sys.argv[1:])

embedding = modelo.encode([pergunta]).tolist()[0]

resultado = colecao.query(
    query_embeddings=[embedding],
    n_results=5
)

print("\n==============================")
print("RESULTADOS")
print("==============================\n")

docs = resultado["documents"][0]
metadados = resultado["metadatas"][0]
distancias = resultado["distances"][0]

for i in range(len(docs)):

    print("=" * 80)
    print(f"Arquivo : {metadados[i]['arquivo']}")
    print(f"Chunk   : {metadados[i]['chunk']}")
    print(f"Score   : {distancias[i]:.4f}")
    print("-" * 80)
    print(docs[i][:1200])
    print()
