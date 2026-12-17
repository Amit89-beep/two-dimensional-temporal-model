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

    G = sp.simplify(Ric - sp.Rational(1, 2) * R_scalar * g)
    assert G[3, 3] == 0
    assert G[4, 4] == 0
    for i in range(3):
        assert G[i, i] == -sp.diff(N, u, 2) / (C_u**2 * N)

    print("[PASS] Metric, Christoffel symbols, Ricci tensor, Ricci scalar, and 5D Einstein tensor.")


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


def verify_phase2_stabilization():
    k, q, C_t, C_u, N, mu, ell = sp.symbols(
        "k q C_t C_u N mu ell", positive=True, real=True
    )
    f = mu**2 - q**2 / C_u**2 + ell**2 * q**4
    q_crit = sp.solve(sp.diff(f, q), q)[0]
    assert q_crit == sp.sqrt(2) / (2 * C_u * ell)
    f_min = sp.simplify(f.subs(q, q_crit))
    assert f_min == mu**2 - 1 / (4 * C_u**4 * ell**2)

    n, L_u = sp.symbols("n L_u", positive=True, real=True)
    q_n = n * sp.pi / L_u
    interval_shift = sp.factor(-q_n**2 / C_u**2 + ell**2 * q_n**4)
    expected_shift = (
        sp.pi**2 * n**2 * (sp.pi * C_u * ell * n - L_u) * (sp.pi * C_u * ell * n + L_u)
    ) / (C_u**2 * L_u**4)
    assert sp.simplify(interval_shift - expected_shift) == 0

    print("[PASS] Phase 2 Lifshitz-type u-stabilization and finite-interval massless bound.")


def verify_cosmological_extension():
    x, y, z, t, u = sp.symbols("x y z t u", real=True)
    C_t, C_u = sp.symbols("C_t C_u", positive=True, real=True)
    a = sp.Function("a")(t, u)
    N = sp.Function("N")(t, u)
    rho = sp.Function("rho")(t, u)
    p = sp.Function("p")(t, u)
    p_u = sp.Function("p_u")(t, u)
    coords = [x, y, z, t, u]

    g = sp.diag(a**2, a**2, a**2, -(C_t**2) * N**2, -(C_u**2))
    g_inv = g.inv()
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
    G = sp.simplify(Ric - sp.Rational(1, 2) * R_scalar * g)

    expected_G_tu = 3 * (
        -N * sp.diff(a, t, u) + sp.diff(N, u) * sp.diff(a, t)
    ) / (N * a)
    assert sp.simplify(G[3, 4] - expected_G_tu) == 0

    T_mixed = sp.diag(p, p, p, -rho, p_u)
    T_up = sp.simplify(T_mixed * g_inv)
    sqrt_g = C_t * C_u * N * a**3

    cons_t = sp.simplify(
        sum(sp.diff(sqrt_g * T_mixed[A, 3], coords[A]) for A in range(dim)) / sqrt_g
        - sp.Rational(1, 2)
        * sum(
            sp.diff(g[A, C], t) * T_up[A, C] for A in range(dim) for C in range(dim)
        )
    )
    expected_cons_t = -(sp.diff(rho, t) + 3 * (sp.diff(a, t) / a) * (rho + p))
    assert sp.simplify(cons_t - expected_cons_t) == 0

    print("[PASS] Phase 2 cosmological Einstein tensor and 5D conservation law.")


def verify_causality_foliation():
    x, y, z, t, u = sp.symbols("x y z t u", real=True)
    C_t, C_u = sp.symbols("C_t C_u", positive=True, real=True)
    a = sp.Function("a")(t, u)
    N = sp.Function("N")(t, u)
    coords = [x, y, z, t, u]

    g = sp.diag(a**2, a**2, a**2, -(C_t**2) * N**2, -(C_u**2))
    g_inv = g.inv()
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

    U_down = [sp.Integer(0), sp.Integer(0), sp.Integer(0), -C_t * N, sp.Integer(0)]
    norm = sp.simplify(
        sum(g_inv[A, B] * U_down[A] * U_down[B] for A in range(dim) for B in range(dim))
    )
    assert norm == -1

    nabla_U_sym = sp.zeros(dim, dim)
    for A in range(dim):
        for B in range(dim):
            val = sp.Rational(1, 2) * (
                sp.diff(U_down[A], coords[B])
                + sp.diff(U_down[B], coords[A])
                - 2 * sum(Gamma[C][A][B] * U_down[C] for C in range(dim))
            )
            nabla_U_sym[A, B] = sp.simplify(val)

    assert nabla_U_sym[0, 0] == a * sp.diff(a, t) / (C_t * N)
    assert nabla_U_sym[3, 4] == C_t * sp.diff(N, u) / 2
    assert nabla_U_sym[3, 3] == 0
    assert nabla_U_sym[4, 4] == 0

    print("[PASS] Phase 2 covariant foliation vector U_A and causality checks.")


def verify_varying_constants_coupling():
    lam = sp.Symbol("lambda", real=True)
    x = sp.Function("x")(lam)
    y = sp.Function("y")(lam)
    z = sp.Function("z")(lam)
    t = sp.Function("t")(lam)
    u = sp.Function("u")(lam)
    C_t, C_u = sp.symbols("C_t C_u", positive=True, real=True)
    a = sp.Function("a")(t, u)
    N = sp.Function("N")(t, u)
    Phi = sp.Function("Phi")(u)
    m = sp.Function("m")(Phi)

    L = sp.Rational(1, 2) * (
        a**2
        * (sp.diff(x, lam) ** 2 + sp.diff(y, lam) ** 2 + sp.diff(z, lam) ** 2)
        - C_t**2 * N**2 * sp.diff(t, lam) ** 2
        - C_u**2 * sp.diff(u, lam) ** 2
        - m**2
    )
    p_u = sp.diff(L, sp.diff(u, lam))
    el_u = sp.simplify((sp.diff(p_u, lam) - sp.diff(L, u)) / (-(C_u**2)))
    expected = (
        sp.diff(u, lam, 2)
        - (C_t**2 / C_u**2) * N * sp.diff(N, u) * sp.diff(t, lam) ** 2
        + (a * sp.diff(a, u) / C_u**2)
        * (sp.diff(x, lam) ** 2 + sp.diff(y, lam) ** 2 + sp.diff(z, lam) ** 2)
        - (m * sp.diff(m, Phi) * sp.diff(Phi, u)) / C_u**2
    )
    assert sp.simplify(el_u - expected) == 0

    print("[PASS] Phase 2 coupled scalar-particle u-transition equation.")


def verify_eft_and_scaling():
    d_eff = sp.Rational(1, 1) + sp.Rational(3, 1) + sp.Rational(1, 2)
    dim_phi = (d_eff - 2) / 2
    dim_lam = d_eff - 4 * dim_phi
    assert d_eff == sp.Rational(9, 2)
    assert dim_phi == sp.Rational(5, 4)
    assert dim_lam == sp.Rational(-1, 2)

    print("[PASS] Phase 2 Lifshitz EFT scaling dimensions (d_eff=9/2, [lambda]=-1/2).")


if __name__ == "__main__":
    verify_geometry_and_curvature()
    verify_particle_dynamics()
    verify_scalar_dispersion()
    verify_phase2_stabilization()
    verify_cosmological_extension()
    verify_causality_foliation()
    verify_varying_constants_coupling()
    verify_eft_and_scaling()
