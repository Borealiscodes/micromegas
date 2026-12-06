#!/usr/bin/env python3

import bisect
import csv
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIO = ROOT / "The Measure of Things Unseen.mp3"

rng = random.Random(72)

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

# Each scene belongs to exactly one narrative group.
# The images within each group are interleaved.

groups = [
    [
        "001-sirius",
        "002-pilgrim",
        "003-ancient-suns",
    ],
    [
        "004-saturn",
        "005-observatory",
        "006-instruments",
    ],
    [
        "007-microscopic-world",
        "014-earth-from-space",
    ],
    [
        "008-terrestrial-city",
        "009-iron-hands",
        "010-river-kingdom",
        "011-industrial-mill",
        "012-ledger",
        "013-worker",
    ],
    [
        "015-scholar",
        "017-archive",
        "018-observation",
    ],
    [
        "019-workshop",
        "020-aqueduct",
        "021-geothermal",
        "022-restored-landscape",
    ],
    [
        "023-dying-star",
        "024-distant-civilization",
    ],
    [
        "025-departure",
        "026-infinity",
    ],
]

library = {}

for folder in sorted((ROOT / "images/accepted").iterdir()):
    if not folder.is_dir():
        continue

    if folder.name == "016-empty-book":
        continue

    images = sorted(folder.glob("*.png"))

    if images:
        library[folder.name] = list(enumerate(images, 1))

order = []

for group in groups:
    pools = {
        scene: library[scene].copy()
        for scene in group
        if scene in library
    }

    for pool in pools.values():
        rng.shuffle(pool)

    while any(pools.values()):
        for scene in group:
            if pools.get(scene):
                index, image = pools[scene].pop()
                order.append((scene, index, image))

# Include any newly added scenes not explicitly listed above.

included = {scene for group in groups for scene in group}

for scene, images in library.items():
    if scene not in included:
        for index, image in images:
            order.append((scene, index, image))

n = len(order)

if n == 0:
    raise SystemExit("No accepted images found")

if len(beats) < n - 1:
    raise SystemExit("Insufficient beats for unique cuts")

assert len({image for _, _, image in order}) == n

# Distribute shots approximately evenly, allowing
# modest variation in their duration.

weights = [rng.uniform(0.80, 1.20) for _ in order]

# Give the opening and closing images more time.
weights[0] *= 1.4
weights[-1] *= 1.6

total_weight = sum(weights)

cuts = [0]
elapsed = 0
previous_index = -1

for i, weight in enumerate(weights[:-1]):
    elapsed += weight
    target = duration * elapsed / total_weight

    remaining = n - 2 - i

    lo = previous_index + 1
    hi = len(beats) - remaining - 1

    pos = bisect.bisect_left(beats, target)

    options = {
        max(lo, min(hi, pos)),
        max(lo, min(hi, pos - 1)),
    }

    index = min(
        options,
        key=lambda j: abs(beats[j] - target)
    )

    cuts.append(beats[index])
    previous_index = index

cuts.append(duration)

motions = ["in", "out", "left", "right", "still"]

output = ROOT / "manifests/timeline.tsv"

with output.open("w") as f:
    writer = csv.writer(
        f, delimiter="\t", lineterminator="\n"
    )

    writer.writerow([
        "start_ms", "end_ms", "scene",
        "candidate", "motion"
    ])

    for i, (scene, index, image) in enumerate(order):
        motion = rng.choice(motions)

        if i == 0:
            motion = "in"
        elif i == n - 1:
            motion = "out"

        writer.writerow([
            cuts[i],
            cuts[i + 1],
            scene,
            index,
            motion
        ])

lengths = [
    (b - a) / 1000
    for a, b in zip(cuts, cuts[1:])
]

print(f"Duration:       {duration / 1000:.3f} s")
print(f"Shots:          {n}")
print(f"Unique images:  {n}")
print(f"Repeated images: 0")
print(f"Utilization:    100%")
print(f"Average shot:   {sum(lengths) / n:.3f} s")
print(f"Shortest shot:  {min(lengths):.3f} s")
print(f"Longest shot:   {max(lengths):.3f} s")
print(f"Saved:          {output.relative_to(ROOT)}")
