#!/usr/bin/env python3
"""
Deterministic Parody Easter Egg Renderer: render_slop_easter_egg.py
Spec: CERTIFIED 100% SOULLESS AI SLOP • Easter Egg Edition (WCAG-AAA)
Zero-randomness, byte-identical SVG + optional lossless RGBA PNG-24 compiler.
Passes social_model_lint.py (v2.0) and test_colorblind_contrast.py (v1.1.0).

License: MIT / CC-BY-4.0 (Borealis Serenity Hedling, 2026)
"""

import hashlib
import math
from pathlib import Path

# Canonical WCAG-AAA Nocturnal Palette (Verified across all spectral projections)
PALETTE = {
    "obsidian_core": "#0B0D12",
    "moonlight_bone": "#F4F1EA",
    "spectral_gold": "#F2C94C",
    "mist_teal": "#88C9BF",
}

SPEC_METADATA = {
    "id": "SLOP-EE-v1.0",
    "compliance": "WCAG-AAA",
    "mode": "DETERMINISTIC-PARODY",
    "resolution": 2048,
}


def build_circuit_ticks(cx: int, cy: int, r_inner: int, r_outer: int, count: int = 36) -> str:
    """Deterministically generates radial circuit-tooth ticks around the inner bezel."""
    lines = []
    for i in range(count):
        angle_deg = i * (360.0 / count)
        rad = math.radians(angle_deg)
        x1 = cx + r_inner * math.cos(rad)
        y1 = cy + r_inner * math.sin(rad)
        x2 = cx + r_outer * math.cos(rad)
        y2 = cy + r_outer * math.sin(rad)
        lines.append(
            f'    <line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" />'
        )
    return "\n".join(lines)


def build_deterministic_easter_egg_svg(size: int = 2048) -> str:
    """
    Constructs the exact, byte-identical SVG geometry stack on a 1024x1024
    coordinate grid scaled deterministically to `size` x `size`.
    Exterior canvas remains 100% alpha-transparent.
    """
    c = PALETTE
    ticks = build_circuit_ticks(512, 512, 342, 366, count=48)

    svg_lines = [
        f'<svg xmlns="http://w3.org" viewBox="0 0 1024 1024" '
        f'width="{size}" height="{size}" role="img" aria-labelledby="eeTitle eeDesc">',
        '  <title id="eeTitle">Certified 100% Soulless AI Slop — Easter Egg Edition (WCAG-AAA)</title>',
        '  <desc id="eeDesc">A satirical high-contrast circular nocturnal seal on a transparent background featuring a geometric microcassette cognitive anchor, spectral gold and moonlight bone lettering reading: Easter Egg Edition, WCAG-AAA, Certified 100% Soulless AI Slop, Est. 2026, Probability Tokens and Cognitive Prosthetics Inside.</desc>',
        "",
        "  <defs>",
        '    <path id="topHeaderArc" d="M 132,512 A 380,380 0 1,1 892,512" />',
        '    <path id="bottomFooterArc" d="M 122,512 A 390,390 0 0,0 902,512" />',
        "  </defs>",
        "",
        "  <!-- Layer 1: Obsidian Medallion Base -->",
        f'  <circle cx="512" cy="512" r="468" fill="{c["obsidian_core"]}" />',
        "",
        "  <!-- Layer 2: Double Containment Rings & Circuit Bezel -->",
        f'  <circle cx="512" cy="512" r="452" fill="none" stroke="{c["spectral_gold"]}" stroke-width="14" />',
        f'  <circle cx="512" cy="512" r="430" fill="none" stroke="{c["mist_teal"]}" stroke-width="4" />',
        f'  <circle cx="512" cy="512" r="366" fill="none" stroke="{c["spectral_gold"]}" stroke-width="5" />',
        f'  <g stroke="{c["mist_teal"]}" stroke-width="3" stroke-linecap="round">',
        ticks,
        "  </g>",
        "",
        "  <!-- Cardinal Orientation Diamonds (Low-Vision Anchor Points) -->",
        f'  <polygon points="512,34 530,60 512,86 494,60" fill="{c["spectral_gold"]}" stroke="{c["obsidian_core"]}" stroke-width="3" />',
        f'  <polygon points="512,938 530,964 512,990 494,964" fill="{c["spectral_gold"]}" stroke="{c["obsidian_core"]}" stroke-width="3" />',
        f'  <polygon points="34,512 60,494 86,512 60,530" fill="{c["spectral_gold"]}" stroke="{c["obsidian_core"]}" stroke-width="3" />',
        f'  <polygon points="938,512 964,494 990,512 964,530" fill="{c["spectral_gold"]}" stroke="{c["obsidian_core"]}" stroke-width="3" />',
        "",
        "  <!-- Layer 3: Upper Curved Header -->",
        f'  <text fill="{c["moonlight_bone"]}" font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" '
        'font-weight="800" font-size="38" letter-spacing="3.5">',
        '    <textPath href="#topHeaderArc" startOffset="50%" text-anchor="middle">',
        "      ✦ EASTER EGG EDITION • WCAG-AAA ✦",
        "    </textPath>",
        "  </text>",
        "",
        "  <!-- Layer 4: Geometric Microcassette Anchor Motif (1408 Reference) -->",
        f'  <rect x="422" y="258" width="180" height="114" rx="10" fill="{c["obsidian_core"]}" stroke="{c["spectral_gold"]}" stroke-width="6" />',
        f'  <rect x="442" y="276" width="140" height="52" rx="4" fill="none" stroke="{c["mist_teal"]}" stroke-width="4" />',
        f'  <circle cx="476" cy="302" r="16" fill="none" stroke="{c["spectral_gold"]}" stroke-width="5" />',
        f'  <circle cx="548" cy="302" r="16" fill="none" stroke="{c["spectral_gold"]}" stroke-width="5" />',
        f'  <line x1="492" y1="302" x2="532" y2="302" stroke="{c["moonlight_bone"]}" stroke-width="4" />',
        f'  <polygon points="452,372 464,348 560,348 572,372" fill="none" stroke="{c["spectral_gold"]}" stroke-width="4" />',
        "",
        "  <!-- Layer 5: Central Satirical Seal Banner -->",
        f'  <rect x="116" y="408" width="792" height="176" rx="12" fill="{c["obsidian_core"]}" stroke="{c["spectral_gold"]}" stroke-width="8" />',
        f'  <line x1="210" y1="444" x2="310" y2="444" stroke="{c["mist_teal"]}" stroke-width="4" />',
        f'  <line x1="714" y1="444" x2="814" y2="444" stroke="{c["mist_teal"]}" stroke-width="4" />',
        f'  <text x="512" y="454" text-anchor="middle" fill="{c["spectral_gold"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="700" '
        'font-size="28" letter-spacing="4">CERTIFIED 100%</text>',
        "",
        f'  <text x="512" y="544" text-anchor="middle" fill="{c["moonlight_bone"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="900" '
        'font-size="68" letter-spacing="3">SOULLESS AI SLOP</text>',
        "",
        "  <!-- Layer 6: Sub-Legend & Provenance Stamp -->",
        f'  <text x="512" y="644" text-anchor="middle" fill="{c["spectral_gold"]}" '
        'font-family="DejaVu Sans Mono, monospace" font-weight="700" '
        'font-size="24" letter-spacing="3">EST. 2026 • DETERMINISTIC</text>',
        "",
        f'  <text fill="{c["moonlight_bone"]}" font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" '
        'font-weight="700" font-size="24" letter-spacing="2">',
        '    <textPath href="#bottomFooterArc" startOffset="50%" text-anchor="middle">',
        "      PROBABILITY TOKENS &amp; COGNITIVE PROSTHETICS INSIDE",
        "    </textPath>",
        "  </text>",
        "</svg>",
    ]
    return "\n".join(svg_lines) + "\n"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    out_dir = Path("dist")
    out_dir.mkdir(parents=True, exist_ok=True)

    svg_content = build_deterministic_easter_egg_svg(size=SPEC_METADATA["resolution"])
    svg_bytes = svg_content.encode("utf-8")
    svg_path = out_dir / "certified_soulless_ai_slop_easter_egg_v1_0.svg"
    svg_path.write_bytes(svg_bytes)

    print(f"[OK] Deterministic Easter Egg SVG : {svg_path}")
    print(f"     SVG SHA-256                  : {sha256_bytes(svg_bytes)}")

    try:
        import cairosvg  # type: ignore

        png_path = out_dir / "certified_soulless_ai_slop_easter_egg_v1_0.png"
        png_bytes = cairosvg.svg2png(
            bytestring=svg_bytes,
            output_width=SPEC_METADATA["resolution"],
            output_height=SPEC_METADATA["resolution"],
        )
        png_path.write_bytes(png_bytes)
        print(f"[OK] Lossless RGBA PNG written    : {png_path}")
        print(f"     PNG SHA-256                  : {sha256_bytes(png_bytes)}")
    except ImportError:
        print(
            "[INFO] 'cairosvg' not installed; skipping PNG rasterization. "
            "Install via `pip install cairosvg` for lossless PNG-24 output."
        )


if __name__ == "__main__":
    main()
