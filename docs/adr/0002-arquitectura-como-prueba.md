# ADR-0002 · Comprobar la arquitectura con import-linter

**Estado:** propuesta para revisión. **Fecha:** 2026-12-01.

## Contexto

La [ADR-0001](0001-arquitectura-hexagonal.md) separa las reglas de citas de PostgreSQL, SMTP y FastAPI. Un import en un modelo compartido puede introducir esas dependencias en los casos de uso aunque las pruebas funcionales sigan pasando.

## Decisión

Mantener tres contratos en `pyproject.toml` y comprobarlos con `lint-imports`. El primero comprueba la dirección de las dependencias entre API, adaptadores, aplicación y dominio. Los otros dos comprueban los paquetes prohibidos para el dominio y la aplicación. Incluir los paquetes externos en el grafo permite seguir la cadena desde el caso de uso hasta la biblioteca que importa el modelo.

## Alternativas

La revisión manual permite valorar el motivo de una dependencia, pero obliga a recorrer cada import indirecto al revisar un cambio. Un test propio con `ast` podría detectar imports directos. Para detectar también los transitivos tendríamos que resolver módulos y mantener nuestro propio recorrido del grafo. Usamos import-linter para automatizar ese recorrido y reservamos la revisión humana para evaluar cambios en las reglas.

## Consecuencias y límites

E11a muestra que al importar SMTP y SQLAlchemy en modelos fallan los contratos del dominio y la aplicación. E11b registra los tres contratos en verde al restaurar modelos. El análisis comprueba dependencias estáticas. Una excepción demasiado amplia en `ignore_imports` podría ocultar dependencias futuras. Toda excepción propuesta debe explicar en la revisión qué import permite y por qué. La incorporación a pre-commit y al pipeline corresponde a la parte I.
