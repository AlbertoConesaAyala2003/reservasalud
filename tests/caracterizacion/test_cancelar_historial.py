from datetime import timedelta

from tests.caracterizacion.conftest import dia_laborable, solicitud


def reservar(cliente, **cambios):
    r = cliente.post("/citas", json=solicitud(**cambios))
    assert r.status_code == 201
    return r.json()


def test_cancelar_avisa_y_libera_el_hueco(cliente, buzon_sms):
    inicio = dia_laborable()
    cita = reservar(cliente, inicio=inicio.isoformat())
    url = f"/citas/{cita['id']}"
    r = cliente.delete(url)
    assert r.status_code == 204
    assert r.content == b""
    mensajes = buzon_sms.mensajes()
    assert len(mensajes) == 2
    assert mensajes[-1] == {
        "para": "34600111222@sms.reservasalud.test",
        "asunto": "Cita cancelada",
        "texto": f"ReservaSalud: se ha cancelado su cita de dermatologia del {inicio:%d/%m/%Y} "
        f"a las {inicio:%H:%M}. Ref. {cita['id']}",
    }
    repetida = cliente.delete(url)
    assert repetida.status_code == 409
    assert repetida.json() == {"detail": "La cita ya estaba cancelada"}
    assert buzon_sms.mensajes() == mensajes
    assert reservar(cliente, inicio=inicio.isoformat())["profesional"] == cita["profesional"]


def test_cita_inexistente(cliente):
    r = cliente.delete("/citas/99999")
    assert r.status_code == 404
    assert r.json() == {"detail": "La cita no existe"}


def test_historial_ordenado_con_estado(cliente):
    fecha = dia_laborable()
    tarde = reservar(cliente, inicio=(fecha + timedelta(minutes=30)).isoformat())
    temprano = reservar(cliente, inicio=fecha.isoformat())
    assert cliente.delete(f"/citas/{temprano['id']}").status_code == 204
    r = cliente.get("/pacientes/+34600111222/citas")
    assert r.status_code == 200
    assert r.json() == [temprano | {"estado": "cancelada"}, tarde | {"estado": "activa"}]


def test_historial_vacio(cliente):
    r = cliente.get("/pacientes/600000000/citas")
    assert r.status_code == 200
    assert r.json() == []


def test_catalogo(cliente):
    r = cliente.get("/especialidades")
    assert r.status_code == 200
    assert {e["especialidad"]: e["duracion_min"] for e in r.json()} == {
        "cardiologia": 45,
        "dermatologia": 30,
        "medicina_general": 30,
    }
