#!/usr/bin/env python3
"""
Forensic Perceptual Contrast & WCAG 2.2 Audit: test_colorblind_contrast.py (v1.1.0)
Zero-dependency Python 3 test suite comparing:
  1. Original NoSleep Emblem (Red #E60000 on Pure Black #000000)
  2. Accessible Deterministic Emblem (NSP-ACC-EMBLEM-v1.0)

Evaluates universal legibility across four orthogonal photometric projections:
  - CIE Trichromatic Basis (Identity)
  - Protanopic Projection (L-Cone Spectral Shift)
  - Deuteranopic Projection (M-Cone Spectral Shift)
  - Tritanopic Projection (S-Cone Spectral Shift)

Social-Model Note:
  CIE trichromacy is used strictly as a photometric coordinate baseline—not a
  normative judgment of human perception. Under the social model of disability,
  exclusion arises from low-contrast design choices, not retinal biology.

License: MIT / CC-BY-4.0 (Borealis Serenity Hedling, 2026)
"""

import argparse
import hashlib
import json
import sys
import unittest
from pathlib import Path
from typing import Dict, List, Tuple

RGB = Tuple[int, int, int]
Matrix3x3 = Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]

# ---------------------------------------------------------------------------
# Color Space & WCAG 2.2 Luminance Math
# ---------------------------------------------------------------------------

def hex_to_rgb(hex_color: str) -> RGB:
    h = hex_color.lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Invalid hex color: {hex_color}")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def rgb_to_hex(rgb: RGB) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, round(rgb[0]))),
        max(0, min(255, round(rgb[1]))),
        max(0, min(255, round(rgb[2]))),
    )


def srgb_channel_to_linear(c_8bit: int) -> float:
    c = c_8bit / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def linear_channel_to_srgb(c_lin: float) -> int:
    c = max(0.0, min(1.0, c_lin))
    s = 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1.0 / 2.4)) - 0.055
    return round(s * 255.0)


def relative_luminance(rgb: RGB) -> float:
    """WCAG 2.2 Relative Luminance (L)."""
    r_lin = srgb_channel_to_linear(rgb[0])
    g_lin = srgb_channel_to_linear(rgb[1])
    b_lin = srgb_channel_to_linear(rgb[2])
    return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin


def contrast_ratio(fg: RGB, bg: RGB) -> float:
    """WCAG 2.2 Contrast Ratio: (L1 + 0.05) / (L2 + 0.05)."""
    l1 = relative_luminance(fg)
    l2 = relative_luminance(bg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


# ---------------------------------------------------------------------------
# Perceptual Spectral Projection Matrices (Linear RGB Domain)
# Based on Viénot, Brettel, & Mollon (1999) / Machado et al. (2009)
# ---------------------------------------------------------------------------

PROJECTION_MATRICES: Dict[str, Matrix3x3] = {
    "CIE Trichromatic Basis (Identity)": (
        (1.00000, 0.00000, 0.00000),
        (0.00000, 1.00000, 0.00000),
        (0.00000, 0.00000, 1.00000),
    ),
    "Protanopic Projection (L-Cone Spectral Shift)": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "Deuteranopic Projection (M-Cone Spectral Shift)": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "Tritanopic Projection (S-Cone Spectral Shift)": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}


def project_spectral_profile(rgb: RGB, profile: str) -> RGB:
    """Applies a 3x3 linear-light spectral projection matrix."""
    mat = PROJECTION_MATRICES[profile]
    r_lin = srgb_channel_to_linear(rgb[0])
    g_lin = srgb_channel_to_linear(rgb[1])
    b_lin = srgb_channel_to_linear(rgb[2])

    r_out = mat[0][0] * r_lin + mat[0][1] * g_lin + mat[0][2] * b_lin
    g_out = mat[1][0] * r_lin + mat[1][1] * g_lin + mat[1][2] * b_lin
    b_out = mat[2][0] * r_lin + mat[2][1] * g_lin + mat[2][2] * b_lin

    return (
        linear_channel_to_srgb(r_out),
        linear_channel_to_srgb(g_out),
        linear_channel_to_srgb(b_out),
    )


# ---------------------------------------------------------------------------
# Palettes Under Audit
# ---------------------------------------------------------------------------

ORIGINAL_NOSLEEP = {
    "bg": "#000000",           # Pure black interior
    "title_red": "#E60000",    # "THE NOSLEEP PODCAST" & outer ring
    "banner_white": "#FFFFFF", # "NO GEN AI" on red band
}

NSP_ACCESSIBLE_V1 = {
    "obsidian_core": "#0B0D12",
    "moonlight_bone": "#F4F1EA",
    "spectral_gold": "#F2C94C",
    "mist_teal": "#88C9BF",
}

WCAG_AA_NORMAL_TEXT = 4.5
WCAG_AAA_NORMAL_TEXT = 7.0


# ---------------------------------------------------------------------------
# Forensic Audit Engine & SHA-256 Receipt Generator
# ---------------------------------------------------------------------------

def evaluate_contrast_matrix() -> Dict[str, object]:
    """Computes deterministic contrast ratios across all pairs and spectral profiles."""
    pairs = [
        ("ORIGINAL: Red Title on Black", ORIGINAL_NOSLEEP["title_red"], ORIGINAL_NOSLEEP["bg"]),
        ("ORIGINAL: White Text on Red Band", ORIGINAL_NOSLEEP["banner_white"], ORIGINAL_NOSLEEP["title_red"]),
        ("NSP-ACC-v1: Moonlight Bone on Obsidian", NSP_ACCESSIBLE_V1["moonlight_bone"], NSP_ACCESSIBLE_V1["obsidian_core"]),
        ("NSP-ACC-v1: Spectral Gold on Obsidian", NSP_ACCESSIBLE_V1["spectral_gold"], NSP_ACCESSIBLE_V1["obsidian_core"]),
        ("NSP-ACC-v1: Mist Teal on Obsidian", NSP_ACCESSIBLE_V1["mist_teal"], NSP_ACCESSIBLE_V1["obsidian_core"]),
    ]

    results: List[Dict[str, object]] = []
    for label, fg_hex, bg_hex in pairs:
        fg_rgb = hex_to_rgb(fg_hex)
        bg_rgb = hex_to_rgb(bg_hex)
        projections: List[Dict[str, object]] = []

        for profile in PROJECTION_MATRICES:
            sim_fg = project_spectral_profile(fg_rgb, profile)
            sim_bg = project_spectral_profile(bg_rgb, profile)
            ratio = round(contrast_ratio(sim_fg, sim_bg), 2)
            wcag_level = (
                "PASS_AAA" if ratio >= WCAG_AAA_NORMAL_TEXT else (
                    "PASS_AA" if ratio >= WCAG_AA_NORMAL_TEXT else "FAIL"
                )
            )
            projections.append({
                "profile": profile,
                "projected_fg": rgb_to_hex(sim_fg),
                "projected_bg": rgb_to_hex(sim_bg),
                "contrast_ratio": ratio,
                "wcag_2_2_status": wcag_level,
            })

        results.append({
            "pair_label": label,
            "foreground_hex": fg_hex,
            "background_hex": bg_hex,
            "projections": projections,
        })

    receipt: Dict[str, object] = {
        "auditor": "test_colorblind_contrast.py",
        "version": "1.1.0",
        "framework": "WCAG 2.2 / Social Model of Disability",
        "wcag_thresholds": {
            "AA_normal_text": WCAG_AA_NORMAL_TEXT,
            "AAA_normal_text": WCAG_AAA_NORMAL_TEXT,
        },
        "audit_results": results,
    }
    canonical_bytes = json.dumps(receipt, sort_keys=True, ensure_ascii=False).encode("utf-8")
    receipt["sha256_receipt"] = hashlib.sha256(canonical_bytes).hexdigest()
    return receipt


def print_audit_table(receipt: Dict[str, object]) -> None:
    print("\n" + "=" * 98)
    print("FORENSIC PERCEPTUAL CONTRAST & WCAG 2.2 AUDIT (Social-Model Aligned)")
    print("=" * 98)

    for pair in receipt["audit_results"]:  # type: ignore[attr-defined]
        print(f"\nPair: {pair['pair_label']} ({pair['foreground_hex']} on {pair['background_hex']})")
        print("-" * 98)
        for proj in pair["projections"]:
            print(
                f"  {proj['profile']:<46} | Proj FG: {proj['projected_fg']} | "
                f"Ratio: {proj['contrast_ratio']:5.2f}:1 | {proj['wcag_2_2_status']}"
            )

    print("\n" + "-" * 98)
    print(f"SHA-256 Audit Receipt: {receipt['sha256_receipt']}")
    print("=" * 98 + "\n")


# ---------------------------------------------------------------------------
# Unit Test Assertions (Universal Legibility Invariant)
# ---------------------------------------------------------------------------

class TestAccessibilityContrast(unittest.TestCase):
    def assert_universal_legibility(
        self, fg_hex: str, bg_hex: str, min_ratio: float = WCAG_AAA_NORMAL_TEXT
    ) -> None:
        """
        Atomic Social-Model Invariant: Asserts that a foreground/background pair
        meets `min_ratio` simultaneously across ALL four perceptual projections.
        """
        fg_base = hex_to_rgb(fg_hex)
        bg_base = hex_to_rgb(bg_hex)
        failures: List[str] = []

        for profile in PROJECTION_MATRICES:
            sim_fg = project_spectral_profile(fg_base, profile)
            sim_bg = project_spectral_profile(bg_base, profile)
            ratio = contrast_ratio(sim_fg, sim_bg)
            if ratio < min_ratio:
                failures.append(f"{profile}: {ratio:.2f}:1 < {min_ratio:.1f}:1")

        self.assertEqual(
            len(failures),
            0,
            f"Universal legibility barrier detected for {fg_hex} on {bg_hex}: " + "; ".join(failures),
        )

    def test_original_red_on_black_creates_protanopic_barrier(self) -> None:
        """
        Verifies the exact design barrier documented in the preprint:
        Pure red (#E60000) on black (#000000) collapses under L-cone spectral shift,
        falling well below WCAG AA (4.5:1) and AAA (7.0:1).
        """
        fg = project_spectral_profile(
            hex_to_rgb(ORIGINAL_NOSLEEP["title_red"]),
            "Protanopic Projection (L-Cone Spectral Shift)",
        )
        bg = project_spectral_profile(

hex_to_rgb(ORIGINAL_NOSLEEP["bg"]),
"Protanopic Projection (L-Cone Spectral Shift)",
)
ratio = contrast_ratio(fg, bg)
self.assertLess(
ratio,
WCAG_AA_NORMAL_TEXT,
f"Expected original red-on-black to fail WCAG AA under Protanopic projection, got {ratio:.2f}:1",
)
def test_nsp_accessible_satisfies_universal_wcag_aaa_invariant(self) -> None:
"""
Asserts that every foreground element in NSP-ACC-EMBLEM-v1.0 satisfies
the atomic universal legibility invariant (WCAG AAA >= 7.0:1) across
all perceptual projections simultaneously.
"""
bg_hex = NSP_ACCESSIBLE_V1["obsidian_core"]
for token_name in ("moonlight_bone", "spectral_gold", "mist_teal"):
with self.subTest(token=token_name):
self.assert_universal_legibility(
NSP_ACCESSIBLE_V1[token_name],
bg_hex,
min_ratio=WCAG_AAA_NORMAL_TEXT,
)
def main(argv: List[str] | None = None) -> int:
parser = argparse.ArgumentParser(
description="Forensic Perceptual Contrast & WCAG 2.2 Audit (v1.1.0)."
)
parser.add_argument(
"--json-out",
type=Path,
default=None,
help="Optional path to write a SHA-256-verifiable JSON contrast audit receipt.",
)
parser.add_argument(
"--no-tests",
action="store_true",
help="Print/export the audit table without running unittest assertions.",
)
args, unittest_args = parser.parse_known_args(argv)
receipt = evaluate_contrast_matrix()
print_audit_table(receipt)
if args.json_out is not None:
args.json_out.parent.mkdir(parents=True, exist_ok=True)
args.json_out.write_text(
json.dumps(receipt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)
print(f"[OK] JSON contrast audit receipt written to {args.json_out}")
if not args.no_tests:
suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAccessibilityContrast)
runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)
return 0 if result.wasSuccessful() else 1
return 0
if name == "main":
sys.exit(main())

