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
