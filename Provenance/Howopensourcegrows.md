---
title: "Multi-Generational Code Lineage and Epistemic Custody: Provenance Tracking Across Forked AI Synthesis Architectures"
author: "Borealis Serenity Hedling"
orcid: "0009-0004-7968-5707"
date: "2026-12-08"
license: "CC-BY-4.0"
keywords:
  - software provenance
  - git lineage
  - epistemic custody
  - Berne Convention
  - attribution integrity
  - open-source governance
  - deterministic orchestration
---

# Multi-Generational Code Lineage and Epistemic Custody: Provenance Tracking Across Forked AI Synthesis Architectures

## Abstract

Public debates over artificial intelligence frequently treat computational art and creative software as unauthored black boxes divorced from human labor. Examining the multi-generational repository lineage documented in `Borealiscodes/micromegas/CONTRIBUTORS.md`, this paper demonstrates how open-source software forks function as living chains of **epistemic custody and attribution provenance**. Tracing a three-tier architectural genealogy—from foundational containerization (`AbdBarho/stable-diffusion-webui-docker`, 2022–2024), through deterministic temporal orchestration (`standardgalactic/micromegas` and *Steel Sky* by Flyxion), to accessibility and Berne Convention governance audits (`Borealiscodes/micromegas`)—we analyze why preserving granular commit histories, unreconciled telemetry notes, and moral-rights attribution counters the erasure inherent in both commercial scraping and blanket "AI slop" dismissals.

---

## 1. Introduction: The Myth of the Unauthored Machine

When critics dismiss all AI-adjacent creative work as unauthored machine output, they overlook the deep layers of human engineering, curation, and infrastructural maintenance embedded beneath every local synthesis pipeline. 

Unlike opaque commercial web APIs that strip away training lineage and contributor credit, local open-source production environments preserve an auditable **chain of human stewardship**. The `CONTRIBUTORS.md` ledger inside `Borealiscodes/micromegas` offers a concrete case study in how multi-generational software forks document collective technical labor across distinct creative and philosophical eras.

---

## 2. Three Layers of Architectural & Epistemic Lineage

Rather than originating from a single prompt or isolated script, the `micromegas` research fork rests on three distinct, explicitly attributed strata of human engineering:

| Lineage Tier | Repository / Artifact | Primary Maintainers | Core Architectural & Epistemic Contribution |
| :--- | :--- | :--- | :--- |
| **Tier 1: Foundational Infrastructure (2022–2024)** | `AbdBarho/stable-diffusion-webui-docker` | Abdullah Barhoum (`AbdBarho`) & 22 upstream contributors (237 commits) | Reproducible containerized execution environments (`Docker`), decoupling local inference weights from fragile host dependencies. |
| **Tier 2: Temporal Orchestration & Catalogue** | `standardgalactic/micromegas` & *Steel Sky* | Flyxion (`standardgalactic`) | Decoupling image synthesis from temporal composition via editable manifests (`generate_collection.py`), 440-project screenplay catalogues, and FFmpeg assembly. |
| **Tier 3: Accessibility & Provenance Governance (2026)** | `Borealiscodes/micromegas` (`./Accessibility`) | Borealis Serenity Hedling | Deterministic WCAG-AAA specification rendering, social-model terminology linting, disability-law analysis, and Berne Convention provenance auditing. |

### 2.1 Preserving Unreconciled Telemetry as Forensic Honesty

A notable detail in `CONTRIBUTORS.md` is its explicit refusal to smooth over minor discrepancies between measurement instruments:

* `git shortlog` records **237 commits** across 23 contributors (with 208 commits by Abdullah Barhoum across three git author aliases).
* GitHub's weekly commit graph totals **255 commits** across 2022–2024.

Rather than silently overwriting one figure to manufacture artificial neatness, the documentation notes that *"the two sources were not reconciled, so treat both as approximate"* and explicitly acknowledges that commit counts omit code review, issue triage, and conceptual design work. In forensic provenance engineering—mirroring the non-interpolating `UNESTABLISHED` invariants of `ndh-mimeograph-engine`—**preserving measurement variance rather than hallucinating consensus is a hallmark of epistemic integrity.**

---

## 3. Git History as Berne Convention Attribution Infrastructure

Under **Article 6bis of the Berne Convention**, authors hold an inalienable **Right of Attribution (Paternity)** and **Right of Integrity** over their intellectual creations—rights that survive even when works are adapted, forked, or incorporated into derivative systems.

In collaborative computational art, preserving `CONTRIBUTORS.md`, upstream `LICENSE` files, and cryptographic commit graphs operationalizes Article 6bis at the filesystem level:

1. **Non-Erasure of Infrastructural Labor:** Container engineers (`AbdBarho` et al.), temporal systems architects (`Flyxion`), and accessibility/legal researchers (`Hedling`) remain visibly linked in a verifiable directed acyclic graph (DAG) rather than being flattened into anonymous training weights.
2. **Separation of Custody Across Forks:** Each fork clearly delineates where upstream code ends and derivative inquiry begins—preventing downstream users from misattributing experimental accessibility prototypes to upstream authors, or vice versa.
3. **Resilience Against Schema Fragility:** Even when high-level metadata parsers (such as GitHub's `CITATION.cff` validator) fail on strict YAML schema edge cases, underlying plain-text ledgers (`CONTRIBUTORS.md`, `LICENSE`, and deterministic SHA-256 receipts) keep the human provenance chain human-readable and machine-auditable.

---

## 4. Conclusion

The `micromegas` lineage demonstrates that local, deterministic AI workflows are not the antithesis of human authorship—they are **palimpsests of documented human craft**. By maintaining transparent contributor ledgers, preserving upstream licenses, and refusing to fabricate artificial consensus over historical metrics, open-source research forks model how provenance engineering can protect both artistic integrity and collaborative attribution.

---

## References

Barhoum, A., & Contributors. (2024). *stable-diffusion-webui-docker* [Computer software]. GitHub. https://github.com

Berne Convention for the Protection of Literary and Artistic Works, September 9, 1886, as revised at Paris on July 24, 1971, 1161 U.N.T.S. 3. https://wipo.int

Flyxion. (2026). *Micromegas & Steel Sky: Local cinematographic synthesis and temporal composition* [Computer software]. GitHub. https://github.com

Hedling, B. S. (2026). *Berne-Provenance-Toolkit: Zero-dependency forensic CLI tool & creator curriculum for auditing MCP servers, scrapers, and aggregators (v2.0.0)* [Computer software]. GitHub. https://github.com
