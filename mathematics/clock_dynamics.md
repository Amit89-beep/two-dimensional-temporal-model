# Physical Clock Dynamics During $u$-Transit (OP8)

## 1. The Clock-Preservation Contradiction
In earlier drafts of TDTM, it was provisionally suggested that a traveller retains the departure timeline's clock rate during transit across $u$ and adopts the destination rate upon arrival. However, Postulate P6 assumes that matter gradually transforms according to local physical laws ($c(u), G(u), \alpha_i(u)$). Because any physical clock is constructed from matter, it cannot generally remain immune to changing local laws.

## 2. Adiabatic Oscillator Model
Model a physical clock (e.g., an atomic transition or a light clock whose mirror separation scales with the Bohr radius $a_0(u) = \hbar/(m_e(u)c(u)\alpha(u))$) as an oscillator with $u$-dependent internal frequency $\omega_{\mathrm{int}}(u)$:
- Atomic transition: $\omega_{\mathrm{int}}(u) \propto \frac{m_e(u) c(u)^2 \alpha(u)^2}{\hbar}$
- Matter-rod light clock: $\omega_{\mathrm{int}}(u) \propto \frac{c(u)}{a_0(u)} \propto m_e(u) c(u)^2 \alpha(u)$

Along a spatially stationary worldline ($dx = dy = dz = 0$) moving along $u(t)$ with $dt/d\lambda > 0$, the provisional geometric interval is:
$$d\tau_{\mathrm{geom}} = \sqrt{N(u,t)^2 + \left(\frac{C_u}{C_t}\right)^2 \left(\frac{du}{dt}\right)^2}\,dt$$

The clock oscillator satisfies $\ddot{q} + \omega_{\mathrm{int}}(u(\tau_{\mathrm{geom}}))^2 q = 0$. In the WKB / adiabatic limit ($|\dot{\omega}_{\mathrm{int}}/\omega_{\mathrm{int}}| \ll \omega_{\mathrm{int}}$), with $q = A \cos\theta$ and $d\theta/d\tau_{\mathrm{geom}} = \omega_{\mathrm{int}}$:
- The adiabatic invariant is $A^2 \omega_{\mathrm{int}} = \mathrm{const}$ ($E/\omega_{\mathrm{int}} = \mathrm{const}$).
- The effective clock rate relative to global time $t$ (calibrated against a reference timeline $u_{\mathrm{ref}}$) is:
$$\frac{d\tau_{\mathrm{clock}}}{dt} = \left(\frac{\omega_{\mathrm{int}}(u(t))}{\omega_{\mathrm{int}}(u_{\mathrm{ref}})}\right)\sqrt{N(u(t),t)^2 + \left(\frac{C_u}{C_t}\right)^2 \left(\frac{du}{dt}\right)^2}$$

## 3. Limiting Cases and Limitations
- **At departure ($u = u_1, \dot{u} = 0$):** $\frac{d\tau_{\mathrm{clock}}}{dt} = \frac{\omega_{\mathrm{int}}(u_1)}{\omega_{\mathrm{int}}(u_{\mathrm{ref}})} N(u_1,t)$.
- **During slow transit:** The clock rate continuously interpolates via $\omega_{\mathrm{int}}(u(t))$ and includes the geometric $\dot{u}$ factor.
- **At arrival ($u = u_2, \dot{u} = 0$):** Smoothly settles to $\frac{\omega_{\mathrm{int}}(u_2)}{\omega_{\mathrm{int}}(u_{\mathrm{ref}})} N(u_2,t)$.
- **Fast (non-adiabatic) transit:** When $|\dot{\omega}_{\mathrm{int}}/\omega_{\mathrm{int}}| \gtrsim \omega_{\mathrm{int}}$, the adiabatic invariant breaks down and the oscillator is parametrically excited or disrupted.
- **Remaining gap:** This derivation still relies on the provisional geometric interval $d\tau_{\mathrm{geom}}$ in $(+,+,+,-,-)$ and requires a coupled field-theoretic origin for $m_e(u), c(u), \alpha(u)$.
