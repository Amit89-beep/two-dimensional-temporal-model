# Contributing to the Two-Dimensional Temporal Model (TDTM)

Thank you for your interest in reviewing, critiquing, or contributing to the Two-Dimensional Temporal Model (TDTM) project. Because TDTM is a **speculative, preliminary theoretical framework** with known mathematical challenges, **critical scrutiny and negative results (e.g., no-go theorems or counterexamples) are just as valuable as constructive extensions**.

---

## Ways to Contribute

1. **Mathematical Corrections:** Fixing sign errors, index conventions, dimensional inconsistencies, or derivations in `paper/main.tex` or `mathematics/`.
2. **Proposing Alternative Formulations:** Suggesting constraint algebras, gauge symmetries, non-diagonal metrics, or modified actions that address the ultrahyperbolic instability without trivializing the $u$ dimension.
3. **Documenting Failed Approaches:** Recording attempts that fail to resolve an open problem (with explicit derivations showing why they fail) so other researchers do not repeat dead ends.
4. **Literature & Bibliographic Verification:** Adding verified peer-reviewed references or correcting citation metadata in `paper/references.bib` and `literature/literature_review.md`.
5. **Numerical / Symbolic Verification:** Adding reproducible scripts (e.g., SymPy, Mathematica, or Python PDE/dispersion solvers) under `simulations/`.

---

## Standards for Mathematical Claims

All pull requests or issues making mathematical or physical claims **must** adhere to the following standards:

- **Reproducible Derivations:** Show intermediate steps explicitly, or provide a self-contained symbolic/numerical script that reproduces the result.
- **Explicit Assumptions:** Clearly state metric signature conventions, coordinate domains, boundary conditions, and whether a result is a postulate or a derived theorem.
- **Verified References:** Every cited paper must include authentic bibliographic details (authors, title, journal/preprint ID, year, and DOI or arXiv identifier). Do not cite unverified or fabricated sources.
- **Intellectual Honesty:** Do not overstate results. If a proposed fix introduces a new pathology (e.g., ghosts, unitarity violation, or collapse of the $u$ dimension), document that trade-off explicitly.

---

## Opening Issues

Use GitHub Issues for:
- Reporting mathematical errors or typos in the manuscript or derivations.
- Discussing specific open problems in `open-problems/`.
- Proposing new research directions or numerical tests.

Please label issues clearly (e.g., `math-error`, `open-problem`, `literature`, `latex`, `question`).

---

## Submitting Pull Requests

1. Fork the repository and create a descriptive branch (e.g., `fix/christoffel-notation` or `proposal/constrained-scalar-action`).
2. Keep changes focused and well-documented.
3. If editing `paper/main.tex`, verify that the LaTeX syntax is valid and does not break compilation.
4. Do not commit temporary build artifacts (`.aux`, `.log`, `.bbl`, `.blg`, `.toc`, `.out`, etc.).
5. Clearly summarize what was changed, why, and what verification was performed.

---

## Authorship and Contribution Credit

- **Repository Contributions:** All accepted contributors are credited in the Git commit history and may be acknowledged in future versions of the manuscript.
- **Scientific Authorship:** Substantial, original theoretical or mathematical contributions that resolve open problems or co-develop new sections of a future manuscript may qualify for co-authorship by mutual agreement with the project founder (Amit Dwivedi), following standard academic authorship norms (e.g., ICMJE / APS guidelines).
- **AI Tools:** AI assistants may be used for drafting or symbolic checking, but AI systems cannot be listed as authors. Any AI assistance in contributed work must be transparently disclosed.
