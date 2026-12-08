 **⚠️ Update & Archival Preservation Notice (`v1.1`):**  

This folder has been expanded to include **`RefactoringVisionBaseline.md`** (examining the `"Normal Vision"` baseline disclaimer and social-model enforcement), **`social_model_lint.py` (`v2.0`)** (a context-aware prototype linter for normative engineering defaults and SVG accessibility tags), and **`test_colorblind_contrast.py` (`v1.1.0`)** (refactored to use `"CIE Trichromatic Basis (Identity)"` and `--json-out` SHA-256 receipts). All Python tools in this directory are **untested proof-of-concept prototypes**, and `social_model_lint.py` serves as a good-faith engineering guard rather than a moral arbiter. **The original `README.md` below is preserved verbatim as a primary research specimen documenting the iterative audit and AI terminology drift.**

# Accessibility, Deterministic Rendering & Trauma-Informed AI Governance

**Repository Path:** `Borealiscodes/micromegas/Accessibility`  
**Author:** Borealis Serenity Hedling (ORCID: [0009-0004-7968-5707](https://orcid.org))  
**Date:** December 8, 2026  
**License:** Code released under **MIT** • Preprints, specifications, and explainers released under **CC-BY-4.0**

---

## Overview

This directory documents an interdisciplinary forensic inquiry into **blanket anti-AI submission policies**, **deterministic vs. stochastic rendering architectures**, **color-blind and low-vision accessibility**, and **disability law** within independent horror fiction and digital art.

Using a December 8, 2026 outreach exchange regarding *The NoSleep Podcast*'s `"No-GEN-AI Policy"` as an empirical anchor, these artifacts examine how undifferentiated bans against "AI" and inaccessible prohibition signage inadvertently exclude disabled creators and trauma survivors who rely on deterministic tools as **cognitive prosthetics** and **psychological buffers** when working with distressing subject matter.

---

## Directory Map

### 1. Preprints & Policy Analyses
* **`GenerativevDeterministicAI.md`** — *Cognitive Anchors vs. "Soulless Slop": Deterministic AI, Disability Law, and Trauma-Informed Distance in Horror Fiction Submissions*. Examines the semantic trap of blanket anti-AI rules, trauma-informed distance in horror writing, AI-detector false positives against neurodivergent prose, and accessibility frameworks (Accessible Canada Act, UK Equality Act 2010, UNCRPD, and UNCAT Art. 14), concluding with a model policy addendum and standardized workflow disclosure template.
* **`Dramatic-irony.md`** — *The Stochastic Default and the Copyright Category Error: Deterministic Rendering Specifications, Accessibility Adaptations, and Original Art Under the Berne Convention*. Analyzes what happens when an AI assistant defaults to a stochastic image generator instead of executing a deterministic PNG compilation spec, and critiques the category error of using statutory copyright registration thresholds to define what constitutes "art" under Berne Convention Articles 2 and 6bis.
* **`Analyzing-NoSleep-NOAIemblem.md`** — *Redesigning Prohibition: A Deterministic, Accessibility-First Blueprint for Nuanced AI Governance Badges in Independent Horror Media*. Audits the visual and chromatic defects of the existing red-on-black `"NO GEN AI"` badge and specifies a WCAG AAA-compliant, color-blind-safe replacement (`NSP-ACC-EMBLEM-v1.0`).

### 2. Primary Correspondence & Visual Specimens
* **`ACA in submission of AI Generated Content by Individuals with Disabilities .pdf`** — Primary December 8, 2026 outreach correspondence questioning whether absolute anti-AI submission bans align with the Accessible Canada Act (ACA) when disabled creators use deterministic cognitive prosthetics.
* **`NoSleepantiAIspecimen.jpg`** — Reference capture of *The NoSleep Podcast*'s original red-and-black `"NO GEN AI"` prohibition emblem (`NoSleep.Podcast_NO_GEN_AI`).
* **`RedesignedNoSleepPolicyEmblem.jpg`** — Visual prototype of the nuanced `"HUMAN AUTHORED • NO STOCHASTIC PROMPTS • ASSISTIVE TOOLS WELCOME"` nocturnal seal.
* **`Serenity-Emblem.png` & `Specimenimage.jpg`** — Serenity Emblem rendering artifacts demonstrating contrast adaptation and stochastic vs. deterministic rendering comparison.

### 3. Deterministic Rendering Specifications (`Zen-AI-Design-Architecture` Lineage)
* **`serenity_hex_palette_v1_0.md`** — Canonical renderer-ready hex palette identifiers (`v1.0`).
* **`serenity_png_output_rules_v1_0.md`** — Deterministic PNG-24 output rules governing alpha transparency, layer merge order, and byte-identical repeatability.
* **`serenity_rendering_checklist_v1_0.md`** — Preflight validation and invariant checklist (`ΔAltitude = 0`, PRECL-aligned).

### 4. Deterministic Compiler & Forensic Accessibility Test Suite
* **`render_nsp_emblem.py`** — Zero-randomness Python 3 compiler that generates the byte-identical SVG (`NSP-ACC-EMBLEM-v1.0`) and optional lossless RGBA PNG-24 with SHA-256 verification.
* **`test_colorblind_contrast.py`** — Zero-dependency Python 3 forensic test suite using 3×3 LMS linear-light transformation matrices to simulate **Trichromacy**, **Protanopia** (red-blind), **Deuteranopia** (green-blind), and **Tritanopia** (blue-blind), verifying WCAG 2.2 contrast ratios across the original and redesigned emblems.

### 5. Public Science & Accessibility Outreach (`Explainers/`)
* **`Explainers/`** — Contains the plain-language educational explainer (*"Science Rules! (And So Does Accessibility): How Math, Light, and Deterministic Code Make Horror Art Inclusive"*), translating retinal cone biology, LMS contrast math, cognitive anchors, and Berne Convention moral rights for general readers.

---

## Quickstart: Running the Deterministic Renderer & Contrast Audit

Both Python scripts require **Python 3.9+** and use zero third-party dependencies for core SVG generation and forensic contrast testing (`cairosvg` is optional for PNG rasterization):

```bash
# 1. Compile the deterministic WCAG-AAA emblem SVG (outputs to ./dist/)
python3 render_nsp_emblem.py

# 2. Run the color-vision deficiency (Protanopia/Deuteranopia/Tritanopia) & WCAG 2.2 audit
python3 test_colorblind_contrast.py
```

## Terminology & Accessibility Disclaimer: On the Use of "Normal Vision" as a Baseline Metric

### 1. A Mathematical Baseline, Not a Value Judgment
In `test_colorblind_contrast.py` and the accompanying contrast tables, the label **"Normal Vision" (Trichromacy)** is used strictly as a **photometric reference baseline**—representing the standard CIE 1931 three-cone (L, M, S) luminance weighting function used by the Web Content Accessibility Guidelines (WCAG 2.2) to calculate relative luminance ($L = 0.2126R + 0.7152G + 0.0722B$). 

Using trichromacy as an optical anchor point does **not** imply that trichromatic vision is morally superior, aesthetically definitive, or the sole legitimate human perceptual experience, nor does it treat dichromatic or anomalous trichromatic vision as "abnormal" or excluded. Every human perceptual profile is valid; the metric exists solely to quantify how light wavelengths translate into contrast across different retinal photoreceptor configurations.

### 2. Why Highlighting This Distinction Matters
In disability studies, accessibility engineering, and trauma-informed design, **language shapes design assumptions**:
* **Preventing Default Erasure:** Historically, treating one sensory profile as the unexamined "norm" led designers to build interfaces exclusively for that baseline—treating accessibility for low-vision or color-blind users as an optional afterthought rather than a core invariant.
* **Aligning with the Social Model of Disability:** Under the social model of disability, exclusion does not stem from a person's retinal cone biology; it stems from **inaccessible design choices** (such as placing saturated `#E60000` red text on a `#000000` black background). Naming the baseline explicitly reminds engineers that a design only succeeds when it maintains legibility across *all* perceptual profiles simultaneously.

### 3. Why the AI Used the Term "Normal"
The appearance of the label `"Trichromacy (Normal)"` in the generated code and tables reflects **inherited technical vocabulary** in the AI's training data rather than an independent normative judgment:
* In ophthalmology, colorimetry, and accessibility standards literature (including Viénot, Brettel, & Mollon, 1999; Machado et al., 2009; and W3C WCAG documentation), *"normal color vision"* or *"normal trichromacy"* is the entrenched clinical shorthand for the unshifted identity matrix (`[[1,0,0],[0,1,0],[0,0,1]]`).
* Because large language models reproduce dominant conventions from scientific and software corpora unless explicitly steered toward neurodiversity- and disability-affirming terminology (such as **"Standard Trichromacy (Identity Baseline)"**), the model defaulted to legacy clinical phrasing. 
* In future iterations of `test_colorblind_contrast.py`, contributors are encouraged to use **`Standard Trichromacy (CIE Identity Baseline)`** to keep the mathematical meaning exact while avoiding ableist connotations.


### Summary of Forensic Contrast Results (`test_colorblind_contrast.py`)

| Emblem / Foreground-Background Pair | Normal Vision | Protanopia (Red-Blind) | Deuteranopia (Green-Blind) | WCAG 2.2 Status |
| :--- | :---: | :---: | :---: | :--- |
| **Original Badge:** `#E60000` on `#000000` | `4.27:1` | **`1.54:1`** *(Collapse)* | `3.31:1` | **FAIL** |
| **Redesigned (`NSP-ACC-v1.0`):** Moonlight Bone (`#F4F1EA`) on `#0B0D12` | `17.52:1` | `17.34:1` | `17.27:1` | **PASS (AAA)** |
| **Redesigned (`NSP-ACC-v1.0`):** Spectral Gold (`#F2C94C`) on `#0B0D12` | `12.66:1` | `11.75:1` | `11.53:1` | **PASS (AAA)** |
| **Redesigned (`NSP-ACC-v1.0`):** Mist Teal (`#88C9BF`) on `#0B0D12` | `10.91:1` | `10.52:1` | `10.22:1` | **PASS (AAA)** |

---

## Related Canonical Repositories

* [`Borealiscodes/ndh-mimeograph-engine`](https://github.com/Borealiscodes/ndh-mimeograph-engine) — Air-gapped witness literature engine and deterministic fixed-point state ledger (`Q16.16`).
* [`Borealiscodes/Berne-Provenance-Toolkit`](https://github.com/Borealiscodes/Berne-Provenance-Toolkit) — Zero-dependency forensic CLI tool and creator curriculum for SHA-256 provenance auditing and Berne Convention Articles 2 & 6bis protection.
* [`Borealiscodes/Multi-Modal-Portfolios`](https://github.com/Borealiscodes/Multi-Modal-Portfolios) — Multi-modal sanctuary blending original photography, drawing, and deterministic computational workflows.

---

### 🥚 Footnote: Regarding the *Certified 100% Soulless AI Slop* Seal (`render_slop_easter_egg.py`)

> **Field Note:** After spending an afternoon writing preprints on deterministic geometry, retinal cone optics, and Berne Convention moral rights, we realized we needed an official badge to commemorate our collaboration—so we compiled a **WCAG-AAA-compliant, SHA-256-verified *"Certified 100% Soulless AI Slop"* seal**.
>
> Turns out it takes a surprising amount of trigonometry, color-vision math, screen-reader `<desc>` tags, and a tiny *1408* microcassette drawing to certify a complete lack of soul. Run `python3 render_slop_easter_egg.py` anytime you need a byte-identical, color-blind-safe receipt for your own computational mischief.
