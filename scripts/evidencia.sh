#!/usr/bin/env bash
# Guarda la salida de una orden como evidencia verificable (evidencia como código).
# Uso, desde la raíz del repositorio:
#   bash scripts/evidencia.sh ID "qué demuestra" orden [argumentos...]
#   bash scripts/evidencia.sh E6 "Caracterización en verde" pytest -m caracterizacion -v
# Si la orden lleva tuberías (|) o varias órdenes, envolvedla: bash -c '...'
# Escribe docs/evidencias/labN/ID_HORA.txt con una cabecera (alumno, repositorio, rama,
# commit y hora UTC), la salida completa y el código de salida, y añade una fila a INDICE.md.
# Una evidencia en rojo también es una evidencia: el script termina siempre con 0.
set -u
if [ $# -lt 3 ]; then
  echo "Uso: bash scripts/evidencia.sh ID \"qué demuestra\" orden [argumentos...]"; exit 2
fi
cfg=docs/evidencias/estudiante.env
if [ ! -f "$cfg" ]; then
  echo "Falta $cfg. Copiad plantillas/estudiante.env y poned vuestro código de clase (E0NN) y el laboratorio."; exit 2
fi
# shellcheck disable=SC1090
. "$cfg"
if ! [[ "${ESTUDIANTE:-}" =~ ^E[0-9]{3}$ ]]; then
  echo "ESTUDIANTE en $cfg debe ser vuestro código de clase: una E y tres dígitos (por ejemplo, E017)."; exit 2
fi
id=$1; que=$2; shift 2
dir="docs/evidencias/lab${LAB:?Falta LAB en $cfg}"
mkdir -p "$dir"
sello=$(date -u +%Y%m%dT%H%M%SZ)
commit=$(git rev-parse --short HEAD 2>/dev/null || echo sin-commit)
rama=$(git branch --show-current 2>/dev/null || echo sin-rama)
repo=$(git remote get-url origin 2>/dev/null | sed -E 's#^(git@github\.com:|https://github\.com/)##; s#\.git$##')
arch="$dir/${id}_${sello}.txt"
{
  echo "== EVIDENCIA ${id} · alumno=${ESTUDIANTE} · repo=${repo:-sin-remoto} · rama=${rama} · commit=${commit} · hora=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "== QUÉ DEMUESTRA: ${que}"
  echo "== ORDEN: $*"
  echo
} > "$arch"
"$@" >> "$arch" 2>&1
rc=$?
{ echo; echo "== CÓDIGO DE SALIDA: ${rc}"; } >> "$arch"
indice="$dir/INDICE.md"
if [ ! -f "$indice" ]; then
  {
    echo "# Índice de evidencias · Lab ${LAB} · ${ESTUDIANTE}"
    echo
    echo "| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |"
    echo "|---|---|---|---|---|"
  } > "$indice"
fi
echo "| ${id} | ${que} | [$(basename "$arch")]($(basename "$arch")) | \`${commit}\` |  |" >> "$indice"
tail -n 20 "$arch"
echo
echo "Evidencia guardada en ${arch} (código de salida ${rc})."
echo "Si la evidencia tiene un PR o una ejecución del pipeline, pegad su enlace en la última columna de ${indice}."
exit 0
