# Particle Dynamics in TDTM

## 1. Quadratic Affine Lagrangian
Consider the candidate affine Lagrangian:
$$L = \frac{m}{2} g_{AB} \dot{X}^A \dot{X}^B = \frac{m}{2}\left(\dot{x}^2 + \dot{y}^2 + \dot{z}^2 - C_t^2 N(u,t)^2 \dot{t}^2 - C_u^2 \dot{u}^2\right)$$
with action $S = \int L\,d\lambda$.

## 2. Euler–Lagrange Equations
For $u$:
$$p_u = \frac{\partial L}{\partial \dot{u}} = -m C_u^2 \dot{u}$$
$$\frac{\partial L}{\partial u} = -m C_t^2 N N_u \dot{t}^2$$
$$\frac{dp_u}{d\lambda} = \frac{\partial L}{\partial u} \implies -m C_u^2 \ddot{u} = -m C_t^2 N N_u \dot{t}^2 \implies \ddot{u} - \frac{C_t^2}{C_u^2} N N_u \dot{t}^2 = 0$$

For $t$:
$$p_t = \frac{\partial L}{\partial \dot{t}} = -m C_t^2 N^2 \dot{t}$$
$$\frac{d p_t}{d\lambda} = -m C_t^2 \left(N^2 \ddot{t} + 2 N N_t \dot{t}^2 + 2 N N_u \dot{t}\dot{u}\right), \qquad \frac{\partial L}{\partial t} = -m C_t^2 N N_t \dot{t}^2$$
Setting $\frac{dp_t}{d\lambda} - \frac{\partial L}{\partial t} = 0$ and dividing by $-m C_t^2 N^2$ yields:
$$\ddot{t} + \frac{N_t}{N}\dot{t}^2 + 2\frac{N_u}{N}\dot{t}\dot{u} = 0$$

## 3. Conservation of $p_u$
When $N_u = 0$ (metric independent of $u$), $dp_u/d\lambda = 0$, so $p_u$ is conserved by $u$-translation symmetry. This conservation law is purely kinematical and does not by itself establish a physical mechanism for controlled timeline travel.

## 4. Square-Root Action Caveat
The reparameterization-invariant action $S_{\mathrm{particle}} = -mc \int \sqrt{-g_{AB}\dot{X}^A\dot{X}^B}\,d\lambda$ requires $g_{AB}\dot{X}^A\dot{X}^B < 0$, which in signature $(+,+,+,-,-)$ mixes $dt$ and $du$ symmetrically. Its physical interpretation and relation to $dt/d\lambda > 0$ remain unresolved.
