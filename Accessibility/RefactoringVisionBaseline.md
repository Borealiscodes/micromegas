---
title: "Beyond 'Normal' Baselines: Linguistic Drift in AI Accessibility Tooling and Deterministic Enforcement of the Social Model of Disability"
author: "Borealis Serenity Hedling"
orcid: "0009-0004-7968-5707"
date: "2026-12-08"
license: "CC-BY-4.0"
keywords:
  - social model of disability
  - deterministic AI tooling
  - WCAG 2.2
  - color vision deficiency
  - algorithmic bias
  - linguistic drift
  - invariant enforcement
  - accessibility engineering
---

# Beyond "Normal" Baselines: Linguistic Drift in AI Accessibility Tooling and Deterministic Enforcement of the Social Model of Disability

## Abstract

When large language models generate accessibility testing software, they frequently reproduce legacy medical-model terminology—such as labeling standard three-cone trichromacy as `"Normal Vision"`—even when the code itself is designed to dismantle sensory barriers. Examining a December 2026 forensic audit of `test_colorblind_contrast.py` (`Borealiscodes/micromegas/Accessibility`), this paper analyzes how inherited clinical phrasing subtly reinforces normative assumptions in computational tools. We distinguish between **medical-model framing** (which locates "deficiency" inside the human observer) and the **social model of disability** (which locates the barrier inside inaccessible chromatic and structural design). Finally, we present a concrete refactoring specification for `test_colorblind_contrast.py` and propose an architectural blueprint for **deterministic invariant linters and pre-commit guards** that enforce social-model consistency across AI-assisted software development.

---

## 1. Introduction: When Anti-Exclusion Code Inherits Medical-Model Language

During the development of `test_colorblind_contrast.py`—a zero-dependency Python forensic suite written to prove why saturated red-on-black prohibition badges collapse for color-blind viewers—the AI assistant generated a transformation dictionary mapping four perceptual profiles:

* `"Trichromacy (Normal)"`
* `"Protanopia (Red-Blind)"`
* `"Deuteranopia (Green-Blind)"`
* `"Tritanopia (Blue-Blind)"`

Although the mathematical intent was purely photometric—establishing the unshifted identity matrix ($\mathbf{I}_3$) as a reference coordinate for WCAG 2.2 relative luminance calculations—the parenthetical label **`(Normal)`** introduced an unintended normative hierarchy.

Large language models do not invent technical vocabulary in a vacuum; they statistically sample from historical scientific, clinical, and engineering corpora. In twentieth-century ophthalmology and colorimetry (e.g., Viénot et al., 1999; Machado et al., 2009), *"normal trichromacy"* became standard shorthand for unshifted L-, M-, and S-cone spectral sensitivity. When an AI assistant reproduces that shorthand uncritically inside an accessibility tool, it creates **epistemic friction**: the code's *math* works to eliminate barriers, while its *labels* echo a medicalized framing that treats non-trichromatic perception as a deviation from a human norm.

---

## 2. Medical Model vs. Social Model in Computational Accessibility

Understanding why terminology matters in test suites requires contrasting two foundational frameworks in disability theory:

| Dimension | Medical Model Framing | Social Model of Disability Framing |
| :--- | :--- | :--- |
| **Locus of the Barrier** | Located inside the individual's biology (e.g., "cone deficiency" or "abnormal vision"). | Located inside the environment and artifact design (e.g., low-luminance `#E60000` on `#000000`). |
| **Role of the Reference Metric** | Treats three-cone trichromacy as the universal human default; other profiles are edge cases. | Treats CIE trichromacy strictly as an **orthogonal coordinate basis** alongside dichromatic and anomalous projections. |
| **Design Success Criterion** | "The primary design works for normal users, with optional accommodations for others." | "An artifact is structurally invalid unless all perceptual profiles pass WCAG AAA simultaneously." |

Under the **social model of disability** (Oliver, 1983; codified in the UN Convention on the Rights of Persons with Disabilities), a person with protanopia is not disabled by their retina; they are disabled by an interface designer who encodes critical meaning in pure red light against a black background. 

Consequently, calling trichromacy `"Normal"` obscures the true subject of the audit. The test suite is not testing *human eyes* for normality; it is testing *design artifacts* for structural invariance across diverse human perceptual systems.

---

## 3. Refactoring Plan for `test_colorblind_contrast.py` (`v1.1`)

To align `test_colorblind_contrast.py` fully with social-model precision while keeping its optical math 100% intact, the refactor introduces four deterministic changes:

### 3.1 Replacing Normative Labels with Photometric Basis Identifiers
* **Deprecated Key:** `"Trichromacy (Normal)"`
* **Refactored Key:** `"CIE Trichromatic Basis (Identity)"`
* **Dichromatic Keys:**
  * `"Protanopic Projection (L-Cone Spectral Shift)"`
  * `"Deuteranopic Projection (M-Cone Spectral Shift)"`
  * `"Tritanopic Projection (S-Cone Spectral Shift)"`

### 3.2 Universal Invariant Assertion (`assert_universal_legibility`)
Rather than treating trichromacy as a primary pass condition and color-vision projections as secondary checks, the refactored test suite evaluates all four perceptual matrices as a **single atomic invariant**. If *any* perceptual projection falls below the `7.0:1` WCAG AAA threshold, the entire build artifact fails validation.

### 3.3 Machine-Readable Audit Receipt (`JSONL` Output)
Adding a `--json-out` flag enables `test_colorblind_contrast.py` to emit deterministic, SHA-256-verifiable audit records compatible with `Berne-Provenance-Toolkit` manifests, proving that accessibility compliance was verified prior to publication.

---

## 4. Architectural Blueprint: Deterministic Tooling to Enforce Social-Model Consistency in AI Workflows

Because probabilistic language models routinely drift back toward medical-model defaults (such as `"normal vision"`, `"able-bodied"`, or `"suffers from"`), relying on prompt instructions alone is insufficient. Consistent enforcement requires **deterministic guardrails** wrapped around AI generation pipelines—mirroring the architecture of `ndh-mimeograph-engine` and `Berne-Provenance-Toolkit`.

### 4.1 Four-Layer Deterministic Enforcement Pipeline

1. **Deterministic Terminology Linter (`social_model_lint.py`):**
   A zero-dependency static analyzer (run as a Git pre-commit hook and CI gate) that scans code identifiers, UI strings, and documentation against an explicit **Normative-to-Descriptive Mapping Table**:
   * Flags medicalized defaults (`"normal vision"`, `"normal user"`, `"wheelchair-bound"`, `"invalid input"` in human contexts) and suggests neutral, architectural equivalents (`"CIE identity baseline"`, `"primary cohort"`, `"wheelchair user"`).
2. **Pre-Softmax Logit Masking / Post-Generation Sequence Guards:**
   In local LLM workflows (such as `ndh-mimeograph-engine`'s `LogitSteerer`), banned ableist or pathologizing token sequences can be suppressed at inference time or caught deterministically via post-generation regex assertions before text reaches a user interface.
3. **Multi-Profile Accessibility Gatekeeping (`WCAG-AAA` Matrix Lock):**
   Any UI component, SVG emblem, or CSS palette generated by an AI assistant must pass a deterministic contrast and typography check across **all** simulated visual profiles (trichromatic, dichromatic, grayscale, and 200% zoom scaling) before a pull request can merge.
4. **Provenance & Accessibility Metadata Binding:**
   Every compiled visual asset embeds a deterministic metadata block attesting both **human authorship** and **multi-profile accessibility verification**, preventing downstream aggregators or AI tools from silently stripping accessibility attributes (`aria-label`, `<title>`, `<desc>`, or transparent alpha channels).

---

## 5. Conclusion

Language in engineering tools is never merely decorative; it encodes assumptions about who a system is built for. While AI assistants naturally echo legacy clinical terms like `"Normal Vision"` from their training corpora, human architects can override that drift through explicit disclaimers, refactored vocabulary, and deterministic CI gates. By embedding the **social model of disability** directly into linters, contrast matrices, and provenance manifests, developers ensure that accessibility is enforced not by statistical luck, but by verifiable mathematical invariant.

---

## References

Hedling, B. S. (2026a). *Redesigning prohibition: A deterministic, accessibility-first blueprint for nuanced AI governance badges in independent horror media*. GitHub (`Borealiscodes/micromegas/Accessibility`). https://github.com

Hedling, B. S. (2026b). *Berne-Provenance-Toolkit: Zero-dependency forensic CLI tool & creator curriculum for auditing MCP servers, scrapers, and aggregators (v2.0.0)* [Computer software]. GitHub. https://github.com

Hedling, B. S. (2026c). *ndh-mimeograph-engine: Air-gapped human rights & witness literature engine countering transnational repression on offline ARM64/Termux devices* [Computer software]. GitHub. https://github.com

Machado, G. M., Oliveira, M. M., & Fernandes, L. A. (2009). A physiologically-based model for simulation of color vision deficiency. *IEEE Transactions on Visualization and Computer Graphics*, 15(6), 1291–1298. https://doi.org

Oliver, M. (1983). *Social work with disabled people*. Macmillan.

United Nations. (2006). *Convention on the rights of persons with disabilities*, Preamble & Article 9. United Nations Treaty Series, 2515, 3. https://ohchr.org

Viénot, F., Brettel, H., & Mollon, J. D. (1999). Digital video colourmaps for checking the legibility of displays by dichromats. Color Research & Application, 24(4), 243–252. doi.org<243::AID-COL5>3.0.CO;2-3

World Wide Web Consortium (W3C). (2023). Web Content Accessibility Guidelines (WCAG) 2.2 (W3C Recommendation). https://w3.org


