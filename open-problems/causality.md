# Open Problem: Causality

## Why It Matters
In a $(+,+,+,-,-)$ manifold, there are two timelike directions ($t$ and $u$). Without a well-defined causal order, closed or ambiguous causal loops can arise, especially if entities move between timelines ($du/d\lambda \neq 0$) or encounter earlier local clock readings $\tau_u$.

## What Is Established
- Standard Lorentzian lightcones (Hawking & Ellis 1973) generalize to a $(3,2)$ null cone where timelike directions form a path-connected 2D plane.
- **Covariant foliation (Phase 2):** Introducing a hypersurface-orthogonal unit timelike vector $U_A = -\partial_A T / \sqrt{-g^{BC}\partial_B T \partial_C T}$ turns $\dot{t} > 0$ into the coordinate-independent condition $E_U \equiv -g_{AB} U^A \dot{X}^B > 0$ and forbids closed causal loops via $\dot{T} > 0$ (see [mathematics/causality_foliation.md](../mathematics/causality_foliation.md)).

## What Remains Unknown
- How to couple $U^A$ to the particle and field actions so that $E_U > 0$ is preserved dynamically even when $|\dot{\mathbf{x}}| \neq 0$ and $C_u^2 \dot{u}^2$ is large.
- How multiple versions of an entity in different timelines can interact without logical contradictions.

## Required Work & Success Criteria
- **Work needed:** Global causal structure analysis on $(3,2)$ manifolds; investigation of covariant foliation conditions.
- **Success:** A coordinate-independent causal ordering that prevents paradoxes while permitting $du/d\lambda \neq 0$.
