# Open Problem: Stability

## Why It Matters
An unconstrained massless scalar field on the $(+,+,+,-,-)$ background yields $\omega^2/(C_t^2 N^2) = |\mathbf{k}|^2 - q^2/C_u^2$, producing imaginary frequencies ($\omega^2 < 0$) and exponential runaway modes $e^{\pm \gamma t}$ whenever $q^2/C_u^2 > |\mathbf{k}|^2$. A physical theory cannot have an unstable vacuum.

## What Is Established
- Naive $\square_5 \phi = 0$ fails the linear mode stability test, with exponential runaway modes in $t$ for $q^2/C_u^2 > |\mathbf{k}|^2$.
- **Phase 2 tests ([mathematics/stability_analysis.md](../mathematics/stability_analysis.md)):**
  - *Compactifying $u$* worsens the instability for $n \neq 0$ modes.
  - *Craig–Weinstein spectral restriction* ($|\mathbf{k}|^2 + \mu^2 \ge q^2/C_u^2$) stabilizes the linear theory while preserving $v_u \neq 0$, but is nonlocal and challenged by interactions.
  - *Lifshitz-type $-\frac{1}{2}\ell^2(\partial_u^2\phi)^2$* stabilizes massive fields with $\mu^2 \ge \frac{1}{4\ell^2 C_u^4}$ without $t$-evolution Ostrogradsky ghosts ($\mathcal{H} \ge 0$), at the cost of breaking 5D $SO(3,2)$ symmetry.
  - *Massless fields ($\mu = 0$)* remain unstable on non-compact $u \in (-\infty,\infty)$, but are stabilized on a finite Neumann interval $u \in [0, L_u]$ if $L_u \le \pi C_u \ell$ (bounding the $u$-span to the UV scale $\pi C_u \ell$).

## What Remains Unknown
- How to stabilize **massless** fields ($\mu = 0$) on a **non-compact** $u$-domain (or how to dynamically localize 4D gauge fields to $u = u_0$ in $(+,+,+,-,-)$).
- Whether nonlinear interactions preserve stability in either the Lifshitz-type or constrained-data approaches.

## Required Work & Success Criteria
- **Work needed:** Hamiltonian and spectral analysis of candidate constrained 5D actions.
- **Success:** A field theory with a bounded-below energy functional (or demonstrably absent runaway modes) that still allows non-trivial $u$-dynamics.
