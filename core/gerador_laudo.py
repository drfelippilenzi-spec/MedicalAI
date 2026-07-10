from core.calculos import (
    superficie_corporal,
    massa_ve,
    indice_massa,
    espessura_relativa,
    indice_ae,
    indice_ddve,
    indice_dsve,
    volume_diastolico,
    volume_sistolico,
    volume_diastolico_indexado,
    volume_sistolico_indexado,
    encurtamento
)

from core.classificacao import *


def gerar(dados):

    sexo = dados.get("sexo", "Masculino")

    sc = superficie_corporal(
        dados["peso"],
        dados["altura"]
    )

    massa = massa_ve(
        dados["ddve"],
        dados["septo"],
        dados["pp"]
    )

    imassa = indice_massa(massa, sc)

    rwt = espessura_relativa(
        dados["pp"],
        dados["ddve"]
    )

    iae = indice_ae(
        dados["ae"],
        sc
    )

    iddve = indice_ddve(
        dados["ddve"],
        sc
    )

    idsve = indice_dsve(
        dados["dsve"],
        sc
    )

    vdf = volume_diastolico(
        dados["ddve"]
    )

    vsf = volume_sistolico(
        dados["dsve"]
    )

    ivdf = volume_diastolico_indexado(
        vdf,
        sc
    )

    ivsf = volume_sistolico_indexado(
        vsf,
        sc
    )

    delta = encurtamento(
        dados["ddve"],
        dados["dsve"]
    )

    hipertrofia = (
        imassa > 115 if sexo.lower().startswith("m")
        else imassa > 95
    )

    texto = f"""
===========================================
LAUDO PRELIMINAR
===========================================

DADOS

Superfície Corporal ............ {sc} m²

Massa VE ....................... {massa} g

Índice Massa VE ................ {imassa} g/m²

Espessura Relativa ............. {rwt}

Índice AE ...................... {iae}

Índice DDVE .................... {iddve}

Índice DSVE .................... {idsve}

Volume Diastólico .............. {vdf} ml

Volume Sistólico ............... {vsf} ml

Volume Diastólico Indexado ..... {ivdf} ml/m²

Volume Sistólico Indexado ...... {ivsf} ml/m²

Delta D ........................ {delta} %

===========================================

VENTRÍCULO ESQUERDO

{classificar_fe(dados["fe"])}

{classificar_massa(imassa, sexo)}

{classificar_geometria(rwt, hipertrofia)}

===========================================

VENTRÍCULO DIREITO

{classificar_tapse(dados["tapse"])}

{classificar_fac(dados["fac"])}

===========================================

ÁTRIO ESQUERDO

{classificar_ae(dados["ae"])}

===========================================

AORTA

{classificar_aorta(dados["ao"])}

===========================================

PRESSÃO PULMONAR

{classificar_psap(dados["psap"])}

===========================================

"""

    return texto