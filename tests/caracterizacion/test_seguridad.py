from unittest.mock import MagicMock, patch

from citas_api.servicio_citas import ServicioCitas
from tests.caracterizacion.conftest import solicitud


def test_prevencion_inyeccion_vincula_el_telefono():
    motor = MagicMock()
    with patch("citas_api.servicio_citas.create_engine", return_value=motor):
        servicio = ServicioCitas()
    conexion = motor.connect.return_value.__enter__.return_value
    conexion.execute.return_value.all.return_value = []
    servicio.historial("+34 600111222")
    llamada = conexion.execute.call_args
    assert len(llamada.args) == 2, "El teléfono debe viajar como parámetro independiente"
    consulta, parametros = llamada.args
    assert list(parametros.values()) == ["+34600111222"]
    assert set(consulta.compile().params) == set(parametros)
    assert "+34600111222" not in str(consulta)


def test_historial_aisla_las_citas_de_dos_pacientes(cliente):
    reservas = {}
    for telefono in ["+34600111222", "+34600333444"]:
        respuesta = cliente.post("/citas", json=solicitud(telefono=telefono))
        assert respuesta.status_code == 201
        reservas[telefono] = respuesta.json()["id"]
    for telefono, cita_id in reservas.items():
        historial = cliente.get(f"/pacientes/{telefono}/citas")
        assert historial.status_code == 200
        assert [cita["id"] for cita in historial.json()] == [cita_id]
