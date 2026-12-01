"""Ejemplo temporal de código nuevo sin cobertura para la prueba de G2."""

from datetime import datetime, timedelta


def resumen_semanal(inicios: list[datetime], lunes: datetime) -> dict:
    principio = lunes.replace(hour=0, minute=0, second=0, microsecond=0)
    final = principio + timedelta(days=7)
    dias = [0] * 7
    antes = 0
    despues = 0
    for inicio in inicios:
        if inicio < principio:
            antes += 1
        elif inicio >= final:
            despues += 1
        else:
            dia = (inicio.date() - principio.date()).days
            dias[dia] += 1
    total = sum(dias)
    activos = sum(1 for cantidad in dias if cantidad)
    pico = max(dias)
    if pico:
        dia_pico = dias.index(pico)
    else:
        dia_pico = None
    return {
        "total": total,
        "dias_activos": activos,
        "dia_pico": dia_pico,
        "anteriores": antes,
        "posteriores": despues,
        "por_dia": dias,
    }
