from pathlib import Path
from docx import Document
from tqdm import tqdm
import re

BASE = Path.home() / "MedicalAI"

INPUT = BASE / "knowledge"
OUTPUT = BASE / "knowledge_md"

OUTPUT.mkdir(exist_ok=True)

def limpar(texto):
    texto = texto.replace("\r", "")
    texto = re.sub(r"\n{3,}", "\n\n", texto)
    texto = re.sub(r"[ \t]+", " ", texto)
    return texto.strip()

arquivos = list(INPUT.glob("*.docx"))

print(f"\nEncontrados {len(arquivos)} documentos.\n")

for arquivo in tqdm(arquivos):

    try:
        doc = Document(arquivo)

        texto = []

        for p in doc.paragraphs:
            if p.text.strip():
                texto.append(p.text)

        conteudo = limpar("\n\n".join(texto))

        destino = OUTPUT / (arquivo.stem + ".md")

        with open(destino, "w", encoding="utf-8") as f:
            f.write(f"# {arquivo.stem}\n\n")
            f.write(conteudo)

    except Exception as e:
        print(f"Erro em {arquivo.name}: {e}")

print("\nConversão concluída.")
print(f"Arquivos salvos em: {OUTPUT}")
