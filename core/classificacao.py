"""
Classificação ecocardiográfica
Baseado em ASE/EACVI e SBC
Versão inicial do MedicalAI
"""


def classificar_fe(fe):

    if fe >= 52:
        return "Função sistólica do ventrículo esquerdo preservada."

    elif fe >= 41:
        return "Disfunção sistólica do ventrículo esquerdo de grau discreto."

    elif fe >= 30:
        return "Disfunção sistólica do ventrículo esquerdo de grau moderado."

    return "Disfunção sistólica importante do ventrículo esquerdo."


def classificar_tapse(tapse):

    if tapse >= 17:
        return "Função sistólica do ventrículo direito preservada."

    return "Disfunção sistólica do ventrículo direito."


def classificar_fac(fac):

    if fac >= 35:
        return "FAC do ventrículo direito normal."

    return "FAC reduzida."


def classificar_psap(psap):

    if psap < 35:
        return "Pressão sistólica da artéria pulmonar normal."

    elif psap < 50:
        return "Hipertensão pulmonar discreta."

    elif psap < 70:
        return "Hipertensão pulmonar moderada."

    return "Hipertensão pulmonar importante."


def classificar_aorta(ao):

    if ao <= 37:
        return "Raiz da aorta com dimensões normais."

    elif ao <= 40:
        return "Discreta dilatação da raiz da aorta."

    elif ao <= 45:
        return "Dilatação moderada da raiz da aorta."

    return "Importante dilatação da raiz da aorta."


def classificar_ae(ae):

    if ae <= 40:
        return "Átrio esquerdo com dimensões normais."

    elif ae <= 46:
        return "Discreto aumento do átrio esquerdo."

    elif ae <= 52:
        return "Moderado aumento do átrio esquerdo."

    return "Importante aumento do átrio esquerdo."


def classificar_massa(indice, sexo):

    sexo = sexo.lower()

    if sexo.startswith("m"):

        if indice <= 115:
            return "Sem hipertrofia ventricular esquerda."

        elif indice <= 131:
            return "Hipertrofia ventricular esquerda discreta."

        elif indice <= 148:
            return "Hipertrofia ventricular esquerda moderada."

        return "Hipertrofia ventricular esquerda importante."

    else:

        if indice <= 95:
            return "Sem hipertrofia ventricular esquerda."

        elif indice <= 108:
            return "Hipertrofia ventricular esquerda discreta."

        elif indice <= 121:
            return "Hipertrofia ventricular esquerda moderada."

        return "Hipertrofia ventricular esquerda importante."


def classificar_geometria(rwt, hipertrofia):

    if not hipertrofia:

        if rwt <= 0.42:
            return "Geometria ventricular normal."

        return "Remodelamento concêntrico."

    if rwt <= 0.42:
        return "Hipertrofia excêntrica."

    return "Hipertrofia concêntrica."