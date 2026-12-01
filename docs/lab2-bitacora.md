# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

### 1 de diciembre de 2026 · Preparación y Parte A

La evidencia E1 registra Python 3.12.3, Git 2.43.0, Docker 27.2.0, Compose v2.29.2-desktop.2 y Make 4.3. Compose v2 proporciona el subcomando `docker compose` que usa el laboratorio. Docker volvió a responder tras reiniciar la integración con Ubuntu. La consulta de contenedores no encontró `oralab-26ai`.

La plantilla de revisión llegó a main en el [PR #2](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/2). El [PR #4](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/4) activó la configuración de Dependabot, incluido el grupo de parches de seguridad de pip. GitHub confirmó las alertas activas y las actualizaciones automáticas habilitadas.

GitHub rechazó el envío directo del commit vacío con GH013 y código 1 (E2). La consulta del ruleset confirmó que «main protegida» está activo (E2b).

### Parte B · Reglas del servicio heredado

Reglas identificadas por lectura de `ServicioCitas` en la versión `8a8392c`. Las verificaciones HTTP se registran por separado.

| Operación | Condición que rechaza | HTTP | Mensaje |
|---|---|---:|---|
| Reservar | Especialidad fuera del catálogo | 422 | Especialidad desconocida |
| Reservar | Nombre o teléfono vacío | 422 | Faltan datos del paciente |
| Reservar | Tras quitar espacios y signos + iniciales, quedan menos de nueve caracteres o alguno no es un dígito | 422 | Teléfono no válido |
| Reservar | Fecha que el servicio no puede interpretar | 422 | Fecha no válida |
| Reservar | Inicio anterior a la hora del sistema | 422 | No se puede reservar en el pasado |
| Reservar | Inicio en sábado o domingo | 422 | La consulta no abre en fin de semana |
| Reservar | Minuto distinto de 00, 15, 30 o 45, o segundos distintos de cero | 422 | Las citas empiezan cada 15 minutos |
| Reservar | Inicio anterior a las 08:00 o posterior a las 19:30 | 422 | Fuera del horario de consulta |
| Reservar | Todos los profesionales de la especialidad tienen una cita activa con el mismo inicio | 409 | No hay profesionales libres |
| Cancelar | Identificador inexistente | 404 | La cita no existe |
| Cancelar | Cita ya cancelada | 409 | La cita ya estaba cancelada |
| Cancelar | La cita ya empezó | 409 | La cita ya ha pasado |
| Cancelar | Faltan menos de 24 horas | 409 | Solo se puede cancelar con 24 horas de antelación |

La reserva elige al primer profesional disponible por orden de identificador. Cardiología dura 45 minutos, dermatología y medicina general duran 30. El servicio comprueba coincidencias de inicio, así que dos citas con inicios distintos pueden solaparse. Una cancelación válida conserva la fila con estado `cancelada`. Ambas operaciones guardan el cambio antes de enviar el aviso por SMTP.

#### Mapa de componentes

```mermaid
flowchart LR
    Cliente["Navegador o curl"] -->|HTTP| API["main.py · FastAPI"]
    API --> Servicio["ServicioCitas"]
    Servicio -->|SQL| BD[(PostgreSQL)]
    Servicio -->|SMTP| Mail[Mailpit]
    Servicio -->|Hora actual| Reloj[Reloj del sistema]
    linkStyle 2,3,4 stroke:#c62828,stroke-width:3px
```

Las tres flechas rojas explican qué hace falta controlar para probar la reserva. El constructor abre la base de datos, la reserva consulta la hora real y una operación válida intenta entregar correo. Una prueba aislada necesita sustituir esas tres dependencias para que sus resultados sean repetibles.

Las pruebas HTTP desde Windows registraron las citas 1, 2 y 3 con respuesta 201, historial 200 y un aviso en Mailpit por referencia. Las solicitudes con especialidad desconocida, teléfono no válido y hora fuera de consulta devolvieron 422. Los servicios se levantaron con Docker Desktop desde el mismo commit que main en los puertos 18000 y 18025.

### Parte C.1 · Línea base de SonarQube Cloud

El análisis automático del 1 de diciembre de 2026 a las 16:03 (Madrid) corresponde a `main`, commit `b52685c`. El proyecto usa la versión anterior como referencia para el código nuevo. La tabla recoge medidas del conjunto del proyecto. [Panel de SonarQube](https://sonarcloud.io/project/overview?id=AlbertoConesaAyala2003_reservasalud).

| Medida | Valor | Interpretación |
|---|---:|---|
| Líneas de código | 622 | Líneas de código contabilizadas por el analizador. |
| Mantenibilidad | A · 18 incidencias | Calificación global A con 18 problemas de mantenibilidad identificados. |
| Deuda técnica | 36 min | Esfuerzo estimado por Sonar para resolver los problemas de mantenibilidad. |
| Ratio de deuda técnica | 0,2 % | Coste estimado de corrección respecto al coste estimado de desarrollo. |
| Vulnerabilidades | 9 | Hallazgos de seguridad señalados por el análisis estático, pendientes de evaluación. |
| Security Hotspots | 0 | El analizador no clasificó puntos para revisión en esta categoría. |
| Líneas duplicadas | 0,0 % | Porcentaje de duplicación comunicado para el código analizado. |

### Parte C.2 · Complejidad del servicio

Medición de `src/` con Ruff 0.17.6 sobre `b1a54ed`. El comando `ruff check src` encontró un aviso B904 en `servicio_citas.py:79`: al transformar el error de fecha en HTTP 422, el código no indica expresamente la relación con el `ValueError` original.

Para reproducir la medición de McCabe:

```bash
.venv/bin/ruff check src --select C901 --config 'lint.mccabe.max-complexity=1' --output-format concise
```

| Método | V(G) |
|---|---:|
| crear_tablas | 3 |
| reservar | 13 |
| cancelar | 5 |
| historial | 2 |

En `cancelar` hay cuatro decisiones: ¿existe la cita?, ¿sigue activa?, ¿ya empezó?, ¿faltan menos de 24 horas? Cada rechazo termina el método. Si supera los cuatro controles, se cancela la cita. Por tanto, V(G) = 4 + 1 = 5, en consonancia con Ruff. Cinco casos cubren esos caminos independientes. Los dos primeros terminan antes de consultar el reloj. Los otros tres pueden ejercitarse con fechas alejadas de los límites, pero para comprobar exactamente la frontera de 24 horas de forma repetible conviene inyectar un reloj fijo.

Propongo V(G) ≤ 10 por función para código nuevo. Este límite señalaría `reservar` (13), que concentra validación, elección de profesional y persistencia, y permitiría `cancelar` (5). El umbral 1 se usó solo para medir todos los métodos con decisiones. Ambos comandos devolvieron código 1 por los hallazgos indicados.

### Parte C.3 · Frecuencia de cambio y concentración del mantenimiento

Base de cálculo: `main` en `6fd868d`. Se cuentan los commits que tocaron cada ruta, incluida su creación. Ruff 0.17.6 con umbral C901 de 0 permite sumar también las funciones de complejidad 1.

| Archivo | Commits | Suma de V(G) | Commits × suma |
|---|---:|---:|---:|
| `src/citas_api/servicio_citas.py` | 10 | 24 (1 + 3 + 13 + 5 + 2) | 240 |
| `src/citas_api/main.py` | 3 | 5 (cinco funciones de 1) | 15 |

El servicio alcanza una puntuación **16 veces mayor** que la entrada HTTP (240 frente a 15). Su historial reúne cambios en horarios, teléfonos, cancelación y avisos. Conviene empezar por caracterizar el comportamiento de ese archivo antes de modificarlo.

Marta Ruiz hizo 8 de sus 10 cambios (80 %) y Óscar Lema los otros 2. Si Marta dejara el equipo, habría riesgo de perder contexto sobre decisiones de negocio. La autoría permite medir concentración, pero por sí sola no determina cuántas personas podrían mantener el módulo.

De los 15 mensajes de la etiqueta `lab2-inicio`, 4 (26,7 %) siguen Conventional Commits: «fix: cardiología dura 45 minutos», «docs: README», «feat(dominio): módulo agenda para la refactorización» y «chore: punto de partida del Lab 2». El criterio es un tipo seguido de un ámbito opcional, dos puntos, espacio y descripción.

Para reproducir el recuento: `git shortlog -sn 6fd868d -- src/citas_api/servicio_citas.py` muestra los autores; `git log lab2-inicio --format=%s` lista los 15 títulos originales.

### Parte C.4 · Ratio de deuda técnica

¿Qué parte del coste de desarrollo representa la deuda estimada? En E4, SonarQube contó 622 líneas y estimó 36 minutos de corrección. Con el supuesto de 30 minutos por línea, el coste de desarrollo es 622 × 30 = 18 660 minutos. El cociente es 36 / 18 660 ≈ 0,001929. Al expresarlo como porcentaje resulta 0,1929 %, que redondeado a una decimal da 0,2 %, igual que en E4. Con deuda cero el resultado sería 0 %; con 18 660 minutos de deuda sería 100 %.

Corresponde la calificación A (hasta el 5 %). Es una estimación del esfuerzo asociado a los problemas de mantenibilidad detectados. Para decidir dónde añadir pruebas también importa que reservar tenga 13 caminos independientes y que una persona haya hecho 8 de los 10 cambios del servicio. Por eso priorizamos las pruebas de caracterización del servicio aun con una calificación A.

E5 conserva los recuentos de Git y los resultados de Ruff. El código de salida 1 corresponde a los cuatro métodos que superan el umbral de medición C901 fijado en 1.

## Sesión 2 (Partes D a F)

### Parte E · Caracterización del comportamiento de 0.9

E6 registra 26 pruebas superadas en 5,41 s. Se emplearon PostgreSQL y Mailpit exclusivos para pruebas, con puertos locales 25432, 21025 y 28025. La fixture reinicia datos antes de cada caso.

| Clase de inicio | Ejemplo | HTTP esperado y observado |
|---|---|---|
| Antes de apertura | 07:45 | 422 |
| Laborable y múltiplo de 15 | 08:15 | 201 |
| Después del último inicio | 19:45 | 422 |
| Minuto fuera de la cuadrícula | 10:07 | 422 |
| Fin de semana | Sábado y domingo a las 10:00 | 422 |

| Frontera | Justo debajo | En el límite | Justo encima |
|---|---|---|---|
| Apertura | 07:45 → 422 | 08:00 → 201 | 08:15 → 201 |
| Último inicio | 19:15 → 201 | 19:30 → 201 | 19:45 → 422 |

Una reserva de cardiología a las 19:30 termina a las 20:15. También se observó que dos citas solapadas con inicios distintos pueden tener la misma profesional. Se registró el comportamiento en un [Issue de seguimiento](https://github.com/AlbertoConesaAyala2003/reservasalud/issues/20). La cancelación con antelación libera el hueco y envía el aviso una vez. La frontera exacta de 24 horas necesita un reloj controlado para ser reproducible a cualquier hora y día de la semana; se comprobará al introducir el puerto de reloj en G.


## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)

### E.5 · Corrección del historial (Issue #22)

El PR #21 se fusionó en main (3d58fca) tras la aprobación de matteoconcio. E7a registra un fallo del contrato de parametrización con un teléfono ficticio en 75863c8. Esta prueba defensiva sustituye la reproducción del ataque del enunciado. Tras separar el parámetro del texto SQL en 3e1876c, E7b pasa. E6 registra 28 pruebas aprobadas en 2,79 s con PostgreSQL y Mailpit aislados, incluida la comprobación de que dos pacientes solo ven sus propias citas. El cierre del aviso privado queda pendiente de la fusión de la corrección.

### Cierre de E.5 y revisión estructural F.1–F.3

El PR #23 se integró en main (ebe5b5f) y cerró el Issue #22. El aviso quedó cerrado en privado el 1 de diciembre de 2026 a las 16:42 UTC. La revisión estructural y E8 documentan cuatro observaciones iniciales y ocho comentarios de la segunda lectura con sus comprobaciones. F.4 queda pendiente de la revisión del plan y la caracterización del repositorio asignado.

### G.2–G.6 · Migración del servicio

El PR #25 entró en main (deb426a) y cerró #24. Los puertos sustituyen las dependencias de PostgreSQL, SMTP y del reloj del sistema. El reloj inyectado permite evaluar el límite de cancelación con un instante fijo. Se conservaron los puertos locales de conexión, la asignación por orden y el comportamiento del Issue #20. La prueba de enlace del parámetro SQL pasó al nuevo adaptador. Las 28 pruebas de caracterización pasaron en cada paso y tras retirar el servicio heredado (E9).

### G.7–G.8 · Pruebas con dobles y medición

El repositorio en memoria guarda las citas, el notificador espía registra los avisos y el reloj fijo permite cancelar con 24 h 01 min y con 24 h exactas. Con 23 h 59 min la operación falla, la cita continúa activa y no sale aviso de cancelación. Las nueve pruebas unitarias pasaron con cero contenedores en ejecución (E10b). Se cumple RC-3 del plan. Después se restauraron los cinco contenedores del laboratorio.

E10a recoge cinco ejecuciones por suite. Según el tiempo por caso de JUnit, la caracterización (28 casos) promedió 89,3 ms por caso y las unitarias (9 casos), 1,6 ms. Para 400 casos de caracterización: 400 × 89,3 ms = 35,72 s. Con 360 unitarias y 40 de caracterización: 360 × 1,6 + 40 × 89,3 = 4148 ms (4,148 s), unas 8,61 veces más rápida. Son estimaciones a partir de medias redondeadas, excluyen el arranque de pytest. En los extremos la fórmula da 35,72 s con 0 % unitarias y 0,64 s con 100 %.

### H · Contratos de arquitectura

Se integraron el PR #27 (34b49bd) y el PR #29 (5fdd89a). Antes de fusionar el segundo se comprobó que la aprobación correspondía al commit 6431d73 y que su diff era idéntico tras cambiar la base a main.

La prueba E11a añadió temporalmente dos imports a dominio.modelos. Los casos de uso importan ese módulo y por tanto adquieren sus dependencias de forma transitiva. Import-linter mostró ambas cadenas y terminó con código 1 (un contrato cumplido y dos rotos). Tras retirar los imports, E11b terminó con código 0 (tres contratos cumplidos). La ADR-0002 documenta la decisión y sus límites.

### I.1–I.4 · Controles locales y CI

El PR #31 se integró en main (ded026f). En el PR #33, G0 pasó con todos los archivos. Gitleaks identificó inicialmente la clave pública del proyecto Sonar como posible secreto. La excepción exige simultáneamente el identificador público exacto y el archivo sonar-project.properties. La comprobación E12a bloqueó un secreto sintético y E12b bloqueó una dependencia prohibida del dominio.

Se desactivó Automatic Analysis en ReservaSalud y se configuró el secreto de Actions para el análisis con cobertura. En el segundo intento de CI pasaron pruebas, Semgrep y Sonar way. Trivy rechazó python-multipart 0.0.17 con cuatro hallazgos. E13a enlaza la ejecución y la ADR-0003 documenta por qué se retiró la dependencia. Tras desinstalarla, las 37 pruebas locales pasaron.

E13b registra los cuatro jobs en verde en 48046c7. GitHub confirmó permiso de escritura del revisor y cero errores de sintaxis en CODEOWNERS. La activación de la regla definitiva de main queda pendiente de la aprobación y fusión del PR #33.

### I.5–I.6 · Protección efectiva y pruebas de bloqueo

El PR #33 se integró en main (9825d3c) tras verificar la aprobación de matteoconcio sobre d363f1e y los cuatro jobs en verde. La regla activa exige una aprobación de CODEOWNERS, descarta aprobaciones anteriores si se suben cambios, exige aprobación del último push y conversaciones resueltas. También exige rama actualizada y los cuatro checks emitidos por GitHub Actions. La lista de excepciones está vacía.

- G0: E12a y E12b documentan el bloqueo local de una credencial sintética y de un import prohibido.
- G1: en el PR #34 el primer ensayo activó una regla del registro p/python. En el segundo, la regla propia sql-construida-con-cadenas produjo un hallazgo bloqueante al recibir una de dos consultas fijas elegidas en tiempo de ejecución (E14a). La sonda no utiliza datos de pacientes ni ejecuta SQL.
- G2: Sonar rechazó el PR #36 con cobertura de código nuevo del 0 % frente al 80 % exigido. Los otros tres jobs pasaron (E14d).
- G3: los cuatro jobs del PR #35 pasaron. GitHub rechazó el intento ordinario de fusión con código 1. El estado era BLOCKED y la decisión REVIEW_REQUIRED (E14b y E14c).

Los PR de prueba #34, #35 y #36 se cerraron sin fusionar y sus ramas se retiraron. El cambio permanente de esta rama contiene la bitácora, el índice y las salidas de las pruebas.

### J.1 · Candidato v1.0.0

El PR #37 se integró en main (9561c30) tras la aprobación de matteoconcio sobre 4b4dab5 y cuatro controles aprobados. Se actualizó la versión del paquete y se midió el cierre del plan. Las 37 pruebas pasaron y Ruff situó el máximo de complejidad en 8. Sonar registró una incidencia de seguridad en el análisis global, aunque el PR documental había superado su control sobre código nuevo.

El verificador suministrado dio 29 OK y 3 FALTA. Dos corresponden al archivo de IA y a su primera línea: el PDF, §4.5 y A.7, declara ese archivo voluntario. La tercera es E15, que la guía genera después de publicar la release y subir el paquete. E8 está disponible en el índice. La revisión cruzada de F.4 sigue pendiente.

El PR #41 retiró la conexión predeterminada. Se fusionó en f26158b con aprobación sobre 80cabe9. El análisis global de ese commit pasó Sonar way con 0 vulnerabilidades, 0 hotspots y 99,3 % de cobertura. El plan recoge las métricas de este análisis y las 37 pruebas volvieron a pasar tras sincronizar la rama. [CI de main](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46706977864).

### J.2 · Publicación y comprobación de E15

El PR #39 se fusionó después de la aprobación de matteoconcio sobre 977278f y de pasar los cuatro controles. La etiqueta v1.0.0 apunta al commit de fusión 6d0075e. El paquete contiene los 25 archivos del directorio de evidencias de ese commit. Se descargaron de GitHub el paquete y su archivo SHA-256 y la comprobación devolvió OK. La evidencia E15 se registró después de publicar los adjuntos. [Release v1.0.0](https://github.com/AlbertoConesaAyala2003/reservasalud/releases/tag/v1.0.0).
