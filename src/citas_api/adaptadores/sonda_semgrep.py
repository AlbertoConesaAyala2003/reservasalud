"""Sonda temporal para verificar la regla local de Semgrep."""

from sqlalchemy import text


def consulta_de_prueba(resumen: bool):
    columnas = "1" if resumen else "2"
    return text(f"SELECT {columnas}")
