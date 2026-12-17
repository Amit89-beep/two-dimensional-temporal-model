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

- **Preliminary Flat & Lapse Metrics:** $d\Sigma^2 = dx^2 + dy^2 + dz^2 - C_t^2 N(u, t)^2 dt^2 - C_u^2 du^2$ (with $G_{tt} \equiv G_{uu} \equiv 0$, requiring non-constant spatial metric for matter $T_{tt} > 0$).
- **Cosmological Extension ([`mathematics/cosmological_extension.md`](mathematics/cosmological_extension.md)):** $d\Sigma^2 = a(t,u)^2 d\mathbf{x}^2 - C_t^2 N(t,u)^2 dt^2 - C_u^2 du^2$ recovers the flat 4D Friedmann and continuity equations when $a_u = 0$, and links cross-timeline flux $T_{tu}=0$ to $\partial_u(a_t/N)=0$.
- **Geodesic & Transition Dynamics ([`mathematics/varying_constants.md`](mathematics/varying_constants.md)):** Verified via Euler–Lagrange equations; coupling $m(\Phi(u))$ to a 5D dilaton-like scalar $\Phi(u)$ generates $G_{\mathrm{eff}}(u)$, $\alpha_{\mathrm{eff}}(u)$, and a dynamical $u$-transition force.
- **Covariant Foliation & Causality ([`mathematics/causality_foliation.md`](mathematics/causality_foliation.md)):** Unit timelike vector $U_A$ provides a candidate temporal orientation $E_U = -g_{AB}U^A\dot{X}^B > 0$ ($\dot{t}>0$); preserving $E_U > 0$ for all admissible trajectories remains open.
- **Scalar-Field Stability ([`mathematics/stability_analysis.md`](mathematics/stability_analysis.md)):** Unconstrained $\square_5 \phi = 0$ fails ($\omega^2 < 0$ for $q^2/C_u^2 > |\mathbf{k}|^2$); a Lifshitz-type term $-\frac{1}{2}\ell^2(\partial_u^2\phi)^2$ stabilizes massive fields ($\mu^2 \ge \frac{1}{4\ell^2 C_u^4}$, $H \ge 0$ in $t$) and finite-interval massless fields ($L_u \le \pi C_u \ell$), at the cost of breaking 5D $\mathrm{SO}(3,2)$ symmetry and making $u$ spatial-like in the field Hamiltonian.
- **Clock Dynamics ([`mathematics/clock_dynamics.md`](mathematics/clock_dynamics.md)):** An illustrative adiabatic oscillator model replaces the clock-preservation contradiction in the slow-transit limit.

Detailed derivations are documented in [`mathematics/`](mathematics/), [`paper/main.tex`](paper/main.tex), and verified symbolically in [`simulations/verify_tdtm_math.py`](simulations/verify_tdtm_math.py).

---

## Current Research Status (v0.3.11)

| Component | Status | Notes |
|---|---|---|
| 5D metric, Christoffel & Einstein tensors | Verified | Checked by hand and SymPy (8-suite verification) |
| Cosmological $a(t,u)$ & 5D conservation | Verified | Recovers 4D Friedmann & continuity limits |
| Naive 5D scalar & non-compact Gaussian gauge | **Fails stability test** | $\omega^2 < 0$ scalar modes; exact Hermite $m_{4,1}^2 < 0$ gauge mode |
| Finite-interval gauge sector (`TDTM-Stable`) | **Conditionally stable** | Proca reduction & $H_{\mathrm{phys}} \ge 0$ for mixed BCs and $L_u \le L_{\mathrm{crit}}$ ($N=192$) |
| Two-time hypothesis (`TDTM-Core`) | **Unrealized in $S_M+S_L^{(A)}$** | Preferred-$t$ Lifshitz formulation makes $u$ spatial-like in $H$ |
| Clock dynamics & dilaton ansatz | **Partial** | Illustrative adiabatic clock & einbein ansatz; $\Phi$ action & profile open |
| Interacting QFT | Unresolved | $\lambda\phi^4$ non-renormalizable ($[\lambda]=-1/2$); UV completion open |
| Experimental predictions | None | Candidate quantities ($\Omega_u, m_{\mathrm{eff},n}^2$) only; no empirical bounds yet |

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
