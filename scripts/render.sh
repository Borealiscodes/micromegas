#!/usr/bin/env bash

set -euo pipefail
export LC_ALL=C

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

TIMELINE="${TIMELINE:-manifests/timeline.tsv}"
AUDIO="${AUDIO:-The Measure of Things Unseen.mp3}"

WIDTH="${WIDTH:-1280}"
HEIGHT="${HEIGHT:-720}"
FPS="${FPS:-25}"
CRF="${CRF:-18}"
PRESET="${PRESET:-fast}"
ZOOM="${ZOOM:-1.12}"

CACHE="renders/cache/${WIDTH}x${HEIGHT}-${FPS}"
OUTPUT="${OUTPUT:-renders/micromegas-${WIDTH}x${HEIGHT}.mp4}"

mkdir -p "$CACHE"

for tool in ffmpeg ffprobe sha256sum awk
do
    command -v "$tool" >/dev/null || {
        echo "Missing dependency: $tool" >&2
        exit 1
    }
done

[[ -f "$AUDIO" ]] || {
    echo "Missing audio: $AUDIO" >&2
    exit 1
}

[[ -f "$TIMELINE" ]] || {
    echo "Missing timeline: $TIMELINE" >&2
    exit 1
}

CONCAT="$(mktemp "$CACHE/concat.XXXXXX")"
trap 'rm -f "$CONCAT"' EXIT

INDEX=0
PREVIOUS_END=0

while IFS=$'\t' read -r START END SCENE CANDIDATE MOTION
do
    [[ "$START" == "start_ms" ]] && continue
    [[ -z "$START" ]] && continue

    if (( START != PREVIOUS_END || END <= START )); then
        echo "Invalid timeline at scene $SCENE" >&2
        exit 1
    fi

    PREVIOUS_END="$END"
    INDEX=$((INDEX + 1))

    mapfile -t IMAGES < <(
        find "images/accepted/$SCENE" \
            -maxdepth 1 -type f -name '*.png' \
            | sort
    )

    IMAGE="${IMAGES[$((CANDIDATE - 1))]:-}"

    if [[ -z "$IMAGE" || ! -f "$IMAGE" ]]; then
        echo "Missing candidate $CANDIDATE for $SCENE" >&2
        exit 1
    fi

    # Quantize absolute boundaries rather than individual durations.
    FIRST_FRAME=$(( (START * FPS + 500) / 1000 ))
    LAST_FRAME=$(( (END * FPS + 500) / 1000 ))
    FRAMES=$(( LAST_FRAME - FIRST_FRAME ))

    if (( FRAMES < 2 )); then
        echo "Shot too short: $SCENE" >&2
        exit 1
    fi

    LAST=$((FRAMES - 1))
    T="(on/$LAST)"
    EASE="($T*$T*(3-2*$T))"

    X="iw/2-iw/zoom/2"
    Y="ih/2-ih/zoom/2"

    case "$MOTION" in
        in)
            Z="1+($ZOOM-1)*$EASE"
            ;;
        out)
            Z="$ZOOM-($ZOOM-1)*$EASE"
            ;;
        left)
            Z="$ZOOM"
            X="(iw-iw/zoom)*(1-$EASE)"
            ;;
        right)
            Z="$ZOOM"
            X="(iw-iw/zoom)*$EASE"
            ;;
        still)
            Z="1"
            ;;
        *)
            echo "Unknown motion: $MOTION" >&2
            exit 1
            ;;
    esac

    IMAGE_HASH="$(sha256sum "$IMAGE" | awk '{print $1}')"

    KEY="$(
        printf '%s\n' \
            "$IMAGE_HASH" "$FRAMES" "$MOTION" \
            "$WIDTH" "$HEIGHT" "$FPS" \
            "$ZOOM" "$CRF" "$PRESET" "renderer-v1" \
            | sha256sum | cut -c1-20
    )"

    CLIP="$CACHE/$KEY.mp4"

    printf '[%02d] %s | candidate %s | %s | %s frames\n' \
        "$INDEX" "$SCENE" "$CANDIDATE" "$MOTION" "$FRAMES"

    if [[ ! -s "$CLIP" ]]; then

        FILTER="scale=3840:2160:force_original_aspect_ratio=increase"
        FILTER="$FILTER,crop=3840:2160,setsar=1"
        FILTER="$FILTER,zoompan=z='$Z':x='$X':y='$Y'"
        FILTER="$FILTER:d=$FRAMES:s=${WIDTH}x${HEIGHT}:fps=$FPS"

        ffmpeg -nostdin -hide_banner -loglevel error -y \
            -i "$IMAGE" \
            -vf "$FILTER" \
            -frames:v "$FRAMES" \
            -an \
            -c:v libx264 \
            -preset "$PRESET" \
            -crf "$CRF" \
            -pix_fmt yuv420p \
            "$CACHE/$KEY.tmp.mp4"

        mv "$CACHE/$KEY.tmp.mp4" "$CLIP"

    else
        echo "  Using cached shot"
    fi

    printf "file '%s.mp4'\n" "$KEY" >> "$CONCAT"

done < "$TIMELINE"

if (( INDEX == 0 )); then
    echo "Timeline contains no shots" >&2
    exit 1
fi

echo "Assembling $INDEX shots..."

ffmpeg -nostdin -hide_banner -loglevel warning -y \
    -f concat -safe 0 -i "$CONCAT" \
    -i "$AUDIO" \
    -map 0:v:0 \
    -map 1:a:0 \
    -c:v libx264 \
    -preset "$PRESET" \
    -crf "$CRF" \
    -pix_fmt yuv420p \
    -vf "tpad=stop_mode=clone:stop=-1" \
    -c:a aac -b:a 320k \
    -shortest \
    -movflags +faststart \
    "$OUTPUT"

echo "Finished: $OUTPUT"
