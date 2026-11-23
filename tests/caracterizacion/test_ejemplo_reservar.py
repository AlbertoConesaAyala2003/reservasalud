"""Ejemplo de prueba de caracterización (Parte E): fija lo que el sistema HACE hoy."""

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_reservar_dermatologia_asigna_primer_profesional_y_envia_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=10)

    r = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert r.status_code == 201
    assert r.json() == {
        "id": 1,
        "profesional": "Dr. Pablo Santos",
        "especialidad": "dermatologia",
        "inicio": inicio.isoformat(),
        "fin": inicio.replace(minute=30).isoformat(),
    }
    sms = buzon_sms.mensajes()
    assert len(sms) == 1
    assert sms[0]["para"] == "34600111222@sms.reservasalud.test"
    assert sms[0]["asunto"] == "Cita confirmada"
