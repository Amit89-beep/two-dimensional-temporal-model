"""
Symbolic verification of the Two-Dimensional Temporal Model (TDTM)
preliminary mathematical framework using SymPy.

Checks performed:
1. Metric tensor, inverse, and determinant for signature (+,+,+,-,-).
2. Christoffel symbols Gamma^A_{BC}.
3. Ricci tensor R_{BC} and Ricci scalar R.
4. Euler-Lagrange equations for the quadratic affine Lagrangian.
5. Unconstrained scalar-field d'Alembertian and Fourier dispersion relation.

Note: Symbolic computation is a consistency check on algebraic derivations,
not a physical proof of the framework.
"""

import sympy as sp


def verify_geometry_and_curvature():
    x, y, z, t, u = sp.symbols("x y z t u", real=True)
    C_t, C_u = sp.symbols("C_t C_u", positive=True, real=True)
    N = sp.Function("N")(u, t)
    coords = [x, y, z, t, u]

    g = sp.diag(1, 1, 1, -C_t**2 * N**2, -C_u**2)
    g_inv = g.inv()
    det_g = sp.simplify(g.det())

    assert det_g == C_t**2 * C_u**2 * N**2, f"Unexpected det(g): {det_g}"

    dim = 5
    Gamma = [
        [[sp.Integer(0) for _ in range(dim)] for _ in range(dim)] for _ in range(dim)
    ]
    for A in range(dim):
        for B in range(dim):
            for C in range(dim):
                val = sum(
                    sp.Rational(1, 2)
                    * g_inv[A, D]
                    * (
                        sp.diff(g[C, D], coords[B])
                        + sp.diff(g[B, D], coords[C])
                        - sp.diff(g[B, C], coords[D])
                    )
                    for D in range(dim)
                )
                Gamma[A][B][C] = sp.simplify(val)

    assert Gamma[3][3][3] == sp.diff(N, t) / N
    assert Gamma[3][3][4] == sp.diff(N, u) / N
    assert Gamma[3][4][3] == sp.diff(N, u) / N
    assert Gamma[4][3][3] == -(C_t**2) * N * sp.diff(N, u) / C_u**2

    Ric = sp.zeros(dim, dim)
    for B in range(dim):
        for C in range(dim):
            val = sp.Integer(0)
            for A in range(dim):
                val += sp.diff(Gamma[A][B][C], coords[A]) - sp.diff(
                    Gamma[A][B][A], coords[C]
                )
                for D in range(dim):
                    val += (
                        Gamma[A][A][D] * Gamma[D][B][C]
                        - Gamma[A][C][D] * Gamma[D][B][A]
                    )
            Ric[B, C] = sp.simplify(val)

    R_scalar = sp.simplify(
        sum(g_inv[B, C] * Ric[B, C] for B in range(dim) for C in range(dim))
    )

    assert Ric[3, 3] == -(C_t**2) * N * sp.diff(N, u, 2) / C_u**2
    assert Ric[4, 4] == -sp.diff(N, u, 2) / N
    assert R_scalar == 2 * sp.diff(N, u, 2) / (C_u**2 * N)

    print("[PASS] Metric, Christoffel symbols, Ricci tensor, and Ricci scalar.")


def verify_particle_dynamics():
    lam = sp.Symbol("lambda", real=True)
    x = sp.Function("x")(lam)
    y = sp.Function("y")(lam)
    z = sp.Function("z")(lam)
    t = sp.Function("t")(lam)
    u = sp.Function("u")(lam)
    C_t, C_u, m = sp.symbols("C_t C_u m", positive=True, real=True)
    N = sp.Function("N")(u, t)

    L = (
        sp.Rational(1, 2)
        * m
        * (
            sp.diff(x, lam) ** 2
            + sp.diff(y, lam) ** 2
            + sp.diff(z, lam) ** 2
            - C_t**2 * N**2 * sp.diff(t, lam) ** 2
            - C_u**2 * sp.diff(u, lam) ** 2
        )
    )

    p_u = sp.diff(L, sp.diff(u, lam))
    assert p_u == -m * C_u**2 * sp.diff(u, lam)

    el_u = sp.simplify(sp.diff(p_u, lam) - sp.diff(L, u))
    expected_el_u = m * (
        C_t**2 * N * sp.diff(N, u) * sp.diff(t, lam) ** 2 - C_u**2 * sp.diff(u, lam, 2)
    )
    assert sp.simplify(el_u - expected_el_u) == 0

    p_t = sp.diff(L, sp.diff(t, lam))
    el_t = sp.simplify((sp.diff(p_t, lam) - sp.diff(L, t)) / (-m * C_t**2 * N**2))
    expected_el_t = (
        sp.diff(t, lam, 2)
        + (sp.diff(N, t) / N) * sp.diff(t, lam) ** 2
        + 2 * (sp.diff(N, u) / N) * sp.diff(t, lam) * sp.diff(u, lam)
    )
    assert sp.simplify(el_t - expected_el_t) == 0

    print("[PASS] Euler-Lagrange equations and conjugate momentum p_u.")


def verify_scalar_dispersion():
    x, y, z, t, u = sp.symbols("x y z t u", real=True)
    kx, ky, kz, omega, q, C_t, C_u, N = sp.symbols(
        "k_x k_y k_z omega q C_t C_u N", real=True, positive=True
    )
    phi = sp.exp(sp.I * (kx * x + ky * y + kz * z - omega * t + q * u))
    box5 = (
        sp.diff(phi, x, 2)
        + sp.diff(phi, y, 2)
        + sp.diff(phi, z, 2)
        - sp.diff(phi, t, 2) / (C_t**2 * N**2)
        - sp.diff(phi, u, 2) / C_u**2
    )
    disp = sp.simplify(box5 / phi)
    expected = -(kx**2 + ky**2 + kz**2) + omega**2 / (C_t**2 * N**2) + q**2 / C_u**2
    assert sp.simplify(disp - expected) == 0

    print("[PASS] Scalar-field wave equation and dispersion relation.")


if __name__ == "__main__":
    verify_geometry_and_curvature()
    verify_particle_dynamics()
    verify_scalar_dispersion()
