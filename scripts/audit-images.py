#!/usr/bin/env python3

import csv
from pathlib import Path

root = Path("images/candidates")
used = set()

with open("manifests/timeline.tsv") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        images = sorted(
            (root / row["scene"]).glob("*.png")
        )

        index = int(row["candidate"]) - 1

        if 0 <= index < len(images):
            used.add(images[index])

all_images = set(root.rglob("*.png"))
unused = all_images - used

print(f"Total compositions: {len(all_images)}")
print(f"Used compositions:  {len(used)}")
print(f"Unused compositions: {len(unused)}")

with open("manifests/unused-images.txt", "w") as f:
    for image in sorted(unused):
        f.write(str(image) + "\n")

for image in sorted(unused):
    print(image)
