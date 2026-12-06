#!/usr/bin/env python3

import sys
from pathlib import Path

import librosa
import numpy as np

audio = Path(sys.argv[1])
y, sr = librosa.load(audio, sr=22050, mono=True)

onset = librosa.onset.onset_strength(y=y, sr=sr)

tempo, beats = librosa.beat.beat_track(
    onset_envelope=onset,
    sr=sr,
    trim=False
)

times = librosa.frames_to_time(beats, sr=sr)

bpm = float(np.asarray(tempo).reshape(-1)[0])

Path("manifests").mkdir(exist_ok=True)

with open("manifests/beats.tsv", "w") as f:
    f.write("beat\ttime_ms\n")

    for i, t in enumerate(times, 1):
        f.write(f"{i}\t{round(t * 1000)}\n")

print(f"Estimated tempo: {bpm:.2f} BPM")
print(f"Detected beats: {len(times)}")
print(f"Audio duration: {len(y) / sr:.3f} seconds")
print("Saved manifests/beats.tsv")
