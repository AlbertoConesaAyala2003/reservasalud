# Atajos del proyecto. Cada objetivo equivale al comando que aparece a su derecha.
.PHONY: entorno servicios arrancar parar pruebas caracterizacion unitarias lint arquitectura

entorno:            ## Crea el entorno virtual e instala dependencias
	python3 -m venv .venv && .venv/bin/pip install -r requirements.txt -r requirements-dev.txt \
	  && .venv/bin/pip install --no-deps -e .

servicios:          ## Arranca PostgreSQL y Mailpit en segundo plano
	docker compose up -d --wait postgres mailpit

arrancar:           ## Arranca todo (incluida la API en el puerto 18000)
	docker compose up -d --build

parar:              ## Para y borra SOLO los contenedores y volúmenes de este proyecto
	docker compose down --volumes

pruebas:            ## Toda la suite con cobertura
	.venv/bin/pytest --cov=src --cov-report=term-missing --cov-report=xml

caracterizacion:    ## Solo las pruebas de caracterización
	.venv/bin/pytest -m caracterizacion

unitarias:          ## Solo las pruebas que no necesitan Docker
	.venv/bin/pytest -m "not caracterizacion"

lint:               ## Estilo y errores comunes
	.venv/bin/ruff check . && .venv/bin/ruff format --check .

arquitectura:       ## Contratos de arquitectura (Parte H)
	.venv/bin/lint-imports
