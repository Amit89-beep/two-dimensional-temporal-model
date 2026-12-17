# Phase 2 Cosmological Extension: $a(t,u)$ Metric, Geodesics, and 5D Conservation

## 1. Motivation
In [mathematics/geometry.md](geometry.md), we showed that the constant-space ansatz $g_{AB} = \mathrm{diag}(1,1,1,-C_t^2 N(u,t)^2,-C_u^2)$ has $G_{tt} \equiv 0$, meaning it cannot support ordinary matter/energy density ($T_{tt} > 0$) in 5D General Relativity. Promoting the spatial metric to $a(t,u)^2$ gives the minimal cosmological generalization:
$$d\Sigma^2 = a(t,u)^2\left(dx^2 + dy^2 + dz^2\right) - C_t^2 N(t,u)^2\,dt^2 - C_u^2\,du^2$$

## 2. 5D Einstein Tensor ($G_{AB} = R_{AB} - \frac{1}{2} R g_{AB}$)
Writing $a_t = \partial_t a$, $a_u = \partial_u a$, etc., the key components are:
$$G_{tt} = 3\frac{a_t^2}{a^2} + 3\frac{C_t^2 N^2}{C_u^2}\left(\frac{a_{uu}}{a} + \frac{a_u^2}{a^2}\right)$$
$$G_{tu} = \frac{3}{N a}\left(N_u a_t - N a_{tu}\right) = -\frac{3 N}{a}\,\frac{\partial}{\partial u}\!\left(\frac{a_t}{N}\right)$$
$$G_{uu} = \frac{3}{C_t^2 N^2}\left(\frac{a_{tt}}{a} + \frac{a_t^2}{a^2} - \frac{N_t a_t}{N a}\right) + \frac{3}{a^2}\left(a_u^2 + \frac{a N_u a_u}{N}\right)$$

- **4D FRW Limit ($a_u = 0, N = 1$):** $G_{tt} = 3(a_t/a)^2 = 3 H^2$, recovering the standard flat 4D Friedmann equation.
- **Zero Cross-Timeline Flux ($T_{tu} = 0 \implies G_{tu} = 0$):** Forces $\partial_u(a_t/N) = 0$; the expansion rate measured in local clock time $d\tau_u = N\,dt$ must be $u$-independent unless a cross-timeline flux $T_{tu} \neq 0$ is present.

## 3. Geodesic Equations
For an affine parameter $\lambda$, the nonzero Christoffel symbols yield:
- **Spatial ($i \in \{x,y,z\}$):** $\ddot{x}^i + 2\frac{a_t}{a}\dot{x}^i\dot{t} + 2\frac{a_u}{a}\dot{x}^i\dot{u} = 0 \implies a(t,u)^2 \dot{x}^i = \mathrm{const}$.
- **Global time ($t$):** $\ddot{t} + \frac{N_t}{N}\dot{t}^2 + 2\frac{N_u}{N}\dot{t}\dot{u} + \frac{a a_t}{C_t^2 N^2}|\dot{\mathbf{x}}|^2 = 0$.
- **Second time ($u$):** $\ddot{u} - \frac{C_t^2}{C_u^2} N N_u \dot{t}^2 + \frac{a a_u}{C_u^2}|\dot{\mathbf{x}}|^2 = 0$.

Even when $N_u = 0$, a spatially moving particle ($|\dot{\mathbf{x}}| \neq 0$) experiences a $u$-acceleration if $a_u \neq 0$.

## 4. 5D Stress-Energy Conservation ($\nabla_A T^A{}_B = 0$)
For a diagonal stress-energy tensor $T^A{}_B = \mathrm{diag}(p, p, p, -\rho, p_u)$ (with $T_{tu} = 0$):
- **$B = t$ (4D Continuity Equation):**
  $$\partial_t \rho + 3\frac{a_t}{a}(\rho + p) = 0$$
- **$B = u$ (Cross-Timeline Balance Equation):**
  $$\partial_u p_u + 3\frac{a_u}{a}(p_u - p) + \frac{N_u}{N}(\rho + p_u) = 0$$

Thus, 4D energy-momentum conservation along $t$ holds in each timeline when $T_{tu} = 0$, while $u$-variations in $N$ or $a$ are coupled to the $u$-stress $p_u$ and pressure $p$.
