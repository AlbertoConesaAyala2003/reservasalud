from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


@pytest.mark.parametrize(
    ("hora", "minuto", "detalle"),
    [
        (7, 45, "Fuera del horario de consulta"),
        (8, 0, None),
        (8, 15, None),
        (19, 15, None),
        (19, 30, None),
        (19, 45, "Fuera del horario de consulta"),
        (10, 7, "Las citas empiezan cada 15 minutos"),
    ],
    ids=["07:45", "08:00", "08:15", "19:15", "19:30", "19:45", "10:07"],
)
def test_horario(cliente, hora, minuto, detalle):
    inicio = dia_laborable(hora=hora, minuto=minuto)
    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    if detalle is None:
        assert r.status_code == 201
        assert r.json()["inicio"] == inicio.isoformat()
    else:
        assert r.status_code == 422
        assert r.json() == {"detail": detalle}


@pytest.mark.parametrize("dia", [5, 6], ids=["sabado", "domingo"])
def test_fin_de_semana(cliente, dia):
    base = dia_laborable()
    fecha = base + timedelta(days=dia - base.weekday())
    r = cliente.post("/citas", json=solicitud(inicio=fecha.isoformat()))
    assert r.status_code == 422
    assert r.json() == {"detail": "La consulta no abre en fin de semana"}


def test_cardiologia_admite_fin_posterior_al_ultimo_inicio(cliente):
    inicio = dia_laborable(hora=19, minuto=30)
    r = cliente.post(
        "/citas", json=solicitud(inicio=inicio.isoformat(), especialidad="cardiologia")
    )
    assert r.status_code == 201
    assert r.json()["fin"] == inicio.replace(hour=20, minute=15).isoformat()
