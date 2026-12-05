#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

SCENE="${1:?Usage: generate-scene.sh SCENE [BATCH] [SEED]}"
BATCH="${2:-4}"
SEED="${3:-$(python3 -c 'import secrets; print(secrets.randbits(48))')}"
URL="${COMFY_URL:-http://127.0.0.1:7860}"

if [[ ! "$SCENE" =~ ^[a-zA-Z0-9_-]+$ ]]; then
    echo "Invalid scene identifier" >&2
    exit 1
fi

PROMPT="prompts/${SCENE}.txt"

for FILE in \
    "$PROMPT" \
    prompts/style.txt \
    prompts/negative.txt \
    workflows/cinematic.json \
    scripts/generate.py
do
    if [[ ! -f "$FILE" ]]; then
        echo "Missing file: $FILE" >&2
        exit 1
    fi
done

curl -fsS "$URL/system_stats" > /dev/null

POSITIVE="$(cat "$PROMPT"), $(cat prompts/style.txt)"
NEGATIVE="$(cat prompts/negative.txt)"

mkdir -p "images/candidates/$SCENE"

LOG="images/candidates/$SCENE/seed-${SEED}.log"

python3 scripts/generate.py "$POSITIVE" \
    --negative "$NEGATIVE" \
    --workflow workflows/cinematic.json \
    --url "$URL" \
    --seed "$SEED" \
    --batch "$BATCH" \
    --prefix "micromegas/$SCENE/seed-$SEED" \
    2>&1 | tee -a "$LOG"
