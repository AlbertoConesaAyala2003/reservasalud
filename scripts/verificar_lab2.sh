#!/usr/bin/env bash
# Comprueba, sin modificar nada, lo que el Lab 2 espera encontrar en vuestro repositorio.
# Uso (desde la raíz del repositorio, con el entorno virtual activado):
#   bash scripts/verificar_lab2.sh
# Cada línea dice OK o FALTA y en qué Parte de la guía se resuelve.

ok=0; falta=0
bien()  { echo "  OK     $1"; ok=$((ok+1)); }
mal()   { echo "  FALTA  $1  →  $2"; falta=$((falta+1)); }
existe() { [ -e "$1" ] && bien "$1" || mal "$1" "$2"; }
contiene() { grep -q -- "$2" "$1" 2>/dev/null && bien "$3" || mal "$3" "$4"; }

echo "== Documentación (Partes C y D)"
contiene docs/quality/PLAN-ACS.md "v0.1" "Plan de ACS en versión 0.1" "Parte D"
contiene docs/quality/PLAN-ACS.md "RC-1" "Requisitos de calidad medibles (RC-n)" "Parte D"
n_adr=$(ls docs/adr/[0-9][0-9][0-9][0-9]-*.md 2>/dev/null | grep -vc 0000-plantilla)
[ "$n_adr" -ge 3 ] && bien "ADR escritas: $n_adr" || mal "Al menos 3 ADR (hay $n_adr)" "Partes D, H e I"

echo "== Pruebas (Partes E y G)"
n_car=$(grep -h "^def test_" tests/caracterizacion/test_*.py 2>/dev/null | wc -l)
[ "$n_car" -ge 12 ] && bien "Pruebas de caracterización: $n_car funciones" || mal "Al menos 12 funciones de caracterización (hay $n_car)" "Parte E"
grep -q "parametrize" tests/caracterizacion/*.py 2>/dev/null && bien "Pruebas parametrizadas (EP/BVA)" || mal "Pruebas parametrizadas" "Parte E"
existe tests/unit/dobles.py "Parte G"

echo "== Arquitectura (Partes G y H)"
for capa in dominio aplicacion adaptadores api; do existe "src/citas_api/$capa/__init__.py" "Parte G"; done
[ -e src/citas_api/servicio_citas.py ] && mal "servicio_citas.py todavía existe" "Parte G (paso final)" || bien "servicio_citas.py eliminado"
contiene pyproject.toml "include_external_packages = true" "import-linter ve los paquetes externos" "Parte H"
if command -v lint-imports >/dev/null && lint-imports >/dev/null 2>&1; then bien "lint-imports: contratos cumplidos"; else mal "lint-imports en verde" "Parte H"; fi

echo "== Gates (Parte I)"
existe .pre-commit-config.yaml "Paso I.1"
existe .semgrep "Paso I.3"
existe .github/workflows/calidad.yml "Paso I.3"
existe .github/CODEOWNERS "Paso I.5"
existe .github/pull_request_template.md "Parte A"
existe .github/dependabot.yml "Paso A.6"
existe sonar-project.properties "Paso I.2"
if [ -e sonar-project.properties ] && ! grep -q "REEMPLAZA" sonar-project.properties; then bien "sonar-project.properties con vuestras claves"; else mal "sonar-project.properties con vuestras claves" "Paso I.2"; fi
if grep -q "python-multipart==0.0.17" requirements.txt; then mal "python-multipart 0.0.17 sigue en el lockfile" "Paso I.4"; else bien "Dependencia vulnerable resuelta"; fi

NLAB=2; PASO_IA="Paso A.7"; EVIDENCIAS="E1 E2 E3 E4 E5 E6 E7 E8 E9 E10 E11 E12 E13 E14 E15"

echo "== Declaración de uso de IA (sección 4.5)"
ia="docs/lab${NLAB}-ia.md"
existe "$ia" "${PASO_IA} (D1)"
contiene "$ia" "He leído la política de uso de IA de la asignatura." "Primera línea obligatoria de la declaración" "${PASO_IA}"
n_ent=$(grep -c "^## Entrada [0-9]" "$ia" 2>/dev/null); n_ent=${n_ent:-0}
if grep -qx "No he usado IA\." "$ia" 2>/dev/null && [ "$n_ent" -gt 0 ]; then mal "«No he usado IA.» y $n_ent entradas a la vez" "sección 4.5"; else bien "Declaración coherente ($n_ent entradas)"; fi
ag=$(ls -d .claude CLAUDE.md AGENTS.md .cursor 2>/dev/null | tr '\n' ' ')
[ -z "$ag" ] && bien "Sin archivos de agente" || mal "Archivos de agente en el repositorio: $ag" "${PASO_IA} (D2)"
co=$(git log --format=%B 2>/dev/null | grep -i -c -E "co-authored-by:.*(claude|copilot|cursor|codex|openai|anthropic|gemini|chatgpt)")
[ "${co:-0}" -eq 0 ] && bien "Ningún commit con una IA como coautora" || mal "$co commits con una IA como coautora" "sección 4.5 (D2)"
marcas=$(grep -rl -E "contentReference|oaicite|utm_source=chatgpt\.com|utm_source=gemini" docs --exclude-dir=evidencias 2>/dev/null | tr '\n' ' ')
[ -z "$marcas" ] && bien "Sin marcas de texto generado en docs/" || mal "Marcas de texto generado en: $marcas" "sección 4.5 (D5)"

echo "== Evidencias como código (sección 4.6)"
cfg=docs/evidencias/estudiante.env
lab_cfg=$(grep "^LAB=" "$cfg" 2>/dev/null | cut -d= -f2)
if grep -Eq "^ESTUDIANTE=E[0-9]{3}$" "$cfg" 2>/dev/null && [[ "$lab_cfg" =~ ^[0-9]+$ ]] && [ "$lab_cfg" -ge "$NLAB" ]; then bien "estudiante.env con vuestro código (LAB=$lab_cfg)"; else mal "docs/evidencias/estudiante.env con ESTUDIANTE=E0NN y LAB=${NLAB}" "${PASO_IA}"; fi
ed="docs/evidencias/lab${NLAB}"
existe "$ed/INDICE.md" "${PASO_IA}"
faltan=""
for e in $EVIDENCIAS; do
  compgen -G "$ed/${e}_*" >/dev/null || compgen -G "$ed/${e}[a-z]_*" >/dev/null || compgen -G "$ed/capturas/${e}[_.a-z]*" >/dev/null || faltan="$faltan $e"
done
[ -z "$faltan" ] && bien "Todas las evidencias guardadas ($(echo $EVIDENCIAS | wc -w))" || mal "Evidencias sin guardar:$faltan" "punto de control de cada una"
if [ -f "$cfg" ]; then
  est=$(grep "^ESTUDIANTE=" "$cfg" | cut -d= -f2)
  ajenas=$(grep -L "alumno=${est} " "$ed"/E*.txt 2>/dev/null | tr '\n' ' ')
  [ -z "$ajenas" ] && bien "Todas las evidencias llevan vuestro código" || mal "Evidencias con otro código de alumno: $ajenas" "sección 4.6 (D6)"
fi

echo
echo "Resultado: $ok OK · $falta FALTA"
[ "$falta" -eq 0 ]
