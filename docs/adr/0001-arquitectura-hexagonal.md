# ADR-0001 · Separar la reserva de la base de datos, el correo y el reloj

- **Estado:** propuesta para revisión en D.4.
- **Fecha:** 2026-12-01.
- **Decisores:** autor y revisor técnico.

## Contexto

El servicio acumula 10 cambios, su puntuación de hotspot es 240 y reservar tiene una complejidad de 13. El 80 % de los cambios lo hizo una persona. Crear el servicio abre la base de datos; reservar consulta el reloj y envía un aviso. [Mediciones E3–E5](../evidencias/lab2/INDICE.md).

## Opciones consideradas

1. Puertos y adaptadores con dependencias inyectadas. Permite controlar tiempo, persistencia y notificaciones por separado.
2. Capas clásicas sin inversión de dependencias. Ordenarían los archivos, pero las pruebas de las reglas seguirían necesitando implementaciones concretas.
3. Mantener el servicio y probar solo de extremo a extremo. Tiene el menor coste inmediato, pero dificulta aislar errores de fecha, datos o transporte.

## Decisión

Proponemos la primera opción. Extraer los puertos detrás de pruebas de caracterización. La composición de producción conectará PostgreSQL, SMTP y reloj real. Preservar el contrato HTTP, los mensajes y el orden observado de persistencia y aviso.

## Consecuencias

Hay que mantener interfaces, adaptadores y dobles, además de pruebas de contrato para evitar divergencias. Al terminar G y H, comprobar RC-3 con los servicios apagados e import-linter con cero violaciones. Si una sola prueba unitaria de reserva o cancelación necesita red o tiempo real, revisar el diseño antes de extenderlo. Comparar también la duración mediana de la suite unitaria con la de caracterización.
