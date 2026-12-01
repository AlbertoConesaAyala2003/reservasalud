# Índice de evidencias · Lab 2 · E014

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo | [E1_20261201T144410Z.txt](E1_20261201T144410Z.txt) | `b535c9d` | [PR #6](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/6) |
| E2 | Push directo a main rechazado por el ruleset | [E2_20261201T144411Z.txt](E2_20261201T144411Z.txt) | `64b64c9` | [PR #6](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/6) |
| E2b | Ruleset activo en el repositorio | [E2b_20261201T144414Z.txt](E2b_20261201T144414Z.txt) | `b535c9d` | [PR #6](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/6) |
| E3 | Reserva, historial, SMS en Mailpit y tres rechazos HTTP. Salida de la prueba ejecutada desde Windows contra el mismo commit. | [E3_20261201T145557Z.txt](E3_20261201T145557Z.txt) | `8a8392c` | [PR #8](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/8) |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261201T150422Z.txt](E4_20261201T150422Z.txt) | `b52685c` | [PR #10](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/10) |
| E5 | Frecuencia de cambio, autoría y complejidad con Ruff | [E5_20261201T150947Z.txt](E5_20261201T150947Z.txt) | `55ad5f3` | [PR #16](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/16) |
| E6 | Caracterización en PostgreSQL y Mailpit aislados | [E6_20261201T155321Z.txt](E6_20261201T155321Z.txt) | `1be0bbc` | [PR #21](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/21) |
| E7a | Contrato de parametrización con teléfono sintético antes del ajuste | [E7a_20261201T163648Z.txt](E7a_20261201T163648Z.txt) | `75863c8` | [PR #23](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/23) |
| E7b | Contrato de parametrización tras la corrección | [E7b_20261201T163649Z.txt](E7b_20261201T163649Z.txt) | `3e1876c` | [PR #23](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/23) |
| E6 | Caracterización completa tras corregir el historial | [E6_20261201T163650Z.txt](E6_20261201T163650Z.txt) | `3e1876c` | [PR #23](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/23) |
| E8 | Segunda revisión con IA, auditada en docs/revision-estructural.md | [E8_revision-ia.md](E8_revision-ia.md) | `ebe5b5f` | Chat de Codex |
| E9 | Caracterización sin el servicio heredado y commits de migración | [E9_20261201T165114Z.txt](E9_20261201T165114Z.txt) | `f424719` |  |
| E10a | Cinco ejecuciones de caracterización y unitarias | [E10a_20261201T165212Z.txt](E10a_20261201T165212Z.txt) | `1a79cda` |  |
| E10b | Unitarias sin contenedores en ejecución | [E10b_20261201T165258Z.txt](E10b_20261201T165258Z.txt) | `1a79cda` |  |
| E11a | Dependencias temporales en el dominio rompen dos contratos | [E11a_20261201T170137Z.txt](E11a_20261201T170137Z.txt) | `27621ab` | [PR #31](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/31) |
| E11b | Tres contratos cumplidos tras retirar los imports temporales | [E11b_20261201T170137Z.txt](E11b_20261201T170137Z.txt) | `27621ab` | [PR #31](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/31) |
| E12a | Gitleaks bloquea en staging una credencial sintética | [E12a_20261201T171547Z.txt](E12a_20261201T171547Z.txt) | `70df3aa` | [PR #33](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/33) |
| E12b | El hook de arquitectura rechaza SQLAlchemy en dominio | [E12b_20261201T171548Z.txt](E12b_20261201T171548Z.txt) | `70df3aa` | [PR #33](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/33) |
| E13a | G1 bloquea las cuatro CVE de python-multipart; G2 pasa con cobertura | [E13a_20261201T171711Z.txt](E13a_20261201T171711Z.txt) | `70df3aa` | [CI · intento 2](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46700438666/attempts/2) |
| E13b | Los cuatro jobs de G1 y G2 pasan tras retirar la dependencia | [E13b_20261201T172016Z.txt](E13b_20261201T172016Z.txt) | `48046c7` | [CI](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46701482791) |
| E14b | G3 rechaza el PR #35 sin aprobación con los cuatro controles en verde | [E14b_20261201T172746Z.txt](E14b_20261201T172746Z.txt) | `9825d3c` | [PR #35](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/35) |
| E14c | G3 exige revisión del propietario en el PR #35 | [E14c_20261201T172747Z.txt](E14c_20261201T172747Z.txt) | `9825d3c` | [PR #35](https://github.com/AlbertoConesaAyala2003/reservasalud/pull/35) |
| E14a | G1 bloquea el PR #34 mediante la regla local de Semgrep | [E14a_20261201T172950Z.txt](E14a_20261201T172950Z.txt) | `9825d3c` | [CI #34](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46703522672) |
| E14d | G2 bloquea el PR #36 por cobertura de código nuevo | [E14d_20261201T173010Z.txt](E14d_20261201T173010Z.txt) | `9825d3c` | [CI #36](https://github.com/AlbertoConesaAyala2003/reservasalud/actions/runs/46703052719) |
| E15 | Release v1.0.0 publicada con notas, paquete E014 y SHA-256 verificado tras descargar | [E15_20261201T175526Z.txt](E15_20261201T175526Z.txt) | `6d0075e` | [Release v1.0.0](https://github.com/AlbertoConesaAyala2003/reservasalud/releases/tag/v1.0.0) |
