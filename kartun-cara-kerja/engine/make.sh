#!/usr/bin/env bash
# make.sh <project-folder> — align voice (if needed) then render the MP4.
#   REALIGN=1  force re-alignment     STILLS=1.5,4,9  stills only     QUALITY=draft  half size
set -euo pipefail
ENGINE="$(cd "$(dirname "$0")" && pwd)"
PROJ="$(cd "$1" && pwd)"
PY="${PY:-python3}"
cd "$PROJ"
VOICE=$($PY -c "import json;print(json.load(open('project.json')).get('voice','audio/voice.wav'))")
if [ ! -f audio/words.json ] || [ "${REALIGN:-0}" = 1 ] || { [ -f "$VOICE" ] && [ "$VOICE" -nt audio/words.json ]; } || [ project.json -nt audio/words.json ]; then
  $PY "$ENGINE/tools/align.py"
fi
if [ -n "${STILLS:-}" ]; then $PY "$ENGINE/tools/render.py" "$PROJ" --stills "$STILLS"; else $PY "$ENGINE/tools/render.py" "$PROJ"; fi
