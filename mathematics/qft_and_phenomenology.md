# Non-Compact Gauge Localization, Interacting QFT, and Observational Signatures

## 1. Non-Compact Massless Gauge Localization (No-Go Without Lifshitz UV Term)
Consider a 5D $U(1)$ gauge field $A_M$ on $g_{AB} = \mathrm{diag}(1,1,1,-C_t^2,-C_u^2)$ coupled to a normalizable $u$-profile $Z(u) > 0$ ($\int_{-\infty}^{\infty} Z(u)\,du < \infty$) in axial gauge $A_u = 0$:
$$S_{\mathrm{gauge}} = -\frac{1}{4}\int d^4x\,du\,Z(u)\,F_{AB}F^{AB} = \int d^4x\,du\,Z(u)\left[-\frac{1}{4}F_{\mu\nu}F^{\mu\nu} + \frac{1}{2 C_u^2}(\partial_u A_\mu)(\partial_u A^\mu)\right]$$
Separating $A_\mu(x,t,u) = \epsilon_\mu(x,t)\psi(u)$ with $\square_4 \epsilon_\mu = m_4^2 \epsilon_\mu$ gives the Sturm–Liouville equation $\frac{1}{C_u^2 Z(u)}\frac{d}{du}(Z(u)\psi') = m_4^2 \psi$. Multiplying by $Z\psi^*$ and integrating over $u$:
$$m_4^2 = -\frac{\int_{-\infty}^{\infty} Z(u)|\psi'(u)|^2\,du}{C_u^2 \int_{-\infty}^{\infty} Z(u)|\psi(u)|^2\,du} \le 0$$
- **Result:** While a massless zero mode ($\psi_0 = \mathrm{const}, m_4^2 = 0$) is normalizable, **every excited mode ($\psi' \neq 0$) has $m_4^2 < 0$ (tachyonic instability)** because $g^{uu} = -1/C_u^2 < 0$.
- **Resolution requirement:** Non-compact gauge localization in $(+,+,+,-,-)$ cannot stabilize excited modes by $Z(u)$ alone; it additionally requires the Lifshitz UV term $-\frac{1}{2}\ell^2(\partial_u^2 A_\mu)^2$ with localization width $\sigma \lesssim C_u \ell$.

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
