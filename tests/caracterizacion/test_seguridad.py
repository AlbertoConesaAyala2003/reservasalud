from unittest.mock import MagicMock

from citas_api.adaptadores.repositorio_sql import RepositorioCitasSQL
from tests.caracterizacion.conftest import solicitud


def test_prevencion_inyeccion_vincula_el_telefono():
    motor = MagicMock()
    repo = RepositorioCitasSQL(motor)
    conexion = motor.connect.return_value.__enter__.return_value
    conexion.execute.return_value.all.return_value = []
    repo.historial("+34600111222")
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
