#!/usr/bin/env bash
# Empaqueta docs/evidencias/labN en un .tar.gz con su suma SHA-256, listo para adjuntarlo a la Release.
# Uso: bash scripts/paquete_evidencias.sh            (y después: gh release upload vX.Y.Z <archivos>)
set -eu
. docs/evidencias/estudiante.env
dir="docs/evidencias/lab${LAB}"
[ -d "$dir" ] || { echo "No existe $dir: todavía no habéis guardado ninguna evidencia."; exit 2; }
salida="evidencias-lab${LAB}-${ESTUDIANTE}.tar.gz"
tar -czf "$salida" "$dir"
sha256sum "$salida" > "${salida}.sha256"
echo "Paquete: $salida ($(du -h "$salida" | cut -f1), $(find "$dir" -type f | wc -l) archivos)"
cat "${salida}.sha256"
echo "Adjuntadlo a la Release:  gh release upload <etiqueta> $salida ${salida}.sha256"
