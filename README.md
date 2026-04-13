# ReservaSalud · citas-api

Plataforma SaaS de citas médicas para clínicas privadas. Este repositorio contiene la API de
citas (`citas-api`), escrita en Python con FastAPI y PostgreSQL. Envía un SMS al paciente al
reservar y al cancelar, a través de una pasarela que convierte correos en SMS.

> Caso conductor de la asignatura Calidad de Software (Temas 1 a 4). Un único repositorio
> acompaña los Labs 2 a 5. Los datos de pacientes son siempre ficticios.

## Puesta en marcha (WSL2 Ubuntu con Docker)

```bash
make entorno       # entorno virtual .venv con las dependencias
make servicios     # PostgreSQL y Mailpit en Docker
make arrancar      # todo, con la API en http://localhost:18000/docs
```

Mailpit muestra los «SMS» enviados en <http://localhost:18025>.

## API

| Método | Ruta | Qué hace |
|---|---|---|
| GET | `/salud` | Comprobación de vida |
| GET | `/especialidades` | Especialidades y duración de la cita |
| POST | `/citas` | Reserva una cita y envía el SMS de confirmación |
| DELETE | `/citas/{id}` | Cancela una cita (con 24 h de antelación) |
| GET | `/pacientes/{telefono}/citas` | Historial de citas de un paciente |

Horario: de lunes a viernes, inicios cada 15 minutos entre las 08:00 y las 19:30.
Cardiología dura 45 minutos; el resto de especialidades, 30.

## Estructura

```
src/citas_api/           código de la API (versión heredada)
src/citas_api/dominio/   módulo de dominio que entrega el equipo para la refactorización
tests/caracterizacion/   pruebas que fijan el comportamiento actual (Lab 2)
docs/quality/PLAN-ACS.md plan de aseguramiento de la calidad (se construye en los Labs 2 a 5)
docs/adr/                registros de decisiones de arquitectura
plantillas/              archivos de configuración que se activan durante el laboratorio
```
