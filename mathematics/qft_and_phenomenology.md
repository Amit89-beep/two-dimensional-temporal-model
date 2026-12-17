# Non-Compact Gauge Localization, Interacting QFT, and Observational Signatures

## 1. Non-Compact Massless Gauge Localization (Hermite No-Go)
Consider the frozen gauge-invariant Lifshitz action $S = S_M + S_L^{(A)}$ on $g_{AB} = \mathrm{diag}(1,1,1,-C_t^2,-C_u^2)$ ($\sqrt{|g|} = C_t C_u$):
$$S = \int d^4x\,du\,C_t C_u Z(u)\left[-\frac{1}{4}F_{\mu\nu}F^{\mu\nu} + \frac{1}{2 C_u^2}F_{u\mu}F_u{}^\mu - \frac{\ell^2}{2}(\partial_u F_{u\mu})(\partial_u F_u{}^\mu)\right]$$
On $\mathbb{R}$ with $Z(u) = e^{-u^2/\sigma^2}$, separating $A_\mu(x,t,u) = \epsilon_\mu(x,t)\psi(u)$ ($\square_4 \epsilon_\mu = +m_4^2 \epsilon_\mu$) in $A_u = 0$ gauge gives the exact Hermite eigenvalues:
$$m_{4,n}^2 = \frac{4n(n-1)\ell^2}{\sigma^4} - \frac{2n}{C_u^2 \sigma^2}, \qquad n = 0, 1, 2, \dots$$
Because $\psi_1(u) = 2u/\sigma$ has $\psi_1'' \equiv 0$, $m_{4,1}^2 = -\frac{2}{C_u^2\sigma^2} < 0$ for all $\ell > 0$. Thus **non-compact Gaussian gauge localization fails even with the Lifshitz term**.

On a finite interval $I = [-L_u/2, L_u/2]$ under the mixed essential + natural BCs ($A_u|_{\partial I}=0, F_{u\mu}|_{\partial I}=0$ essential; $\pi^u|_{\partial I}=0$ natural), $T = -L_4$ is self-adjoint with compact resolvent, the Wilson line $W = \int_I A_u\,du$ is gauge-removable for unconstrained $\chi|_{\partial I}$ ($\partial_u\chi|_{\partial I}=0$), and eliminating $A_{t,n}$ via Gauss's law yields 2 massless photons ($n=0$) and 3 healthy Proca polarizations ($n\ge 1$) with $H_{\mathrm{phys}} \ge 0$ for $L_u \le L_{\mathrm{crit}}(\sigma, C_u, \ell)$ (verified up to $N=192$ in `simulations/gauge_spectrum_audit.py`).

## 2. Interacting QFT and Effective Field Theory Status (OP15)
For the Lifshitz-stabilized scalar field with $\mathcal{L}_0$ (where $\omega_{\mathbf{k},q}^2 \ge 0$ and $\mathcal{H}_0 \ge 0$ in $t$):
- **Perturbative Unitarity:** Canonical quantization in $t$ yields a positive-norm Fock space (no negative-norm ghosts). Adding a Hermitian interaction $\mathcal{L}_{\mathrm{int}} = -\frac{\lambda}{4!}\phi^4$ ($\lambda > 0$) preserves a bounded-below Hamiltonian and formal $S$-matrix unitarity ($S^\dagger S = \mathbb{I}$).
- **Power-Counting (UV Scaling):** Under Lifshitz scaling $\mathbf{x} \to b\mathbf{x}$, $t \to b t$, $u \to b^{1/2} u$ ($\omega^2 \sim k^2 \sim q^4$), the effective scaling dimension is $d_{\mathrm{eff}} = 1 + 3 + \frac{1}{2} = \frac{9}{2}$, giving $[\phi] = \frac{5}{4}$ and:
  $$[\lambda] = d_{\mathrm{eff}} - 4[\phi] = -\frac{1}{2} < 0$$
- **Conclusion:** $\lambda \phi^4$ is **perturbatively unitary as an Effective Field Theory (EFT)** below a UV cutoff, but remains **power-counting non-renormalizable** in 5D (requiring either a UV completion or higher-order $\partial_u^6$ scaling).

## 3. Candidate Observational Signatures and Bounds (OP12 & OP13)
1. **Cosmological Friedmann Correction:** From [mathematics/cosmological_extension.md](cosmological_extension.md), any $u$-variation of $a(t,u)$ contributes an effective energy-density fraction:
   $$\Omega_u \equiv -\frac{C_t^2 N^2}{C_u^2 H_0^2}\left(\frac{a_{uu}}{a} + \frac{a_u^2}{a^2}\right)$$
   Observational bounds on extra dark-energy/curvature-like contributions constrain $|\Omega_u| \ll 1$ at late times and BBN/CMB epochs.
2. **Discrete Partner Spectrum:** On a finite interval $u \in [0, L_u]$ with $q_n = n\pi / L_u$, $n \ge 1$ excitations appear with shifted 4D mass-squared $m_{\mathrm{eff},n}^2 = \mu^2 - q_n^2/C_u^2 + \ell^2 q_n^4$. Non-observation of partner states at collider scales constrains $1/L_u$ (or the coupling of $n \ge 1$ modes to 4D matter).

*Disclaimer: These are EFT consistency bounds on TDTM parameters, not yet confirmed experimental predictions.*
