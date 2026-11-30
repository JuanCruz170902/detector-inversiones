#!/usr/bin/env bash
# Abre un issue con las alertas nuevas de aviso.md. GitHub notifica por mail al dueño del repo (mención incluida).
set -euo pipefail
ORIGEN="${1:-detector}"
gh label create alerta --color D93F0B --description "Alertas del detector" 2>/dev/null || true
{
  echo "@${GITHUB_REPOSITORY_OWNER} nuevas alertas del detector (${ORIGEN}):"
  echo
  cat aviso.md
  echo
  echo "Tablero: https://${GITHUB_REPOSITORY_OWNER,,}.github.io/${GITHUB_REPOSITORY#*/}/"
  echo
  echo "_Herramienta personal de análisis. No es asesoramiento financiero._"
} > cuerpo.md
N=$(grep -c '^- ' aviso.md || true)
ALTAS=$(grep -c '🔴' aviso.md || true)
gh issue create --title "Alertas $(TZ=America/Argentina/Buenos_Aires date +'%d/%m %H:%M'): ${N} nuevas (${ALTAS} altas)" \
  --body-file cuerpo.md --label alerta
