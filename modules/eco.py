def executar():

    print("\n" + "=" * 70)
    print("ECOCARDIOGRAMA")
    print("=" * 70)

    dados = {}

    campos = [

        ("Sexo", "sexo"),
        ("Idade", "idade"),
        ("Peso", "peso"),
        ("Altura", "altura"),

        ("Aorta", "aorta"),
        ("Átrio Esquerdo", "ae"),

        ("DDVE", "ddve"),
        ("DSVE", "dsve"),

        ("Septo", "septo"),
        ("Parede Posterior", "pp"),

        ("FE Simpson", "fe"),

        ("TAPSE", "tapse"),

        ("FAC VD", "fac"),

        ("E/A", "ea"),

        ("E/e'", "ee"),

        ("PSAP", "psap")

    ]

    for nome, chave in campos:

        dados[chave] = input(f"{nome}: ")

    print("\n")

    print("=" * 70)

    print("MEDIDAS RECEBIDAS")

    print("=" * 70)

    for k, v in dados.items():

        print(k, "=", v)

    print("\n")

    print("Próxima etapa: geração automática do laudo.")