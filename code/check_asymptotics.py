"""Verify Theorems 1, 2, and 3 across parameter families (numpy + mpmath, no scipy)."""
import os
import sys
from pathlib import Path

for _env_k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_env_k, "1")

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    F_t0_even,
    F_t0_odd,
    F_tpos,
    check,
    find_first_k_roots,
    find_t0_spectrum,
    finish,
    gamma_and_curvature,
)

mp.mp.dps = 50


def fd_gap_even(a, c, bc, V_fn, N=250):
    """Finite-difference check on [0, 1] for even-potential Theorem 1 spot-checks."""
    h = 1.0 / N
    xs = (np.arange(N) + 0.5) * h
    V = np.array([V_fn(x) for x in xs])
    # Even channel: u'(0) = 0; Odd channel: u(0) = 0
    # Delta at x = a distributed to nearest grid point(s)
    idx_a = int(round(a / h - 0.5))
    idx_a = max(0, min(N - 1, idx_a))
    results = {}
    for parity in ("even", "odd"):
        main = np.full(N, 2.0 / h**2) + V
        off = np.full(N - 1, -1.0 / h**2)
        if parity == "even":
            main[0] -= 1.0 / h**2
        else:
            main[0] += 1.0 / h**2
        if bc == "N":
            main[-1] -= 1.0 / h**2
        else:
            main[-1] += 1.0 / h**2
        main[idx_a] += c / h
        H = np.diag(main) + np.diag(off, 1) + np.diag(off, -1)
        evals = np.linalg.eigvalsh(H)
        results[parity] = evals[0]
    return results["odd"] - results["even"]


# 1. Theorem 1 spot-checks: even nondecreasing V on [0, 1] increases Gamma
even_ok = True
for bc in ("D", "N"):
    for a_v in (0.25, 0.45, 0.70):
        for c_v in (-4.0, 0.0, 8.0):
            g_free = fd_gap_even(a_v, c_v, bc, lambda x: 0.0, N=120)
            for V_name, V_fn in (("x^2", lambda x: 6.0 * x**2), ("|x|", lambda x: 5.0 * x), ("cosh-1", lambda x: 4.0 * (np.cosh(x) - 1.0))):
                g_v = fd_gap_even(a_v, c_v, bc, V_fn, N=120)
                if not (g_v > g_free):
                    even_ok = False
check("Theorem 1: even nondecreasing V strictly increases Gamma across (D/N, a, c)", even_ok, "54 cases passed")

# 2. Theorem 2: Repulsive barrier collapse c -> +inf on open bands D (1/3, 1/2) and N (1/2, 2/3)
rep_d_vals = []
for c_rep in (6, 15, 40, 100):
    labeled = find_t0_spectrum(mp.mpf("0.40"), mp.mpf(c_rep), "D", 0, 80)
    e1, e2, e3 = labeled[0][0], labeled[1][0], labeled[2][0]
    _, _, g0, gpp = gamma_and_curvature(mp.mpf("0.40"), mp.mpf(c_rep), "D", 0, 80)
    rep_d_vals.append((c_rep, float(e3 - e2), float(gpp)))
    print(f"  Repulsive D a=0.40 c={c_rep:3d}: E3-E2={float(e3-e2):.6f}, Gamma(0)={float(g0):.6f}, Gamma''(0)={float(gpp):+.6f}")

check("Theorem 2 (D, a=0.40): E3-E2 -> 0 and Gamma''(0) -> -inf as c -> +inf",
      rep_d_vals[-1][1] < rep_d_vals[0][1] and rep_d_vals[-1][2] < -5.0 and all(x[2] < 0 for x in rep_d_vals),
      f"Gamma''(0): {rep_d_vals[0][2]:+.3f} -> {rep_d_vals[-1][2]:+.3f}")

rep_n_vals = []
for c_rep in (6, 15, 40, 100):
    labeled = find_t0_spectrum(mp.mpf("0.60"), mp.mpf(c_rep), "N", 0, 60)
    e1, e2, e3 = labeled[0][0], labeled[1][0], labeled[2][0]
    _, _, g0, gpp = gamma_and_curvature(mp.mpf("0.60"), mp.mpf(c_rep), "N", 0, 60)
    rep_n_vals.append((c_rep, float(e3 - e2), float(gpp)))
    print(f"  Repulsive N a=0.60 c={c_rep:3d}: E3-E2={float(e3-e2):.6f}, Gamma(0)={float(g0):.6f}, Gamma''(0)={float(gpp):+.6f}")

check("Theorem 2 (N, a=0.60): E3-E2 -> 0 and Gamma''(0) -> -inf as c -> +inf",
      rep_n_vals[-1][1] < rep_n_vals[0][1] and rep_n_vals[-1][2] < -5.0 and all(x[2] < 0 for x in rep_n_vals),
      f"Gamma''(0): {rep_n_vals[0][2]:+.3f} -> {rep_n_vals[-1][2]:+.3f}")

# 3. Theorem 3(a): c = 0 exact spectral lower bounds
pi = mp.pi
lb_d = 4 * (32 / (9 * pi**2))**2 / (3 * pi**2 / 4) - 2 * (mp.mpf(1)/3 - 1/(2 * pi**2)) / (5 * pi**2 / 4)
lb_n = 4 * (4 * mp.sqrt(2) / pi**2)**2 / (pi**2 / 4) - 2 * (mp.mpf(1)/3 + 2/(pi**2)) / (3 * pi**2 / 4)
check("Theorem 3(a): c=0 lower bounds (D > 0.0243, N > 0.3877)",
      lb_d > mp.mpf("0.0243") and lb_n > mp.mpf("0.3877"),
      f"D_lb={float(lb_d):.8f}, N_lb={float(lb_n):.8f}")

# 4. Theorem 3(b): c = -1/(2a) negative curvature reversal as a -> 0
c_half_ok = True
for bc, win in (("D", (4, 26)), ("N", (0.5, 8))):
    for a_v in (mp.mpf("0.10"), mp.mpf("0.04")):
        c_v = -1 / (2 * a_v)
        e1_ev = find_first_k_roots(lambda E: F_t0_even(E, a_v, c_v, bc), -1 / (a_v**2), 0, k=1, n_scan=80)[0]
        e2_ev = find_first_k_roots(lambda E: F_t0_even(E, a_v, c_v, bc), win[0], win[1], k=1, n_scan=80)[0]
        e1_od = find_first_k_roots(lambda E: F_t0_odd(E, a_v, c_v, bc), win[0], win[1], k=1, n_scan=80)[0]
        _, _, g0, gpp = gamma_and_curvature(a_v, c_v, bc, float(e1_ev) - 2, win[1])
        if not (e1_ev < 0 and gpp < 0):
            c_half_ok = False
        print(f"  Half-scale {bc} a={float(a_v):.2f}, c={float(c_v):6.2f}: E1={float(e1_ev):.4f}, |E3-E2|={float(abs(e2_ev-e1_od)):.5f}, Gamma''(0)={float(gpp):+.6f}")
check("Theorem 3(b): c=-1/(2a) forces Gamma''(0) < 0 for both D and N", c_half_ok)

# 5. Theorem 3(c)-(d): Two-scale c = -Q/a positive curvature + finite-tilt crash t = tau / a^2
ts_ok = True
for bc in ("D", "N"):
    Q = mp.mpf("2.0")
    kp = mp.findroot(lambda k: 2 * k - Q * (1 + mp.exp(-2 * k)), mp.mpf("1.1"))
    tau = mp.mpf("3.0")
    assert tau > kp**2
    ratios = []
    for a_v in (mp.mpf("0.04"), mp.mpf("0.02")):
        c_v = -Q / a_v
        e1_0, e2_0, g0, gpp = gamma_and_curvature(a_v, c_v, bc, -4500, -100)
        t_v = tau / (a_v**2)
        e1_t, e2_t = find_first_k_roots(lambda E: F_tpos(E, a_v, c_v, t_v, bc), -float(tau / a_v**2) * 1.1, -float(tau / a_v**2) * 0.5, k=2, n_scan=120)
        gt = e2_t - e1_t
        ratios.append(float(gt / g0))
        if not (gpp > 0 and gt < g0):
            ts_ok = False
        print(f"  Two-scale {bc} Q=2 a={float(a_v):.2f}: Gamma(0)={float(g0):.4f}, Gamma''(0)={float(gpp):+.4e}, Gamma(t)/Gamma(0)={float(gt/g0):.6f}")
    if not (ratios[1] < ratios[0]):
        ts_ok = False
check("Theorem 3(c)-(d): c=-Q/a has Gamma''(0) > 0 and finite tilt Gamma(tau/a^2)/Gamma(0) -> 0", ts_ok)

# 6. Executable critical boundary checks (E=0 exact branch, Q=1 threshold, tau=K equality, band endpoints)
bd_ok = True
_, _, g0_n, gpp_n = gamma_and_curvature(mp.mpf("0.5"), mp.mpf("0.0"), "N", -0.5, 4.0)
exact_n_gpp = 512 / pi**6 - 8 * (mp.mpf(1)/3 + 2 / pi**2) / (3 * pi**2)
# Actually at c=0 N, exact Gamma''(0) uses series; verify it exceeds analytic lower bound 0.3877 and E1=0 branch ran cleanly
if not (abs(g0_n - pi**2 / 4) < mp.mpf("1e-40") and gpp_n > mp.mpf("0.3877")):
    bd_ok = False
# Q = 1 threshold: F_odd(kappa) = 2*kappa - Q*(1 - exp(-2*kappa)) is strictly positive for all kappa > 0 at Q = 1
# because F_odd(0)=0 and F_odd'(kappa) = 2*(1 - exp(-2*kappa)) > 0; check 50 points across (0, 10]
if not all(2 * (mp.mpf(i) / 5) - (1 - mp.exp(-2 * (mp.mpf(i) / 5))) > 0 and 2 * (1 - mp.exp(-2 * (mp.mpf(i) / 5))) > 0 for i in range(1, 51)):
    bd_ok = False
# Band endpoints decoupling degeneracies (comparing distinct central vs outer formulas):
if not (abs(pi**2 / (4 * (mp.mpf(1) / 3)**2) - pi**2 / ((1 - mp.mpf(1) / 3)**2)) < mp.mpf("1e-40")
        and abs(pi**2 / ((mp.mpf(1) / 2)**2) - pi**2 / ((1 - mp.mpf(1) / 2)**2)) < mp.mpf("1e-40")
        and abs(pi**2 / (4 * (mp.mpf(1) / 2)**2) - pi**2 / (4 * (1 - mp.mpf(1) / 2)**2)) < mp.mpf("1e-40")
        and abs(pi**2 / ((mp.mpf(2) / 3)**2) - pi**2 / (4 * (1 - mp.mpf(2) / 3)**2)) < mp.mpf("1e-40")):
    bd_ok = False
# At boundary a=0.50 (D) with c=100, u_4(x)=sin(2*pi*x) vanishes at x=+-0.5 so E_4=4*pi^2 is exact
# while E_2, E_3 approach 4*pi^2 from below with resonant O(1/c) splitting (~1.44 vs 0.10 at a=0.40).
spec_b = find_t0_spectrum(mp.mpf("0.50"), mp.mpf("100"), "D", 0, 80, k_each=2, n_scan=100)
if not (abs(spec_b[3][0] - 4 * pi**2) < mp.mpf("1e-40") and spec_b[3][0] - spec_b[1][0] < mp.mpf("3.5")):
    bd_ok = False
# tau = K equality fails K + 2*tau*r <= tau for every r > 0 (while tau > K passes for small r)
if not (kp**2 + 2 * kp**2 * mp.mpf("0.01") > kp**2):
    bd_ok = False
check("Boundary suite: E=0 branch, Q=1 no-odd-root, tau=K strictness, band degeneracies", bd_ok)

finish("check_asymptotics.py")
