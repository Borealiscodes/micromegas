#!/usr/bin/env python3
"""
Forensic Color-Blindness & WCAG 2.2 Contrast Audit: test_colorblind_contrast.py
Zero-dependency Python 3 test suite comparing:
  1. Original NoSleep Emblem (Red #E60000 on Pure Black #000000)
  2. Accessible Deterministic Emblem (NSP-ACC-EMBLEM-v1.0)

Simulates:
  - Normal Trichromacy
  - Protanopia (Red-blind, L-cone deficiency)
  - Deuteranopia (Green-blind, M-cone deficiency)
  - Tritanopia (Blue-blind, S-cone deficiency)

License: MIT / CC-BY-4.0 (Borealis Serenity Hedling, 2026)
"""

import unittest
from typing import Dict, Tuple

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
# Color Vision Deficiency (CVD) Simulation Matrices (Linear RGB Domain)
# Based on Viénot, Brettel, & Mollon (1999) / Machado et al. (2009)
# ---------------------------------------------------------------------------

CVD_MATRICES: Dict[str, Matrix3x3] = {
    "Trichromacy (Normal)": (
        (1.00000, 0.00000, 0.00000),
        (0.00000, 1.00000, 0.00000),
        (0.00000, 0.00000, 1.00000),
    ),
    "Protanopia (Red-Blind)": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "Deuteranopia (Green-Blind)": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "Tritanopia (Blue-Blind)": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}


def simulate_cvd(rgb: RGB, mode: str) -> RGB:
    """Applies a 3x3 linear-light color vision deficiency transform."""
    mat = CVD_MATRICES[mode]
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
    "bg": "#000000",          # Pure black interior
    "title_red": "#E60000",   # "THE NOSLEEP PODCAST" & outer ring
    "banner_white": "#FFFFFF" # "NO GEN AI" on red band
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
# Forensic Report & Unit Test Assertions
# ---------------------------------------------------------------------------

def print_audit_table() -> None:
    print("\n" + "=" * 84)
    print("FORENSIC COLOR-BLINDNESS & WCAG 2.2 CONTRAST AUDIT")
    print("=" * 84)

    pairs = [
        ("ORIGINAL: Red Title on Black", ORIGINAL_NOSLEEP["title_red"], ORIGINAL_NOSLEEP["bg"]),
        ("ORIGINAL: White Text on Red Band", ORIGINAL_NOSLEEP["banner_white"], ORIGINAL_NOSLEEP["title_red"]),
        ("NSP-ACC-v1: Moonlight Bone on Obsidian", NSP_ACCESSIBLE_V1["moonlight_bone"], NSP_ACCESSIBLE_V1["obsidian_core"]),
        ("NSP-ACC-v1: Spectral Gold on Obsidian", NSP_ACCESSIBLE_V1["spectral_gold"], NSP_ACCESSIBLE_V1["obsidian_core"]),
        ("NSP-ACC-v1: Mist Teal on Obsidian", NSP_ACCESSIBLE_V1["mist_teal"], NSP_ACCESSIBLE_V1["obsidian_core"]),
    ]

    for label, fg_hex, bg_hex in pairs:
        print(f"\nPair: {label} ({fg_hex} on {bg_hex})")
        print("-" * 84)
        fg_rgb = hex_to_rgb(fg_hex)
        bg_rgb = hex_to_rgb(bg_hex)
        for mode in CVD_MATRICES:
            sim_fg = simulate_cvd(fg_rgb, mode)
            sim_bg = simulate_cvd(bg_rgb, mode)
            ratio = contrast_ratio(sim_fg, sim_bg)
            status = "PASS AAA (>=7.0)" if ratio >= WCAG_AAA_NORMAL_TEXT else (
                "PASS AA (>=4.5)" if ratio >= WCAG_AA_NORMAL_TEXT else "FAIL (<4.5)"
            )
            print(
                f"  {mode:<28} | Sim FG: {rgb_to_hex(sim_fg)} | "
                f"Ratio: {ratio:5.2f}:1 | {status}"
            )
    print("\n" + "=" * 84 + "\n")


class TestAccessibilityContrast(unittest.TestCase):
    def test_original_red_on_black_fails_protanopia(self) -> None:
        """
        Verifies the exact failure documented in the preprint:
        Pure red (#E60000) on black (#000000) collapses under Protanopia,
        falling well below WCAG AA (4.5:1) and AAA (7.0:1).
        """
        fg = simulate_cvd(hex_to_rgb(ORIGINAL_NOSLEEP["title_red"]), "Protanopia (Red-Blind)")
        bg = simulate_cvd(hex_to_rgb(ORIGINAL_NOSLEEP["bg"]), "Protanopia (Red-Blind)")
        ratio = contrast_ratio(fg, bg)
        self.assertLess(
            ratio,
            WCAG_AA_NORMAL_TEXT,
            f"Expected original red-on-black to fail WCAG AA under Protanopia, got {ratio:.2f}:1",
        )

    def test_nsp_accessible_passes_wcag_aaa_across_all_cvd_modes(self) -> None:
        """
        Asserts that every foreground element in NSP-ACC-EMBLEM-v1.0 achieves
        WCAG AAA (>= 7.0:1) contrast across Trichromacy, Protanopia,
        Deuteranopia, and Tritanopia.
        """
        bg_base = hex_to_rgb(NSP_ACCESSIBLE_V1["obsidian_core"])
        foregrounds = [
            ("moonlight_bone", hex_to_rgb(NSP_ACCESSIBLE_V1["moonlight_bone"])),
            ("spectral_gold", hex_to_rgb(NSP_ACCESSIBLE_V1["spectral_gold"])),
            ("mist_teal", hex_to_rgb(NSP_ACCESSIBLE_V1["mist_teal"])),
        ]

        for mode in CVD_MATRICES:
            sim_bg = simulate_cvd(bg_base, mode)
            for name, fg_base in foregrounds:
                sim_fg = simulate_cvd(fg_base, mode)
                ratio = contrast_ratio(sim_fg, sim_bg)
                self.assertGreaterEqual(
                    ratio,
                    WCAG_AAA_NORMAL_TEXT,
                    f"{name} failed WCAG AAA ({ratio:.2f}:1 < 7.0:1) under {mode}",
                )


if __name__ == "__main__":
    print_audit_table()
    unittest.main(verbosity=2)
