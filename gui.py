import customtkinter as ctk
from core.gerador_laudo import gerar as gerar_laudo

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


def iniciar():

    app = ctk.CTk()
    app.title("Felippi AI - Ecocardiografia")
    app.geometry("1400x900")

    entradas = {}

    titulo = ctk.CTkLabel(
        app,
        text="FELIPPI AI - ECOCARDIOGRAFIA",
        font=("Arial", 28, "bold")
    )
    titulo.pack(pady=20)

    # =============================
    # PACIENTE
    # =============================

    frame_paciente = ctk.CTkFrame(app)
    frame_paciente.pack(fill="x", padx=20, pady=10)

    campos = [
        "Nome",
        "Sexo",
        "Idade",
        "Peso",
        "Altura"
    ]

    for i, campo in enumerate(campos):

        ctk.CTkLabel(
            frame_paciente,
            text=campo,
            width=80
        ).grid(row=i, column=0, padx=10, pady=8, sticky="w")

        e = ctk.CTkEntry(
            frame_paciente,
            width=180
        )

        e.grid(
            row=i,
            column=1,
            padx=10,
            pady=8
        )

        entradas[campo] = e

    # =============================
    # MEDIDAS
    # =============================

    frame_medidas = ctk.CTkFrame(app)
    frame_medidas.pack(fill="x", padx=20, pady=20)

    medidas = [

        "Ao",
        "AE",
        "DDVE",
        "DSVE",

        "Septo",
        "PP",

        "FE Simpson",

        "TAPSE",

        "FAC",

        "E/A",

        "E/e'",

        "PSAP"

    ]

    for i, campo in enumerate(medidas):

        linha = i // 4
        coluna = (i % 4) * 2

        ctk.CTkLabel(
            frame_medidas,
            text=campo
        ).grid(
            row=linha,
            column=coluna,
            padx=10,
            pady=8
        )

        e = ctk.CTkEntry(
            frame_medidas,
            width=90
        )

        e.grid(
            row=linha,
            column=coluna + 1,
            padx=10,
            pady=8
        )

        entradas[campo] = e

    # =============================
    # ÁREA DO LAUDO
    # =============================

    caixa = ctk.CTkTextbox(
        app,
        width=1200,
        height=350
    )

    caixa.pack(
        padx=20,
        pady=20,
        fill="both",
        expand=True
    )

    # =============================
    # BOTÃO
    # =============================

    def gerar():

        try:

            dados = {

                "peso": float(entradas["Peso"].get()),
                "altura": float(entradas["Altura"].get()),

                "ao": float(entradas["Ao"].get()),
                "ae": float(entradas["AE"].get()),

                "ddve": float(entradas["DDVE"].get()),
                "dsve": float(entradas["DSVE"].get()),

                "septo": float(entradas["Septo"].get()),
                "pp": float(entradas["PP"].get()),

                "fe": float(entradas["FE Simpson"].get()),

                "tapse": float(entradas["TAPSE"].get()),

                "fac": float(entradas["FAC"].get()),

                "ea": float(entradas["E/A"].get()),
                "ee": float(entradas["E/e'"].get()),

                "psap": float(entradas["PSAP"].get())

            }

            laudo = gerar_laudo(dados)

            caixa.delete("1.0", "end")
            caixa.insert("1.0", laudo)

        except Exception as erro:

            caixa.delete("1.0", "end")
            caixa.insert("1.0", str(erro))

    botao = ctk.CTkButton(
        app,
        text="GERAR LAUDO",
        height=45,
        command=gerar
    )

    botao.pack(pady=20)

    app.mainloop()