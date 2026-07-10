import math


def superficie_corporal(peso, altura):
    """
    Mosteller
    Altura em cm
    Peso em kg
    """
    return round(math.sqrt((altura * peso) / 3600), 2)


def massa_ve(ddve, septo, pp):
    """
    Fórmula ASE
    Todos em mm
    """

    ddve /= 10
    septo /= 10
    pp /= 10

    massa = 0.8 * (
        1.04 * (
            (ddve + septo + pp) ** 3 -
            (ddve ** 3)
        )
    ) + 0.6

    return round(massa, 1)


def indice_massa(massa, sc):
    return round(massa / sc, 1)


def espessura_relativa(pp, ddve):
    return round((2 * pp) / ddve, 2)


def indice_ae(ae, sc):
    return round(ae / sc, 1)


def indice_ddve(ddve, sc):
    return round(ddve / sc, 1)


def indice_dsve(dsve, sc):
    return round(dsve / sc, 1)


def encurtamento(ddve, dsve):

    return round(
        ((ddve - dsve) / ddve) * 100,
        1
    )


def volume_teichholz(dd):

    dd = dd / 10

    return round(
        (7 * dd ** 3) / (2.4 + dd),
        1
    )


def volume_diastolico(ddve):
    return volume_teichholz(ddve)


def volume_sistolico(dsve):
    return volume_teichholz(dsve)


def volume_sistolico_indexado(vsf, sc):
    return round(vsf / sc, 1)


def volume_diastolico_indexado(vdf, sc):
    return round(vdf / sc, 1)