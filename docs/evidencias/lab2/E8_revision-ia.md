Codex · 2026-12-01 · chat de Codex · revisión de src/citas_api/servicio_citas.py en ebe5b5f

1. **Consistencia, alta, líneas 93–133.** La reserva se confirma al salir de la transacción y después se envía el aviso. Si SMTP falla, el usuario puede recibir un error aunque su cita exista. Definir qué debe devolver la API en ese caso y probar el fallo de entrega antes de elegir una estrategia de reintento.
2. **Asignación, alta, líneas 99–106.** La consulta compara horas de inicio. Dos intervalos que comienzan a distinta hora pueden compartir profesional aunque se superpongan. Acordar la regla clínica del Issue #20 antes de cambiar la asignación.
3. **Pruebas deterministas, media, líneas 153–157.** Cancelar consulta dos veces la hora del sistema. Inyectar un reloj y comprobar el instante exacto de 24 horas y los dos lados de ese límite.
4. **Acceso a datos, media, líneas 179–191.** Historial consulta el nombre del profesional una vez por cita. Recuperarlo en la consulta principal con un JOIN y mantener el orden por inicio.
5. **Seguridad, alta si se introduce una regresión, líneas 179–185.** El teléfono ya se vincula mediante un parámetro con nombre. Conservar la prueba de parametrización y el caso de dos pacientes al mover esta consulta al adaptador SQL.
6. **Diagnóstico de errores, baja, líneas 76–79.** Al traducir el fallo del analizador de fechas, indicar explícitamente el encadenamiento de excepciones. Preservar el 422 y el detalle público actual.
7. **Estilo, baja, líneas 126–130 y 167–171.** Consideraría f-strings para que el formato de ambos avisos sea más fácil de leer. Comparar el mensaje completo tras el cambio.
8. **Gestión de recursos, media, líneas 131–133 y 172–174.** Si falla el envío, el flujo omite quit(). Encapsular la sesión SMTP en un gestor de contexto y comprobar el cierre con un doble que falle durante el envío.
