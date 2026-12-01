# Revisión estructural de ServicioCitas

Base revisada: `ebe5b5f`, después de la corrección del historial. Las líneas corresponden a [servicio_citas.py en esa revisión](https://github.com/AlbertoConesaAyala2003/reservasalud/blob/ebe5b5f/src/citas_api/servicio_citas.py). Codex ha asistido tanto en la primera lectura como en el contraste posterior.

## Primera lectura (F.1)

| Principio | Líneas | Gravedad | Comentario de revisión |
|---|---|---|---|
| Responsabilidad única | 67–141 | Alta | issue (blocking, para la refactorización de G): reservar valida el horario, selecciona profesional, escribe en SQL y construye el correo. Para poder cambiar el transporte sin tocar las reglas, propongo extraer el notificador según la ADR-0001. |
| Fuente única de las duraciones | 15, 88–91 | Media | suggestion (non-blocking): una especialidad nueva de 60 minutos entraría en el catálogo, pero reservar le daría 30. Calcular el fin con la duración del catálogo y comprobar el resultado frente al endpoint de especialidades. |
| Inversión de dependencias | 30–41, 153–157 | Alta | issue (blocking, para probar el límite de 24 horas): construir el servicio ejecuta SQL y cancelar lee directamente el reloj dos veces. Inyectar un repositorio y un reloj, y usar una sola lectura por operación. |
| Duplicación del transporte | 121–133, 163–174 | Media | suggestion (non-blocking): ambos avisos abren SMTP, envían y cierran la sesión. Encapsular el transporte y conservar el asunto y el cuerpo de cada mensaje mediante las pruebas existentes. |

## Contraste con la segunda lectura (F.2–F.3)

[Respuesta completa del asistente](evidencias/lab2/E8_revision-ia.md). Numeración compartida con E8.

| Nº | Clasificación | Comprobación |
|---|---|---|
| 1 | Correcto | Las líneas 93–119 pertenecen a la transacción y la 131 abre SMTP después de salir de ella. El orden permite distinguir un fallo de entrega de un fallo de persistencia. |
| 2 | Correcto | El filtro de la línea 103 compara el inicio por igualdad. La prueba test_solapamiento_con_distinto_inicio registra el comportamiento y el Issue #20 recoge la decisión pendiente. |
| 3 | Correcto | En las líneas 153 y 155 aparecen dos llamadas a datetime.now(). Un reloj inyectado permitiría fijar el instante en ambos límites. |
| 4 | Correcto | Las líneas 187–191 hacen una consulta dentro del bucle. Con tres citas se ejecutarían cuatro consultas por construcción. El coste temporal no se ha medido. |
| 5 | Correcto | Las líneas 182 y 184 separan marcador y valor. E7b verifica el enlace del parámetro y la suite E6 incluye el aislamiento de dos pacientes. |
| 6 | Correcto | En las líneas 78–79 se transforma ValueError en HTTPException. Ruff confirma B904 al ejecutar `ruff check --select B904 src/citas_api/servicio_citas.py` y la prueba de fecha inválida comprueba el 422 que debe preservarse. |
| 7 | Discutible | Las líneas 126–130 y 167–171 componen textos por concatenación. Las f-strings serían una elección de legibilidad. Las pruebas de aviso exigen mantener el contenido. |
| 8 | Correcto | En las líneas 131–133 y 172–174, quit() va después de send_message(). Una excepción de envío omitiría esa llamada. |

La primera lectura identificó dos fuentes de duración. La segunda añadió la consulta por cita del historial y la separación temporal entre confirmar en SQL y enviar el correo. En seguridad verificó la corrección que ya estaba en main. La suite existente permitió contrastar horarios, aislamiento y mensajes en una ejecución previa de 2,79 s. No se cronometró una comprobación manual equivalente.
