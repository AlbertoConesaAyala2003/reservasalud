#!/usr/bin/env bash
# Las mismas órdenes del Paso G.8: cinco ejecuciones de cada suite y la media por prueba.
# Uso: bash scripts/medir_suites.sh   (o, como evidencia: bash scripts/evidencia.sh E10a "…" bash scripts/medir_suites.sh)
for i in 1 2 3 4 5; do pytest -q -p no:cacheprovider -m caracterizacion --junitxml=/tmp/car$i.xml | tail -1; done
for i in 1 2 3 4 5; do pytest -q -p no:cacheprovider -m "not caracterizacion" --junitxml=/tmp/uni$i.xml | tail -1; done
python3 -c "
import xml.etree.ElementTree as ET
for s in ('car', 'uni'):
    t = [sum(float(c.get('time')) for c in ET.parse(f'/tmp/{s}{i}.xml').getroot().iter('testcase')) for i in range(1, 6)]
    n = sum(1 for _ in ET.parse(f'/tmp/{s}1.xml').getroot().iter('testcase'))
    print(s, n, 'pruebas · media', round(sum(t) / 5, 3), 's ·', round(sum(t) / 5 / n * 1000, 1), 'ms/prueba')
"
