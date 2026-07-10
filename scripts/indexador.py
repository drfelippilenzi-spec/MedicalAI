from pathlib import Path
from sentence_transformers import SentenceTransformer
import chromadb
from tqdm import tqdm
import uuid

BASE = Path.home() / "MedicalAI"

PASTA_MD = BASE / "knowledge_md"
DB = BASE / "vectordb"

modelo = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)

cliente = chromadb.PersistentClient(path=str(DB))

try:
    cliente.delete_collection("medical")
except:
    pass

colecao = cliente.create_collection("medical")


def dividir_texto(texto, tamanho=600, sobreposicao=100):

    partes = []

    inicio = 0

    while inicio < len(texto):

        fim = inicio + tamanho

        partes.append(texto[inicio:fim])

        inicio += tamanho - sobreposicao

    return partes


arquivos = list(PASTA_MD.glob("*.md"))

for arquivo in tqdm(arquivos):

    texto = arquivo.read_text(encoding="utf-8")

    titulo = arquivo.stem.upper()

    chunks = dividir_texto(texto)

    documentos = []

    embeddings = []

    metadados = []

    ids = []

    for i, chunk in enumerate(chunks):

        texto_indexado = f"""
TITULO: {titulo}

ARQUIVO: {arquivo.name}

{chunk}
"""

        documentos.append(texto_indexado)

        embeddings.append(modelo.encode(texto_indexado).tolist())

        ids.append(str(uuid.uuid4()))

        metadados.append({

            "arquivo": arquivo.name,

            "titulo": titulo,

            "chunk": i

        })

    colecao.add(

        ids=ids,

        documents=documentos,

        embeddings=embeddings,

        metadatas=metadados

    )

print("INDEXAÇÃO CONCLUÍDA")
