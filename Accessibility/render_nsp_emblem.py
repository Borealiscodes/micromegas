#!/usr/bin/env python3
"""
Deterministic Emblem Renderer: NSP-ACC-EMBLEM-v1.0
Spec: Human Authored • Assistive-Inclusive Seal (WCAG AAA)
Zero-randomness, byte-identical SVG + lossless RGBA PNG compiler.
License: MIT / CC-BY-4.0 (Borealis Serenity Hedling, 2026)
"""

import hashlib
import os
import sys
from pathlib import Path

# Canonical Palette (WCAG AAA Verified against #0B0D12)
PALETTE = {
    "obsidian_core": "#0B0D12",
    "moonlight_bone": "#F4F1EA",
    "spectral_gold": "#F2C94C",
    "mist_teal": "#88C9BF",
}

SPEC_METADATA = {
    "id": "NSP-ACC-v1.0",
    "compliance": "WCAG-AAA",
    "mode": "DETERMINISTIC",
    "resolution": 2048,
}


def build_deterministic_svg(size: int = 2048) -> str:
    """
    Constructs the exact, byte-identical SVG geometry stack on a 1024x1024
    internal coordinate grid scaled deterministically to `size` x `size`.
    Exterior canvas remains 100% alpha-transparent.
    """
    c = PALETTE
    svg_lines = [
        f'<svg xmlns="http://w3.org" viewBox="0 0 1024 1024" '
        f'width="{size}" height="{size}" role="img" aria-labelledby="emblemTitle emblemDesc">',
        '  <title id="emblemTitle">The NoSleep Podcast: Human Authored and Assistive-Inclusive Seal</title>',
        '  <desc id="emblemDesc">A high-contrast circular nocturnal emblem on a transparent background with spectral gold and moonlight bone lettering reading: The NoSleep Podcast, Human Authored, No Stochastic AI, Assistive Tools Welcome.</desc>',
        "",
        "  <defs>",
        '    <path id="bottomArc" d="M 150,512 A 362,362 0 0,0 874,512" />',
        "  </defs>",
        "",
        "  <!-- Layer 1: Obsidian Medallion Base -->",
        f'  <circle cx="512" cy="512" r="460" fill="{c["obsidian_core"]}" />',
        "",
        "  <!-- Layer 2: Double Containment Rings -->",
        f'  <circle cx="512" cy="512" r="446" fill="none" stroke="{c["spectral_gold"]}" stroke-width="14" />',
        f'  <circle cx="512" cy="512" r="418" fill="none" stroke="{c["mist_teal"]}" stroke-width="5" stroke-dasharray="18 10" />',
        "",
        "  <!-- Cardinal Orientation Diamonds (Low-Vision Anchor Points) -->",
        f'  <polygon points="512,42 528,66 512,90 496,66" fill="{c["spectral_gold"]}" />',
        f'  <polygon points="512,934 528,958 512,982 496,958" fill="{c["spectral_gold"]}" />',
        f'  <polygon points="42,512 66,496 90,512 66,528" fill="{c["spectral_gold"]}" />',
        f'  <polygon points="934,512 958,496 982,512 958,528" fill="{c["spectral_gold"]}" />',
        "",
        "  <!-- Layer 3: Nocturnal Crescent & Acoustic Waveform Motif -->",
        f'  <path d="M 498 185 A 62 62 0 1 0 568 274 A 50 50 0 1 1 498 185 Z" fill="{c["spectral_gold"]}" />',
        f'  <g stroke="{c["mist_teal"]}" stroke-width="6" stroke-linecap="round">',
        '    <line x1="416" y1="228" x2="416" y2="252" />',
        '    <line x1="434" y1="216" x2="434" y2="264" />',
        '    <line x1="452" y1="204" x2="452" y2="276" />',
        '    <line x1="470" y1="222" x2="470" y2="258" />',
        '    <line x1="576" y1="222" x2="576" y2="258" />',
        '    <line x1="594" y1="204" x2="594" y2="276" />',
        '    <line x1="612" y1="216" x2="612" y2="264" />',
        '    <line x1="630" y1="228" x2="630" y2="252" />',
        "  </g>",
        "",
        "  <!-- Layer 4: High-Contrast Accessible Typography -->",
        f'  <text x="512" y="362" text-anchor="middle" fill="{c["spectral_gold"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="700" '
        'font-size="34" letter-spacing="3.5">THE NOSLEEP PODCAST</text>',
        "",
        f'  <text x="512" y="472" text-anchor="middle" fill="{c["moonlight_bone"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="800" '
        'font-size="96" letter-spacing="5">HUMAN</text>',
        "",
        f'  <text x="512" y="576" text-anchor="middle" fill="{c["moonlight_bone"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="800" '
        'font-size="96" letter-spacing="5">AUTHORED</text>',
        "",
        "  <!-- Twin Divider Rules -->",
        f'  <line x1="204" y1="622" x2="820" y2="622" stroke="{c["mist_teal"]}" stroke-width="4" />',
        f'  <line x1="204" y1="636" x2="820" y2="636" stroke="{c["mist_teal"]}" stroke-width="4" />',
        "",
        "  <!-- Sub-Legend -->",
        f'  <text x="512" y="698" text-anchor="middle" fill="{c["moonlight_bone"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="700" '
        'font-size="32" letter-spacing="2">NO STOCHASTIC PROMPTS</text>',
        "",
        f'  <text x="512" y="746" text-anchor="middle" fill="{c["moonlight_bone"]}" '
        'font-family="DejaVu Sans, Liberation Sans, Arial, sans-serif" font-weight="500" '
        'font-size="27" letter-spacing="1.8">ASSISTIVE TOOLS WELCOME</text>',
        "",
        "  <!-- Layer 5: Provenance & Accessibility Spec Stamp -->",
        f'  <text fill="{c["mist_teal"]}" fill-opacity="0.75" '
        'font-family="DejaVu Sans Mono, monospace" font-size="18" letter-spacing="2">',
        '    <textPath href="#bottomArc" startOffset="50%" text-anchor="middle">',
        f'      SPEC: {SPEC_METADATA["id"]} • {SPEC_METADATA["compliance"]} • {SPEC_METADATA["mode"]}',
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

    svg_content = build_deterministic_svg(size=SPEC_METADATA["resolution"])
    svg_bytes = svg_content.encode("utf-8")
    svg_path = out_dir / "nsp_accessible_emblem_v1_0.svg"
    svg_path.write_bytes(svg_bytes)

    print(f"[OK] Deterministic SVG written : {svg_path}")
    print(f"     SVG SHA-256               : {sha256_bytes(svg_bytes)}")

    # Attempt lossless RGBA PNG compilation if cairosvg is available
    try:
        import cairosvg  # type: ignore

        png_path = out_dir / "nsp_accessible_emblem_v1_0.png"
        png_bytes = cairosvg.svg2png(
            bytestring=svg_bytes,
            output_width=SPEC_METADATA["resolution"],
            output_height=SPEC_METADATA["resolution"],
        )
        png_path.write_bytes(png_bytes)
        print(f"[OK] Lossless RGBA PNG written : {png_path}")
        print(f"     PNG SHA-256               : {sha256_bytes(png_bytes)}")
    except ImportError:
        print(
            "[INFO] 'cairosvg' not installed; skipping PNG rasterization. "
            "Install via `pip install cairosvg` for lossless PNG-24 output."
        )


if __name__ == "__main__":
    main()
