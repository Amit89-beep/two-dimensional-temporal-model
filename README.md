# Two-Dimensional Temporal Model (TDTM)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Status: Speculative Preliminary Framework](https://img.shields.io/badge/Status-Speculative%20Preliminary%20Framework-orange.svg)](#current-research-status)

> **Scientific Disclaimer:** The Two-Dimensional Temporal Model (TDTM) is a **speculative, preliminary theoretical physics proposal**. It is **not** established physics, has **not** been experimentally validated, and currently faces **unresolved mathematical consistency challenges**—most notably an imaginary-frequency instability in unconstrained scalar field theory on a $(+,+,+,-,-)$ background. This repository is published to invite mathematical criticism, independent verification, and open scientific collaboration.

---

## Research Summary

The **Two-Dimensional Temporal Model (TDTM)** investigates the hypothesis that physical reality is embedded in a five-dimensional manifold with three spatial dimensions and **two independent temporal dimensions**:

$$X^A = (x, y, z, t, u)$$

- $(x, y, z)$: ordinary spatial coordinates.
- $t$: a global mathematical temporal reference coordinate used to compare histories.
- $u$: a second, physical, potentially traversable temporal coordinate indexing distinct timelines $H_u(t)$ with local clock rates $d\tau_u = N(u, t)\,dt$.

Unlike existing gauge-constrained two-time physics frameworks (such as Itzhak Bars' 2T-physics, which uses $\mathrm{Sp}(2,\mathbb{R})$ gauge symmetry to eliminate redundant degrees of freedom and recover effective one-time descriptions), TDTM explores whether $u$ could remain a **physically independent, traversable dimension**—and examines the severe mathematical and physical obstacles that arise when doing so.

---

## Central Hypothesis

1. Physical reality may possess a five-dimensional coordinate structure $X^A = (x, y, z, t, u)$ with a preliminary candidate signature $(+,+,+,-,-)$.
2. Each fixed value of $u$ corresponds to a distinct timeline $H_u(t)$ with its own local clock rate $N(u, t) > 0$ and potentially $u$-dependent effective physical constants $c(u), G(u), \alpha_i(u)$.
3. Physical entities may traverse $u$ ($du/d\lambda \neq 0$) while maintaining forward progression in the global reference coordinate ($dt/d\lambda > 0$, a provisional condition).
4. Matter traversing $u$ is assumed to gradually adapt to the local physical laws encountered along its worldline, raising unresolved questions about how physical clocks, conservation laws, and causality behave during transitions.

---

## Current Mathematical Framework

- **Preliminary Flat Metric:** $d\Sigma^2 = dx^2 + dy^2 + dz^2 - C_t^2 dt^2 - C_u^2 du^2$
- **Lapse-Modified Candidate Metric:** $d\Sigma^2 = dx^2 + dy^2 + dz^2 - C_t^2 N(u, t)^2 dt^2 - C_u^2 du^2$
- **Geodesic Equations:** Independently verified via Christoffel symbols and Euler–Lagrange equations for $L = \frac{m}{2} g_{AB} \dot{X}^A \dot{X}^B$.
- **Unconstrained Scalar Field Test:** $\square_5 \phi = 0$ yields the dispersion relation $\frac{\omega^2}{C_t^2 N^2} = |\mathbf{k}|^2 - \frac{q^2}{C_u^2}$, which produces **imaginary frequencies ($\omega^2 < 0$)** whenever $q^2 / C_u^2 > |\mathbf{k}|^2$.

Detailed derivations are documented in [`mathematics/`](mathematics/) and [`paper/main.tex`](paper/main.tex).

---

## Current Research Status

| Component | Status | Notes |
|---|---|---|
| 5D metric & Christoffel symbols | Formulated & Verified | Verified by hand and symbolic computation |
| Geodesic & particle action | Provisional | Derived for quadratic affine Lagrangian |
| Naive 5D scalar field | **Fails stability test** | Exhibits $\omega^2 < 0$ modes for $q^2/C_u^2 > |\mathbf{k}|^2$ |
| Constraint / gauge mechanism | Unresolved | Open question: can stability be restored without eliminating $u$? |
| Matter transformation & clocks | Unresolved | Provisional clock-preservation rule conflicts with matter adaptation |
| Experimental predictions | None | Framework does not yet yield falsifiable predictions |

---

## Known Limitations

- **Ultrahyperbolic Instability:** The unconstrained wave equation on $(+,+,+,-,-)$ is ultrahyperbolic and admits exponentially growing/decaying modes in $t$ as well as ill-posed standard Cauchy initial-value problems.
- **No Proven Causal Law:** The condition $dt/d\lambda > 0$ is imposed provisionally and is not yet derived from a covariant principle.
- **No Dynamical Action for Variable Constants:** $c(u)$, $G(u)$, and $\alpha_i(u)$ are conceptual hypotheses without a coupled field-theoretic action.
- **No Falsifiable Predictions:** No observable currently distinguishes TDTM from standard general relativity.

---

## Open Research Problems

Individual problem statements are maintained in [`open-problems/`](open-problems/):

- [Causality](open-problems/causality.md)
- [Stability](open-problems/stability.md)
- [Field Theory](open-problems/field_theory.md)
- [Timeline Transitions](open-problems/timeline_transitions.md)
- [Variable Physical Constants](open-problems/variable_constants.md)
- [Matter Transformation](open-problems/matter_transformation.md)
- [Energy Conservation](open-problems/energy_conservation.md)
- [Experimental Predictions](open-problems/experimental_predictions.md)

---

## Repository Structure

```text
two-dimensional-temporal-model/
├── README.md
├── CONTRIBUTING.md
├── CITATION.cff
├── LICENSE
├── .gitignore
├── paper/
│   ├── main.tex
│   └── references.bib
├── mathematics/
│   ├── geometry.md
│   ├── geodesic_equations.md
│   ├── particle_dynamics.md
│   └── stability_analysis.md
├── open-problems/
│   └── ... (8 topic files)
├── literature/
│   └── literature_review.md
├── simulations/
│   └── README.md
└── docs/
    ├── research_roadmap.md
    └── collaboration_policy.md
```

---

## How to Contribute

We welcome rigorous mathematical critiques, counterexamples, constraint proposals, and corrections. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`docs/collaboration_policy.md`](docs/collaboration_policy.md) before opening an issue or pull request.

---

## Citation Information

If you reference or critique this preliminary framework, please use the metadata in [`CITATION.cff`](CITATION.cff).

---

## Author Information

- **Author:** Amit Dwivedi
- **Affiliation:** Independent Researcher

---

## AI Assistance Disclosure

An AI language model was used as an assistive tool during manuscript drafting, literature organization, and symbolic verification. The author directed the research, evaluated all arguments, and retains full responsibility for the accuracy, interpretation, and conclusions of this work.
