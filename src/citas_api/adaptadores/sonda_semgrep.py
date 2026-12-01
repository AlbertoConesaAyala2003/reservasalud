"""Sonda temporal. Solo construye objetos SQL a partir de dos constantes internas."""

from sqlalchemy import text

CONSULTAS_DE_PRUEBA = ("SELECT 1", "SELECT 2")


def consulta_de_prueba(resumen: bool):
    return text(CONSULTAS_DE_PRUEBA[int(resumen)])
