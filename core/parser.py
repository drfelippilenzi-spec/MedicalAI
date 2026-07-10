import re


MAPA = {
    "sexo": "sexo",
    "idade": "idade",
    "peso": "peso",
    "altura": "altura",

    "ao": "ao",
    "aorta": "ao",

    "ae": "ae",
    "átrio esquerdo": "ae",

    "ddve": "ddve",
    "dsve": "dsve",

    "septo": "septo",
    "siv": "septo",

    "pp": "pp",
    "parede posterior": "pp",

    "fe": "fe",
    "fe simpson": "fe",
    "simpson": "fe",

    "tapse": "tapse",
    "fac": "fac",

    "e/a": "ea",
    "ea": "ea",

    "e/e'": "ee",
    "e/e": "ee",
    "ee": "ee",

    "psap": "psap"
}


def converter(valor):

    valor = valor.replace(",", ".")

    try:
        return float(valor)
    except:
        return valor.strip()


def interpretar(texto):

    dados = {}

    for linha in texto.splitlines():

        linha = linha.strip()

        if not linha:
            continue

        partes = re.split(r":|\s+", linha, maxsplit=1)

        if len(partes) != 2:
            continue

        chave = partes[0].lower().strip()
        valor = partes[1].strip()

        if chave in MAPA:
            dados[MAPA[chave]] = converter(valor)

    return dados