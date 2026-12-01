from datetime import timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_cardiologia_asigna_primera_profesional_y_dura_45_minutos(cliente):
    inicio = dia_laborable()
    r = cliente.post(
        "/citas", json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat())
    )
    assert r.status_code == 201
    assert r.json()["profesional"] == "Dra. Lucía Ferrer"
    assert r.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()


def test_asignacion_en_orden_hasta_agotar_profesionales(cliente, buzon_sms):
    datos = solicitud()
    for nombre in ("Dr. Pablo Santos", "Dra. Elena Vidal"):
        r = cliente.post("/citas", json=datos)
        assert r.status_code == 201
        assert r.json()["profesional"] == nombre
    r = cliente.post("/citas", json=datos)
    assert r.status_code == 409
    assert r.json() == {"detail": "No hay profesionales libres"}
    assert len(buzon_sms.mensajes()) == 2


def test_confirmacion_normaliza_telefono_y_conserva_texto(cliente, buzon_sms):
    inicio = dia_laborable()
    datos = solicitud(telefono="+34 600 111 222", inicio=inicio.isoformat())
    r = cliente.post("/citas", json=datos)
    assert r.status_code == 201
    assert buzon_sms.mensajes() == [
        {
            "para": "34600111222@sms.reservasalud.test",
            "asunto": "Cita confirmada",
            "texto": f"ReservaSalud: cita de dermatologia el {inicio:%d/%m/%Y} a las "
            f"{inicio:%H:%M} con Dr. Pablo Santos. Ref. {r.json()['id']}",
        }
    ]


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "otra"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "600-111-222"}, "Teléfono no válido"),
        ({"inicio": "sin fecha"}, "Fecha no válida"),
        ({"inicio": "2000-01-03T10:00:00"}, "No se puede reservar en el pasado"),
    ],
)
def test_datos_invalidos(cliente, buzon_sms, cambios, detalle):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 422
    assert r.json() == {"detail": detalle}
    assert buzon_sms.mensajes() == []


def test_solapamiento_con_distinto_inicio(cliente):
    # La versión heredada comprueba igualdad de inicio, no el intervalo completo.
    inicio = dia_laborable(hora=10)
    for minutos in (0, 15):
        hora = inicio + timedelta(minutes=minutos)
        datos = solicitud(especialidad="cardiologia", inicio=hora.isoformat())
        r = cliente.post("/citas", json=datos)
        assert r.status_code == 201
        assert r.json()["profesional"] == "Dra. Lucía Ferrer"
