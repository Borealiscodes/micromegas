#!/usr/bin/env python3

import argparse
import bisect
import csv
import random
import subprocess
from collections import Counter
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--beats-per-shot", type=int, default=4)
parser.add_argument("--seed", type=int, default=72)
parser.add_argument("--output", default="manifests/timeline.tsv")
args = parser.parse_args()

if args.beats_per_shot < 1:
    parser.error("--beats-per-shot must be positive")

rng = random.Random(args.seed)

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "The Measure of Things Unseen.mp3"

duration = round(float(subprocess.check_output([
    "ffprobe", "-v", "error",
    "-show_entries", "format=duration",
    "-of", "default=noprint_wrappers=1:nokey=1",
    str(AUDIO)
], text=True).strip()) * 1000)

with (ROOT / "manifests/beats.tsv").open() as f:
    beats = sorted({
        int(row["time_ms"])
        for row in csv.DictReader(f, delimiter="\t")
        if 0 < int(row["time_ms"]) < duration
    })

if len(beats) < 10:
    raise SystemExit("Insufficient detected beats")

# Thematic sections derived from the lyrical progression.
# Each section ends at the nearest detected musical beat.

sections = [
    (40800, [
        "001-sirius",
        "002-pilgrim",
        "003-ancient-suns",
    ]),
    (57800, [
        "004-saturn",
        "005-observatory",
        "006-instruments",
    ]),
    (83800, [
        "007-microscopic-world",
        "014-earth-from-space",
        "003-ancient-suns",
        "026-infinity",
    ]),
    (122800, [
        "008-terrestrial-city",
        "009-iron-hands",
        "010-river-kingdom",
        "011-industrial-mill",
        "012-ledger",
        "013-worker",
    ]),
    (150800, [
        "007-microscopic-world",
        "014-earth-from-space",
        "023-dying-star",
        "026-infinity",
    ]),
    (178800, [
        "015-scholar",
        "005-observatory",
        "006-instruments",
        "018-observation",
    ]),
    (195800, [
        "017-archive",
        "018-observation",
        "019-workshop",
    ]),
    (212800, [
        "019-workshop",
        "020-aqueduct",
        "021-geothermal",
        "022-restored-landscape",
    ]),
    (240800, [
        "023-dying-star",
        "024-distant-civilization",
        "026-infinity",
    ]),
    (duration, [
        "025-departure",
        "002-pilgrim",
        "001-sirius",
        "004-saturn",
        "026-infinity",
    ]),
]

library = {}

for folder in sorted((ROOT / "images/accepted").iterdir()):
    if not folder.is_dir():
        continue

    if folder.name == "016-empty-book":
        continue

    images = sorted(folder.glob("*.png"))

    if images:
        library[folder.name] = images

usage = Counter()
scene_usage = Counter()
timeline = []
previous_scene = None
previous_image = None


def nearest_beat(t):
    i = bisect.bisect_left(beats, t)
    options = beats[max(0, i - 1):i + 1]
    return min(options, key=lambda b: abs(b - t))


def select_image(scenes):
    global previous_scene, previous_image

    pool = [
        (scene, index, image)
        for scene in scenes
        for index, image in enumerate(library.get(scene, []), 1)
    ]

    if not pool:
        raise RuntimeError(f"No eligible images: {scenes}")

    alternatives = [
        item for item in pool
        if item[2] != previous_image
    ]

    if alternatives:
        pool = alternatives

    rng.shuffle(pool)

    pool.sort(key=lambda item: (
        usage[item[2]],
        item[0] == previous_scene,
        scene_usage[item[0]],
    ))

    scene, index, image = pool[0]

    usage[image] += 1
    scene_usage[scene] += 1

    previous_scene = scene
    previous_image = image

    return scene, index


start = 0

for target_end, scenes in sections:
    end = (
        duration
        if target_end == duration
        else nearest_beat(target_end)
    )

    if end <= start:
        continue

    internal = [b for b in beats if start < b < end]

    cuts = [start]

    for i in range(
        args.beats_per_shot - 1,
        len(internal),
        args.beats_per_shot
    ):
        cuts.append(internal[i])

    cuts.append(end)

    # Avoid very short residual shots at section boundaries.
    if len(cuts) > 2 and cuts[-1] - cuts[-2] < 900:
        cuts.pop(-2)

    if len(cuts) > 2 and cuts[1] - cuts[0] < 900:
        cuts.pop(1)

    for a, b in zip(cuts, cuts[1:]):
        scene, candidate = select_image(scenes)

        motion = rng.choice([
            "in", "out", "left", "right", "still"
        ])

        if b - a < 1500:
            motion = "still"

        timeline.append([
            a, b, scene, candidate, motion
        ])

    start = end

if start != duration:
    raise RuntimeError("Timeline does not cover full audio")

output = ROOT / args.output

with output.open("w") as f:
    writer = csv.writer(
        f, delimiter="\t", lineterminator="\n"
    )

    writer.writerow([
        "start_ms", "end_ms", "scene",
        "candidate", "motion"
    ])

    writer.writerows(timeline)

all_images = {
    image
    for images in library.values()
    for image in images
}

unused = all_images - set(usage)

with (ROOT / "manifests/unused-images.txt").open("w") as f:
    for image in sorted(unused):
        f.write(str(image.relative_to(ROOT)) + "\n")

print(f"Duration: {duration / 1000:.3f} seconds")
print(f"Detected beats: {len(beats)}")
print(f"Shots: {len(timeline)}")
print(f"Average shot: {duration / 1000 / len(timeline):.2f} s")
print(f"Eligible images: {len(all_images)}")
print(f"Unique images used: {len(usage)}")
print(f"Unused images: {len(unused)}")
print(f"Utilization: {100 * len(usage) / len(all_images):.1f}%")
print(f"Saved: {output.relative_to(ROOT)}")
