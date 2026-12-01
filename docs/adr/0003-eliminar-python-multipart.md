# ADR-0003 · Eliminar python-multipart

**Estado:** propuesta para revisión en el PR de controles de calidad.

## Contexto

La dependencia directa python-multipart 0.0.17 entró en af6ec61 para una futura subida de justificantes. El servicio recibe solicitudes JSON. La búsqueda en src/ de multipart, Form y UploadFile no encontró usos y pip show indicó que ningún paquete instalado la requería. Trivy detectó cuatro vulnerabilidades en el lockfile (E13a).

## Opciones y decisión

Actualizar permitiría conservar soporte para formularios, pero obligaría a seguir manteniendo una función aplazada. Aceptar el riesgo mantendría cuatro hallazgos sin beneficio funcional. Elegimos retirar la dependencia directa y regenerar requirements.txt con pip-compile. Solo desaparecieron las dos líneas del paquete en el lockfile.

## Consecuencias

Tras desinstalar el paquete y reinstalar el lockfile, las 37 pruebas pasaron. Si se implementa la subida de justificantes, habrá que evaluar una versión mantenida y cubrir el nuevo formato con pruebas. Trivy evalúa el cambio en CI antes de la fusión. Dependabot sigue evaluando el repositorio ante avisos nuevos aunque no haya commits.
