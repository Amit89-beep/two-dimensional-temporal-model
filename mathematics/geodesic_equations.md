# Geodesic Equations in TDTM

## 1. Christoffel Symbols
For $g_{AB} = \mathrm{diag}(1, 1, 1, -C_t^2 N(u,t)^2, -C_u^2)$ with constant $C_t, C_u > 0$ and $N(u,t) > 0$, the Levi-Civita connection is:
$$\Gamma^A_{BC} = \frac{1}{2} g^{AD}\left(\partial_B g_{CD} + \partial_C g_{BD} - \partial_D g_{BC}\right)$$

The only non-constant metric component is $g_{tt} = -C_t^2 N(u,t)^2$, with derivatives:
$$\partial_t g_{tt} = -2 C_t^2 N N_t, \qquad \partial_u g_{tt} = -2 C_t^2 N N_u$$

Evaluating each nonzero component:
1. $\Gamma^t_{tt} = \frac{1}{2} g^{tt} \partial_t g_{tt} = \frac{1}{2}\left(-\frac{1}{C_t^2 N^2}\right)(-2 C_t^2 N N_t) = \frac{N_t}{N}$
2. $\Gamma^t_{tu} = \Gamma^t_{ut} = \frac{1}{2} g^{tt} \partial_u g_{tt} = \frac{1}{2}\left(-\frac{1}{C_t^2 N^2}\right)(-2 C_t^2 N N_u) = \frac{N_u}{N}$
3. $\Gamma^u_{tt} = -\frac{1}{2} g^{uu} \partial_u g_{tt} = -\frac{1}{2}\left(-\frac{1}{C_u^2}\right)(-2 C_t^2 N N_u) = -\frac{C_t^2}{C_u^2} N N_u$

All other $\Gamma^A_{BC}$ vanish identically. Independently verified with SymPy 1.14.0.

## 2. Geodesic Equations
With overdots denoting $d/d\lambda$ for an affine parameter $\lambda$:
$$\ddot{x} = 0, \qquad \ddot{y} = 0, \qquad \ddot{z} = 0$$
$$\ddot{t} + \frac{N_t}{N}\dot{t}^2 + 2\frac{N_u}{N}\dot{t}\dot{u} = 0$$
$$\ddot{u} - \frac{C_t^2}{C_u^2} N N_u \dot{t}^2 = 0$$

## 3. Dimensional Check
- $[\ddot{t}] = T/[\lambda]^2$, $[\frac{N_t}{N}\dot{t}^2] = T^{-1}(T/[\lambda])^2 = T/[\lambda]^2$, $[\frac{N_u}{N}\dot{t}\dot{u}] = U^{-1}(T/[\lambda])(U/[\lambda]) = T/[\lambda]^2$. Consistent.
- $[\ddot{u}] = U/[\lambda]^2$, $[\frac{C_t^2}{C_u^2} N N_u \dot{t}^2] = \frac{L^2/T^2}{L^2/U^2} U^{-1} (T/[\lambda])^2 = U/[\lambda]^2$. Consistent.
