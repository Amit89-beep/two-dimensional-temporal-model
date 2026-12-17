# Five-Dimensional Geometry in TDTM

## 1. Coordinate System
TDTM models a five-dimensional manifold $\mathcal{M}_5$ with coordinates:
$$X^A = (x, y, z, t, u), \qquad A \in \{1,2,3,4,5\}$$
- $[x] = [y] = [z] = L$ (length)
- $[t] = T$ (global mathematical temporal reference)
- $[u] = U$ (second physical temporal coordinate; may carry time dimension $T$ or its own temporal unit)

## 2. Candidate Metrics
### Flat Metric Ansatz
$$d\Sigma^2 = dx^2 + dy^2 + dz^2 - C_t^2\,dt^2 - C_u^2\,du^2$$
with signature $(+,+,+,-,-)$, where $[C_t] = L/T$ and $[C_u] = L/U$ are constant metric conversion scales. Note that $C_t$ and $C_u$ are **not** the hypothesized $u$-dependent local speed of light $c(u)$.

### Lapse-Modified Metric Ansatz
$$d\Sigma^2 = dx^2 + dy^2 + dz^2 - C_t^2 N(u,t)^2\,dt^2 - C_u^2\,du^2$$
where $N(u,t) > 0$ is dimensionless and encodes the local clock rate $d\tau_u = N(u,t)\,dt$.

## 3. Metric Tensor, Inverse, and Determinant
In matrix form:
$$g_{AB} = \mathrm{diag}\!\left(1,\; 1,\; 1,\; -C_t^2 N(u,t)^2,\; -C_u^2\right)$$
$$g^{AB} = \mathrm{diag}\!\left(1,\; 1,\; 1,\; -\frac{1}{C_t^2 N(u,t)^2},\; -\frac{1}{C_u^2}\right)$$
Because there are two negative eigenvalues, the determinant is **positive**:
$$g \equiv \det(g_{AB}) = +C_t^2 C_u^2 N(u,t)^2 > 0$$
Thus the invariant volume element is $\sqrt{|g|} = \sqrt{g} = C_t C_u N(u,t)$.

## 4. Curvature, Einstein Tensor, and Coordinate Artifacts
For the lapse-modified ansatz, the nonzero Ricci tensor components and Ricci scalar are:
$$R_{tt} = -\frac{C_t^2}{C_u^2} N N_{uu}, \qquad R_{uu} = -\frac{N_{uu}}{N}, \qquad R = \frac{2 N_{uu}}{C_u^2 N}$$
- If $N = N(t)$ only ($N_u = 0$), then $R_{AB} = 0$ and $N(t)\,dt$ is merely a coordinate reparameterization of $t$.
- Genuine Ricci curvature in this diagonal ansatz requires $N_{uu} \neq 0$.

The corresponding 5D Einstein tensor $G_{AB} = R_{AB} - \frac{1}{2} R g_{AB}$ has:
$$G_{tt} = 0, \qquad G_{uu} = 0, \qquad G_{xx} = G_{yy} = G_{zz} = -\frac{N_{uu}}{C_u^2 N}$$
- In 5D vacuum ($G_{AB} = 0$), this forces $N_{uu} = 0$ (Ricci-flat).
- Because $G_{tt} \equiv 0$, this simplified constant-space metric cannot support ordinary matter/energy density ($T_{tt} > 0$) in 5D General Relativity; realistic matter-coupled solutions require non-constant spatial or $u$-metric components (e.g., $a(t,u)$).

## 5. Open Geometric Questions
- Whether $N(u,t)$ represents a genuine dynamical degree of freedom.
- Whether off-diagonal cross terms $g_{tu}$ are required by 5D Einstein field equations.
- How causal intervals and proper time are defined when $du \neq 0$ in signature $(+,+,+,-,-)$.
