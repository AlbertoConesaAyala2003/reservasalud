# Plan de ACS · ReservaSalud · v0.1

<!--
Estructura de las diapositivas 3.8.3 (contenido mínimo de cada sección) y 3.8.4
(extracto del plan v3.2 de ReservaSalud) del Tema 3.
Este documento explica el QUÉ y el PORQUÉ. El CÓMO ejecutable vive en el repositorio:
.github/workflows/, .pre-commit-config.yaml, pyproject.toml, sonar-project.properties...
Cada cambio de este plan se hace por Pull Request, como el código.
-->

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.0 | — | — | Plantilla vacía |
| 0.1 | 2026-12-01 | E014 con asistencia de IA | Línea base, criterios de aceptación y controles propuestos para el Lab 2. |

## 1. Propósito, alcance y contexto  ·  Lab 2

La API permite al personal de recepción y a pacientes reservar y cancelar citas, consultar el historial y recibir avisos. El alcance incluye la API, PostgreSQL, la entrega SMTP y el proceso de cambio. La línea base registra 622 líneas, 36 minutos de deuda y una complejidad de 13 en la reserva. El detalle está en §12.

| ID · característica | Pregunta de calidad | Umbral y medición |
|---|---|---|
| RC-1 · Seguridad, confidencialidad | ¿Cuántos hallazgos graves siguen abiertos fuera de plazo? | Cero. Contrastar fechas de los avisos privados con §8 y resultados de G1/G2 en cada release. |
| RC-2 · Mantenibilidad, modularidad | ¿Puede el dominio depender directamente de infraestructura? | Cero contratos rotos en main. Ejecutar import-linter en G0/G1. |
| RC-3 · Mantenibilidad, capacidad de prueba | ¿Se pueden probar reserva y cancelación determinísticamente? | Ambas operaciones tienen pruebas unitarias con reloj fijo, sin PostgreSQL ni SMTP. Ejecutarlas sin servicios y con cero fallos. |
| RC-4 · Capacidad de interacción, protección frente a errores | ¿Se explica el motivo de cada entrada rechazada? | El 100 % de los casos de validación caracterizados conserva código HTTP y mensaje esperado. Comprobar con pytest. |
| RC-5 · Fiabilidad, disponibilidad | ¿Responde la operación de reserva a solicitudes válidas? | Objetivo provisional para Lab 5: ≥99,5 % sin error de servidor en una ventana de 30 días. Medir con telemetría y sondas, excluyendo rechazos de negocio. Aún sin medición. |

## 2. Marco normativo  ·  Lab 2

Las citas pueden revelar datos de salud. Usar pacientes ficticios en pruebas, registros y consultas a asistentes. Limitar los accesos, evitar teléfonos y nombres reales en trazas y documentar incidentes por un canal privado. [RGPD, arts. 5, 9 y 32](https://eur-lex.europa.eu/eli/reg/2016/679/oj).

Para el SaaS, tomar de NIS2 la gestión de incidentes y del riesgo de proveedores. La aplicabilidad legal exige conocer la entidad, su actividad y tamaño. La hipótesis docente de riesgo mínimo para una IA que sugiere huecos se revisará en Lab 3 según finalidad y uso efectivo, especialmente si pasa a priorizar pacientes. [NIS2](https://eur-lex.europa.eu/eli/dir/2022/2555/oj) · [Reglamento de IA](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).

## 3. Organización y roles  ·  Lab 2

R ejecuta, A responde de la decisión, C participa en consulta e I recibe información.

| Actividad | Autor E014 | Revisor matteoconcio | Profesor, responsable técnico |
|---|---|---|---|
| Cambios, pruebas y evidencias | R/A | C | I |
| Revisión independiente del PR | C | R/A | I |
| Revisión de umbrales o excepción | R | C | A |

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error)  ·  Lab 5
<!-- Se completa en el Lab 5. -->

## 5. Estándares y Definition of Done  ·  Lab 2

Cada PR enlaza su Issue, usa Conventional Commits y explica alcance, riesgo y vuelta atrás. El autor comprueba el diff y los resultados, también cuando usa IA. La caracterización debe seguir en verde salvo cambio de contrato documentado. Antes de fusionar, resolver los comentarios y satisfacer los gates implantados. En fase de implantación se anotan expresamente los controles aún pendientes.

## 6. Estrategia de pruebas  ·  Lab 2 (inicio) y Lab 3

Base amplia de pruebas unitarias con dobles para repositorio, avisos y reloj. Una suite menor contrasta contratos con PostgreSQL y Mailpit. En el extremo a extremo se comprueban los recorridos críticos de reserva y cancelación. Seleccionar casos válidos, inválidos y fronteras de horario y antelación. Medir duración de las suites por separado y preservar el comportamiento HTTP observado en E3. Completar mutación y cobertura en Lab 3.

## 7. Quality Gates  ·  Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate y estado | Criterio y umbral | Acción ante fallo | Responsable | Evidencia |
|---|---|---|---|---|
| G0 · implantado, Lab 2 | Ruff, Gitleaks e import-linter terminan sin errores | Bloquear commit y corregir | Autor | [E12a y E12b · bloqueo local](../evidencias/lab2/INDICE.md) |
| G1 · implantado, Lab 2 | Build y pruebas pasan, arquitectura válida, cero hallazgos bloqueantes de Semgrep y Trivy según política del proyecto | Bloquear fusión | Autor y CI | [E13a, E13b y E14a · Trivy, pruebas y Semgrep](../evidencias/lab2/INDICE.md) |
| G2 · implantado, Lab 2 | Sonar way pasa sobre código nuevo | Bloquear fusión | Autor | [E13b y E14d · Sonar way y cobertura nueva](../evidencias/lab2/INDICE.md) |
| G3 · implantado, Lab 2 | Al menos una aprobación vigente de CODEOWNER y cero conversaciones pendientes | Bloquear fusión | Revisor | [E14b y E14c · fusión rechazada](../evidencias/lab2/INDICE.md) |
| G4 · planificado, Lab 4 | Candidato de despliegue trazable al commit y con artefactos verificables: 100 % | Detener publicación | Autor | Manifiesto y registro de despliegue |
| G5 · planificado, Lab 3 | Suite de aceptación del candidato: cero fallos | Bloquear promoción | Revisor | Informe de pruebas |
| G6 · planificado, Lab 5 | SLI de RC-5 dentro del presupuesto de error | Revisar riesgo y pausar despliegues si se agota | Responsable técnico | Panel SLO de 30 días |

G4–G6 son propuestas que se concretarán con sus laboratorios. La evidencia de cada gate se incorpora cuando se ejecuta.

## 8. Seguridad y cadena de suministro  ·  Lab 2 y Lab 4

Triaje privado desde el descubrimiento. Plazos máximos de corrección: crítica 48 horas, alta 7 días. El autor asigna responsable y fecha, prepara el parche y demuestra el resultado mediante una regresión. El revisor comprueba el cierre. Dependabot supervisa dependencias; Gitleaks se ejecuta en G0, Semgrep y Trivy en G1 y SonarQube analiza el código nuevo en G2. Los informes públicos omiten detalles explotables de fallos abiertos.

## 9. Despliegue y gestión de cambios  ·  Lab 4

## 10. Observabilidad e incidentes  ·  Lab 5

## 11. Fiabilidad y resiliencia  ·  Lab 5

## 12. Métricas e informes  ·  Lab 2 (línea base) y Lab 5

| Indicador | Línea base 0.9 | v1.0.0 |
|---|---:|---|
| Líneas analizadas | 622 | 384 |
| Mantenibilidad / incidencias | A / 18 | A / 0 |
| Deuda / ratio | 36 min / 0,2 % | 0 min / 0,0 % |
| Vulnerabilidades / security hotspots de Sonar | 9 / 0 | 0 / 0 |
| Duplicación | 0,0 % | 0,0 % |
| V(G) de reservar / cancelar | 13 / 5 | 3 / 2 en los casos de uso |
| V(G) máxima en src | 13 | 8 en validar_solicitud |
| Pruebas ejecutadas | Sin medición en E4 | 37 (28 de caracterización y 9 unitarias) |
| Cobertura global en Sonar | Sin medición en E4 | 99,3 % |
| Hotspot del servicio / entrada HTTP | 240 / 15 | Servicio retirado. Casos de uso: 1 × 9 = 9. Rutas y composición: 2 × 14 = 28. |
| Cambios del autor principal en el servicio | 8 de 10 | Casos de uso: 1 de 1 en la nueva ruta. |

Medición de cierre sobre el código de main en `f26158b`, analizado el 1 de diciembre de 2026 a las 17:47 UTC. Sonar way: aprobado. [Ejecución de main](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46706977864). Ruff C901 sobre src con umbral 0 incluye las funciones de complejidad 1. Para los hotspots se multiplican los commits que tocaron la ruta por la suma de complejidades de sus funciones. El cambio de rutas reinicia el recuento por archivo. El análisis actual limita producción a src y separa tests. La línea base E4 se tomó con análisis automático. [E4 y E5](../evidencias/lab2/INDICE.md) · [Medidas de main en Sonar](https://sonarcloud.io/component_measures?id=AlbertoConesaAyala2003_reservasalud).

## 13. Riesgos  ·  Lab 2

| Riesgo | Probabilidad | Impacto | Mitigación y señal |
|---|---|---|---|
| Conocimiento concentrado en el servicio | Alta | Alto | Revisar decisiones entre dos personas y mantener caracterización. Vigilar la concentración inicial del 80 %. |
| Regresión al cambiar las reglas de reserva | Alta | Alto | Congelar estados HTTP, duración y avisos en pruebas antes de extraer puertos. Vigilar el método con V(G)=13. |
| Exposición de datos de una cita | Media | Alto | Acceso mínimo, parámetros enlazados, pruebas de aislamiento y triaje privado según §8. |
| Pruebas inestables por el reloj o SMTP | Alta | Medio | Inyectar reloj y notificador; repetir la suite unitaria sin servicios externos. |

## 14. Mejora continua y revisión  ·  Lab 2

Revisar el plan al cerrar cada laboratorio y antes de cada release. El autor propone cambios con métricas y ADR en un PR. El revisor documenta comentarios y verificaciones; el responsable técnico decide cambios de umbral o excepciones. El historial queda en Git, las revisiones del PR y la tabla de versiones.
