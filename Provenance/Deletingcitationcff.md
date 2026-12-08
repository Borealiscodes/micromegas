---
title: "Why Deleting CITATION.cff Was Valid: Multi-Generational Authorship, Schema Reductionism, and Provenance Integrity in Forked Repositories"
author: "Borealis Serenity Hedling"
orcid: "0009-0004-7968-5707"
date: "2026-12-08"
license: "CC-BY-4.0"
keywords:
  - CITATION.cff
  - software provenance
  - open-source attribution
  - Berne Convention
  - Article 6bis moral rights
  - multi-generational forks
  - metadata reductionism
  - epistemic custody
---

# Why Deleting `CITATION.cff` Was Valid: Multi-Generational Authorship, Schema Reductionism, and Provenance Integrity in Forked Repositories

## Abstract

When a Citation File Format (`CITATION.cff`) file fails to parse on GitHub—or forces complex, multi-generational software forks into a single flattened author list—deleting the file rather than forcing compliance can be a principled act of provenance stewardship. Examining the decision to remove `CITATION.cff` from `Borealiscodes/micromegas` in December 2026, this paper analyzes the structural mismatch between rigid single-work citation schemas and layered open-source research forks. Tracing a three-tier genealogy spanning Abdullah Barhoum (`AbdBarho`, 2022–2024), Flyxion (`standardgalactic`), and Borealis Serenity Hedling (2026), we demonstrate that forcing a single top-level `CITATION.cff` risks **attribution distortion** under Article 6bis of the Berne Convention, creates **automated metadata scraping artifacts**, and elevates brittle parser compliance over transparent, human-readable provenance ledgers (`CONTRIBUTORS.md`, `LICENSE`, and scoped sub-directory documentation).

---

## 1. Introduction: When Metadata Automation Distorts Lineage

In contemporary open-source research workflows, `CITATION.cff` is widely promoted as a best practice for making software and preprints machine-citable via GitHub's *"Cite this repository"* widget and automated Zenodo archiving. However, metadata standards are not neutral containers; they impose an ontological model of authorship onto the repositories they describe.

During the December 2026 development of the `Borealiscodes/micromegas` research fork, an attempt was made to introduce a root-level `CITATION.cff` file. After encountering schema parsing failures—and recognizing how the file's structure interacted with the repository's multi-layered history—the maintainer deliberately **deleted `CITATION.cff`** rather than forcing a simplified, compliant stub.

Far from neglecting attribution, removing `CITATION.cff` resolved three concrete technical and ethical conflicts:

1. **Preventing Attribution Misrepresentation Across Fork Layers**
2. **Rejecting Brittle Schema Reductionism**
3. **Preserving Scoped, Human-Auditable Provenance Ledgers**

---

## 2. The Multi-Generational Fork Problem: Whose Work Is Being Cited?

As documented in `Borealiscodes/micromegas/CONTRIBUTORS.md`, the repository is not a monolithic single-author creation; it is a **three-tier palimpsest of distinct engineering and epistemic contributions**:

| Repository Layer | Primary Stewards | Scope of Contribution |
| :--- | :--- | :--- |
| **Layer 1: Foundational Containerization (2022–2024)** | Abdullah Barhoum (`AbdBarho`) & 22 upstream contributors | Reproducible Docker execution infrastructure (`stable-diffusion-webui-docker`, 237 commits). |
| **Layer 2: Cinematographic Orchestration & Catalogue** | Flyxion (`standardgalactic`) | Local synthesis pipelines, editable temporal manifests (`generate_collection.py`), and *Micromegas* / *Steel Sky*. |
| **Layer 3: Accessibility & Governance Research Fork (2026)** | Borealis Serenity Hedling | Preprints on deterministic vs. stochastic AI, disability law, WCAG-AAA emblem rendering, and social-model linters (`./Accessibility`). |

A root-level `CITATION.cff` forces a binary choice that distorts this reality:

* **Option A (Listing Only the Fork Maintainer):** If the root `CITATION.cff` lists only Borealis Serenity Hedling as `authors`, automated citation scrapers and GitHub's citation widget attribute the entire upstream *Micromegas* and Docker infrastructure to the fork maintainer—violating **Attribution Integrity** and erasing upstream labor.
* **Option B (Listing All Upstream & Fork Authors Together):** Combining 23 Docker engineers, Flyxion, and the accessibility researcher into a single flat `authors` array implies a joint collaboration that never occurred, falsely associating upstream authors with experimental disability-law preprints and prototype linters they did not author or endorse.

Under **Article 6bis of the Berne Convention** (Moral Rights of Attribution and Integrity), accurate provenance requires keeping distinct layers of intellectual creation clearly separated rather than collapsing them into a misleading composite credit.

---

## 3. Schema Reductionism vs. Forensic Honesty

Beyond authorship ambiguity, `CITATION.cff` enforces strict YAML schema constraints—requiring single top-level license strings, standardized entity types (`software` vs. `dataset`), and uniform URL validation—that flatten hybrid repositories.

`Borealiscodes/micromegas` intentionally combines heterogeneous artifacts under dual licensing:
* Upstream and prototype code governed by **MIT** (and upstream `LICENSE` terms)
* Original preprints, visual blueprints, and public science explainers governed by **CC-BY-4.0**
* Unreconciled historical commit telemetry preserved explicitly in `CONTRIBUTORS.md` without artificial smoothing

When a strict YAML parser rejects a file because a repository spans multiple licenses, authors, and artifact types, **the parser failure reveals a limitation of the metadata schema, not a defect in the repository's provenance.** Deleting a broken or reductive `CITATION.cff` prevents downstream aggregators from ingesting partial, malformed, or misleading citation records.

---

## 4. Superior Alternatives: Scoped Provenance Ledgers

Removing `CITATION.cff` does not leave the repository uncitable; instead, it restores authority to explicit, layered documentation that accurately reflects how each component was created:

1. **Root `README.md` with Explicit Lineage Header:** Clearly distinguishes upstream authorship (`Flyxion` / `standardgalactic/micromegas`) from the research fork (`Borealiscodes`), warning visitors that `./Accessibility` tools are proof-of-concept prototypes.
2. **`CONTRIBUTORS.md` & Upstream `LICENSE`:** Preserves verbatim historical credit for all 23 upstream infrastructure contributors (`AbdBarho` et al.) alongside exact commit-count context.
3. **Artifact-Level YAML Frontmatter & SHA-256 Receipts:** Each `.md` preprint inside `./Accessibility` carries its own self-contained YAML metadata block (`title`, `author`, `orcid`, `date`, `license: CC-BY-4.0`), while Python prototypes emit deterministic SHA-256 audit receipts—allowing individual papers or scripts to be cited accurately without misattributing the rest of the repository.

---

## 5. Conclusion

Deleting `CITATION.cff` in `Borealiscodes/micromegas` was a sound, provenance-preserving decision. When automated citation schemas cannot represent multi-generational forks without flattening distinct lineages or misattributing authorship, **omitting the machine-generated shortcut in favor of explicit, layered human documentation protects both upstream creators and fork maintainers.** True provenance is measured by accuracy of attribution, not by compliance with a broken YAML widget.

---

## References

Berne Convention for the Protection of Literary and Artistic Works, September 9, 1886, as revised at Paris on July 24, 1971, 1161 U.N.T.S. 3. https://wipo.int

Druskat, S., Spaaks, J. H., Chue Hong, N., Haines, R., Baker, J., Bliven, S., Willighagen, E., Pérez-Suárez, D., & Konovalov, O. (2021). *Citation File Format (CFF) (Version 1.2.0)* [Computer software specification]. Zenodo. https://doi.org

Hedling, B. S. (2026a). *Multi-generational code lineage and epistemic custody: Provenance tracking across forked AI synthesis architectures*. GitHub (`Borealiscodes/micromegas`). https://github.com

Hedling, B. S. (2026b). *Berne-Provenance-Toolkit: Zero-dependency forensic CLI tool & creator curriculum for auditing MCP servers, scrapers, and aggregators (v2.0.0)* [Computer software]. GitHub. https://github.com
