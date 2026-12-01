from datetime import datetime

from fastapi.testclient import TestClient

from citas_api.api.app import Dependencias, crear_app
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria


def test_api_traduce_errores_de_dominio():
    deps = Dependencias(
        RepositorioEnMemoria(), NotificadorEspia(), RelojFijo(datetime(2026, 11, 23))
    )
    with TestClient(crear_app(deps)) as cliente:
        respuesta = cliente.delete("/citas/999")
        assert respuesta.status_code == 404
        assert respuesta.json() == {"detail": "La cita no existe"}
        datos = {
            "paciente": "Paciente",
            "telefono": "123",
            "especialidad": "cardiologia",
            "inicio": "2026-11-30T10:00:00",
        }
        respuesta = cliente.post("/citas", json=datos)
        assert respuesta.status_code == 422
        assert respuesta.json() == {"detail": "Teléfono no válido"}
