"""API HTTP de citas de ReservaSalud (versión 0.9, heredada)."""

from fastapi import FastAPI, Response
from pydantic import BaseModel

from citas_api.servicio_citas import DURACIONES, ServicioCitas

app = FastAPI(title="ReservaSalud · citas-api", version="0.9.0")
servicio = ServicioCitas()


class SolicitudCita(BaseModel):
    paciente: str
    telefono: str
    especialidad: str
    inicio: str


@app.get("/salud")
def salud():
    return {"estado": "ok"}


@app.get("/especialidades")
def especialidades():
    return [{"especialidad": e, "duracion_min": d} for e, d in DURACIONES.items()]


@app.post("/citas", status_code=201)
def reservar(solicitud: SolicitudCita):
    return servicio.reservar(solicitud.model_dump())


@app.delete("/citas/{cita_id}", status_code=204)
def cancelar(cita_id: int):
    servicio.cancelar(cita_id)
    return Response(status_code=204)


@app.get("/pacientes/{telefono}/citas")
def historial(telefono: str):
    return servicio.historial(telefono)
