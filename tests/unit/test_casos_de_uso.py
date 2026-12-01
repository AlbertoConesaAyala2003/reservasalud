"""Pruebas unitarias de los casos de uso: sin base de datos, sin red, sin reloj real."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.citas import CancelarCita, ReservarCita
from citas_api.dominio.errores import (
    CitaNoEncontrada,
    OperacionNoPermitida,
    SinDisponibilidad,
)
from tests.unit.dobles import NotificadorEspia, RelojFijo, RepositorioEnMemoria

AHORA = datetime(2026, 11, 23, 9, 0)  # lunes
LUNES_10 = "2026-11-30T10:00:00"


@pytest.fixture
def repo():
    return RepositorioEnMemoria()


@pytest.fixture
def espia():
    return NotificadorEspia()


@pytest.fixture
def reservar(repo, espia):
    return ReservarCita(repo, espia, RelojFijo(AHORA))


def test_reserva_asigna_primer_profesional_libre_y_notifica(reservar, espia):
    cita = reservar("Paciente Uno", "600 111 222", "dermatologia", LUNES_10)
    assert (cita.id, cita.profesional.nombre) == (1, "Dr. Pablo Santos")
    assert cita.fin == datetime(2026, 11, 30, 10, 30)
    assert espia.enviados == [
        (
            "600111222",
            "Cita confirmada",
            "ReservaSalud: cita de dermatologia el 30/11/2026 a las 10:00"
            " con Dr. Pablo Santos. Ref. 1",
        )
    ]


def test_segunda_reserva_a_la_misma_hora_va_al_siguiente(reservar):
    reservar("A", "600111222", "dermatologia", LUNES_10)
    assert reservar("B", "600111333", "dermatologia", LUNES_10).profesional.id == 5


def test_sin_hueco_no_envia_aviso(espia):
    reservar = ReservarCita(RepositorioEnMemoria([]), espia, RelojFijo(AHORA))
    with pytest.raises(SinDisponibilidad):
        reservar("Paciente", "600111222", "dermatologia", LUNES_10)
    assert espia.enviados == []


def test_cancelar_inexistente(repo, espia):
    with pytest.raises(CitaNoEncontrada, match="La cita no existe"):
        CancelarCita(repo, espia, RelojFijo(AHORA))(999)
    assert espia.enviados == []


def test_cancelar_pasada(repo, espia, reservar):
    cita = reservar("Paciente", "600111222", "dermatologia", LUNES_10)
    with pytest.raises(OperacionNoPermitida, match="La cita ya ha pasado"):
        CancelarCita(repo, espia, RelojFijo(cita.inicio + timedelta(minutes=1)))(cita.id)
    assert repo.obtener(cita.id).estado == "activa"
    assert len(espia.enviados) == 1


@pytest.mark.parametrize("minutos", [1441, 1440])
def test_cancelacion_admitida_en_el_limite(repo, espia, reservar, minutos):
    cita = reservar("Paciente", "600111222", "dermatologia", LUNES_10)
    reloj = RelojFijo(cita.inicio - timedelta(minutes=minutos))
    CancelarCita(repo, espia, reloj)(cita.id)
    assert repo.obtener(cita.id).estado == "cancelada"
    assert espia.enviados[-1][1] == "Cita cancelada"


def test_cancelacion_rechazada_un_minuto_dentro_del_limite(repo, espia, reservar):
    cita = reservar("Paciente", "600111222", "dermatologia", LUNES_10)
    reloj = RelojFijo(cita.inicio - timedelta(hours=23, minutes=59))
    with pytest.raises(OperacionNoPermitida, match="24 horas"):
        CancelarCita(repo, espia, reloj)(cita.id)
    assert repo.obtener(cita.id).estado == "activa"
    assert len(espia.enviados) == 1
