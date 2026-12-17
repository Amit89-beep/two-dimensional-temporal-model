"""
Executable reproducibility script for the TDTM v0.3.8 finite-interval
gauge-localization eigenvalue problem:

    L_4 psi = -1/(C_u^2 Z) (Z psi')' - (ell^2 / Z) (Z psi'')'' = -m_4^2 psi

on u in [-L_u/2, L_u/2] with Z(u) = exp(-u^2 / sigma^2) and Neumann-type BCs:
    psi'(+-L_u/2) = 0,   (Z psi'')'(+-L_u/2) = 0.

Provides two independent discretizations:
1. Quintic B-spline Galerkin (k=5, C^4-smooth) with SVD enforcement of psi'(+-L_u/2)=0.
2. Cosine-Galerkin Ritz basis cos(n*pi*(u + L_u/2)/L_u) (no eigenfunction assumption).

Tested environment: Python 3.14.7, NumPy 2.5.3, SciPy 1.18.1.
Run command:
    python simulations/gauge_spectrum_audit.py
"""

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss


def solve_bspline(L, sigma=2.0, C_u=1.0, ell=1.0, N_basis=24, n_quad=10):
    a, b = -L / 2.0, L / 2.0
    k = 5
    t_int = np.linspace(a, b, N_basis - k + 1)
    knots = np.concatenate([np.repeat(a, k), t_int, np.repeat(b, k)])

    pts_1, wts_1 = leggauss(n_quad)
    u = np.concatenate(
        [
            0.5 * (t_int[j + 1] - t_int[j]) * pts_1 + 0.5 * (t_int[j] + t_int[j + 1])
            for j in range(len(t_int) - 1)
        ]
    )
    w = np.concatenate(
        [0.5 * (t_int[j + 1] - t_int[j]) * wts_1 for j in range(len(t_int) - 1)]
    )

    Z = np.exp(-(u**2) / sigma**2)
    V = np.zeros((len(u), N_basis))
    V1 = np.zeros((len(u), N_basis))
    V2 = np.zeros((len(u), N_basis))
    C_bc = np.zeros((2, N_basis))

    for i in range(N_basis):
        c = np.zeros(N_basis)
        c[i] = 1.0
        sp_b = BSpline(knots, c, k)
        V[:, i] = sp_b(u)
        V1[:, i] = sp_b.derivative(1)(u)
        V2[:, i] = sp_b.derivative(2)(u)
        C_bc[0, i] = sp_b.derivative(1)(a)
        C_bc[1, i] = sp_b.derivative(1)(b)

    _, _, Vt = np.linalg.svd(C_bc, full_matrices=True)
    P = Vt[2:].T
    Vp, V1p, V2p = V @ P, V1 @ P, V2 @ P

    M = (Vp.T * (w * Z)) @ Vp
    K = (V2p.T * (w * Z * ell**2)) @ V2p - (V1p.T * (w * Z / C_u**2)) @ V1p
    vals, _ = eigh(K, M)
    return vals[:5], np.linalg.cond(M), np.linalg.cond(K)


def solve_cosine_galerkin(L, sigma=2.0, C_u=1.0, ell=1.0, N_basis=24, n_quad=800):
    a, b = -L / 2.0, L / 2.0
    pts, wts = leggauss(n_quad)
    u = 0.5 * (b - a) * pts + 0.5 * (a + b)
    w = 0.5 * (b - a) * wts
    Z = np.exp(-(u**2) / sigma**2)

    ns = np.arange(N_basis)
    k_n = ns * np.pi / L
    arg = np.outer(u - a, k_n)
    V = np.cos(arg)
    V1 = -np.sin(arg) * k_n[None, :]
    V2 = -np.cos(arg) * (k_n[None, :] ** 2)

    M = (V.T * (w * Z)) @ V
    K = (V2.T * (w * Z * ell**2)) @ V2 - (V1.T * (w * Z / C_u**2)) @ V1
    vals, _ = eigh(K, M)
    return vals[:5], np.linalg.cond(M), np.linalg.cond(K)


def first_nonzero(vals):
    return vals[0] if vals[0] < -1e-7 else vals[1]


if __name__ == "__main__":
    print("=== 1. Convergence at L=2.0 (C_u=1, ell=1, sigma=2) ===")
    for Nb in [12, 24, 48, 96, 192]:
        vb, cm_b, ck_b = solve_bspline(2.0, N_basis=Nb)
        vc, cm_c, ck_c = solve_cosine_galerkin(2.0, N_basis=Nb)
        print(
            f"N={Nb:3d} | B-spline={np.round(vb[:4], 9)} (condM={cm_b:.2e}, condK={ck_b:.2e}) "
            f"| Cosine={np.round(vc[:4], 9)} (condM={cm_c:.2e}, condK={ck_c:.2e})"
        )

    print("\n=== 2. L_crit Convergence (C_u=1, ell=1, sigma=2) ===")
    for Nb in [12, 24, 48, 96, 192]:
        lcb = brentq(
            lambda L: first_nonzero(solve_bspline(L, N_basis=Nb)[0]),
            2.5,
            3.0,
            xtol=1e-12,
        )
        lcc = brentq(
            lambda L: first_nonzero(solve_cosine_galerkin(L, N_basis=Nb)[0]),
            2.5,
            3.0,
            xtol=1e-12,
        )
        print(f"N={Nb:3d} | B-spline L_crit={lcb:.10f} | Cosine L_crit={lcc:.10f}")

    print("\n=== 3. Scaling Collapse Sensitivity Check (N=24 vs N=48, n_quad=400 vs 800) ===")
    for sigma_ratio in [0.5, 1.0, 2.0, 4.0]:
        for C_u, ell in [(1.0, 1.0), (2.0, 0.5)]:
            scale = C_u * ell
            lc_24 = brentq(
                lambda L: first_nonzero(
                    solve_cosine_galerkin(
                        L, sigma=sigma_ratio * scale, C_u=C_u, ell=ell, N_basis=24, n_quad=400
                    )[0]
                ),
                0.5 * scale,
                1.1 * np.pi * scale,
                xtol=1e-11,
            )
            lc_48 = brentq(
                lambda L: first_nonzero(
                    solve_cosine_galerkin(
                        L, sigma=sigma_ratio * scale, C_u=C_u, ell=ell, N_basis=48, n_quad=800
                    )[0]
                ),
                0.5 * scale,
                1.1 * np.pi * scale,
                xtol=1e-11,
            )
            print(
                f"sigma/(C_u*ell)={sigma_ratio:3.1f}, C_u={C_u:3.1f}, ell={ell:3.1f} -> "
                f"N=24: {lc_24/scale:.8f}, N=48: {lc_48/scale:.8f}"
            )
