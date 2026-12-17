# Preliminary Scalar-Field Stability Analysis

## 1. Unconstrained Wave Equation
On the candidate metric with constant $N > 0$, $\sqrt{g} = C_t C_u N$ is constant. The covariant five-dimensional d'Alembertian $\square_5 \phi = \frac{1}{\sqrt{g}}\partial_A(\sqrt{g}\,g^{AB}\partial_B\phi) = 0$ gives:
$$\frac{\partial^2 \phi}{\partial x^2} + \frac{\partial^2 \phi}{\partial y^2} + \frac{\partial^2 \phi}{\partial z^2} - \frac{1}{C_t^2 N^2}\frac{\partial^2 \phi}{\partial t^2} - \frac{1}{C_u^2}\frac{\partial^2 \phi}{\partial u^2} = 0$$

## 2. Dispersion Relation
Substituting the plane-wave ansatz $\phi(\mathbf{x}, t, u) = \exp[i(\mathbf{k}\cdot\mathbf{x} - \omega t + q u)]$:
$$-|\mathbf{k}|^2 + \frac{\omega^2}{C_t^2 N^2} + \frac{q^2}{C_u^2} = 0 \implies \frac{\omega^2}{C_t^2 N^2} = |\mathbf{k}|^2 - \frac{q^2}{C_u^2}$$

## 3. Imaginary-Frequency Instability
Whenever:
$$\frac{q^2}{C_u^2} > |\mathbf{k}|^2$$
the right-hand side is strictly negative, so $\omega^2 < 0$ and:
$$\omega = \pm i \gamma, \qquad \gamma = C_t N \sqrt{\frac{q^2}{C_u^2} - |\mathbf{k}|^2} > 0$$
The time-dependence becomes $e^{-i\omega t} = e^{\pm \gamma t}$, producing **exponentially growing modes** in global time $t$.

## 4. Implications
1. An unconstrained scalar field on $(+,+,+,-,-)$ is dynamically unstable.
2. The PDE is **ultrahyperbolic**, so standard initial-value problems on $t = \mathrm{const}$ are ill-posed (Craig & Weinstein 2009).
3. Any viable field theory for TDTM must resolve this instability—either via constraints, restricted initial data, or modified dynamics—without destroying the physical role of $u$.

---

## 5. Phase 2 Stabilization Tests
Three candidate mechanisms have been tested against the massive dispersion relation $\frac{\omega^2}{C_t^2 N^2} = |\mathbf{k}|^2 + \mu^2 - \frac{q^2}{C_u^2}$:

1. **Compactification of $u$ ($q_n = 2\pi n / L_u$) — FAILS:**  
   Because $u$ has a `−` signature, compactifying $u$ subtracts $q_n^2 / C_u^2$. Smaller $L_u$ produces larger $q_n$, turning every $n \neq 0$ mode with $|q_n|/C_u > \mu$ into an unstable tachyonic mode ($\omega^2 < 0$) at $|\mathbf{k}| = 0$.

2. **Craig–Weinstein Nonlocal Spectral Restriction ($|\mathbf{k}|^2 + \mu^2 \ge q^2/C_u^2$) — PARTIAL (Linear Only):**  
   Restricting initial data in Fourier space to the stable cone keeps $\omega$ real and preserves $u$-propagation ($v_u = \partial\omega/\partial q \neq 0$). However, this condition is nonlocal in $(x,y,z,u)$ and is not automatically preserved by nonlinear interactions.

3. **Lifshitz-Type Higher-Derivative $u$-Term ($-\frac{1}{2}\ell^2(\partial_u^2\phi)^2$) — WORKS FOR MASSIVE FIELDS ($\mu^2 \ge \frac{1}{4\ell^2 C_u^4}$):**  
   Adding $-\frac{1}{2}\ell^2(\partial_u^2\phi)^2$ to $\mathcal{L}$ yields:
   $$\frac{\omega^2}{C_t^2 N^2} = |\mathbf{k}|^2 + \mu^2 - \frac{q^2}{C_u^2} + \ell^2 q^4$$
   - Verified with SymPy: $\omega^2 \ge 0$ for all $(\mathbf{k}, q)$ when $\mu^2 \ge \frac{1}{4\ell^2 C_u^4}$.
   - Because $\mathcal{L}$ remains first-order in $\partial_t\phi$, there are **no Ostrogradsky ghosts in $t$-evolution** and the $t$-Hamiltonian is positive semi-definite ($\mathcal{H} \ge 0$).
   - **Limitation:** Breaks 5D $SO(3,2)$ Lorentz symmetry and **does not stabilize massless fields ($\mu = 0$)** on an infinite $u$-domain, which remain unstable for $0 < |q| < \frac{1}{\ell C_u}$ at $|\mathbf{k}| = 0$.

4. **Massless Fields ($\mu = 0$) on a Finite $u$-Interval $[0, L_u]$ + Lifshitz Term — WORKS IF $L_u \le \pi C_u \ell$:**  
   If $u \in [0, L_u]$ with Neumann boundary conditions ($\partial_u \phi = 0$ at $u = 0, L_u$, avoiding closed $u$-loops), then $q_n = n\pi / L_u$ ($n = 0, 1, 2, \dots$):
   - For $n = 0$: $\omega^2/(C_t^2 N^2) = |\mathbf{k}|^2$ (exact 4D massless dispersion).
   - For all $n \ge 1$: $-\frac{q_n^2}{C_u^2} + \ell^2 q_n^4 \ge 0$ for all $|\mathbf{k}| \ge 0$ if and only if $L_u \le \pi C_u \ell$.
   - **Limitation:** Bounds the total $u$-span by the UV scale $\pi C_u \ell$ (making $u$ a microscopic timeline band if $\ell$ is microscopic). For non-compact $u \in (-\infty,\infty)$, massless gauge fields would instead require localization to 4D timeline slices ($u = u_0$).
