"""50-digit Airy transfer-matrix verification of all 5 witnesses (numpy + mpmath, no scipy)."""
import sys
from pathlib import Path
import mpmath as mp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import F_t0, F_tpos, check, find_first_k_roots, finish, gamma_and_curvature

mp.mp.dps = 50

WITNESSES = [
    ("D", mp.mpf("0.50"), mp.mpf("6.0"), mp.mpf("20.0"), (0, 25), (-40, 25), "negative_curv"),
    ("N", mp.mpf("0.65"), mp.mpf("6.0"), mp.mpf("4.0"), (-2, 12), (-15, 12), "negative_curv"),
    ("D", mp.mpf("0.15"), mp.mpf("-10.0"), mp.mpf("100.0"), (-60, 5), (-140, -10), "positive_curv_finite_loss"),
    ("N", mp.mpf("0.15"), mp.mpf("-11.5"), mp.mpf("70.0"), (-65, 5), (-120, -10), "positive_curv_finite_loss"),
    ("D", mp.mpf("0.02"), mp.mpf("-100.0"), mp.mpf("7500.0"), (-4500, -500), (-7600, -5000), "two_scale_crash"),
]

for bc, a_w, c_w, t_w, w0, wt, kind in WITNESSES:
    e1_0, e2_0, g0, gpp = gamma_and_curvature(a_w, c_w, bc, w0[0], w0[1])
    # Cross-check Gamma''(0) with finite-tilt Airy shooting (choose dt_chk so Airy argument stays modest)
    dt_chk = mp.mpf("10.0") if e1_0 < -500 else mp.mpf("0.05")
    e1_dt = find_first_k_roots(lambda E: F_tpos(E, a_w, c_w, dt_chk, bc), e1_0 - mp.mpf("0.5"), e1_0 + mp.mpf("0.5"), k=1, n_scan=40)[0]
    e2_dt = find_first_k_roots(lambda E: F_tpos(E, a_w, c_w, dt_chk, bc), e2_0 - mp.mpf("0.5"), e2_0 + mp.mpf("0.5"), k=1, n_scan=40)[0]
    gpp_fd = 2 * ((e2_dt - e1_dt) - g0) / (dt_chk ** 2)
    rel_diff = abs(gpp - gpp_fd) / max(abs(gpp), mp.mpf("1e-30"))

    e1_t, e2_t = find_first_k_roots(lambda E: F_tpos(E, a_w, c_w, t_w, bc), wt[0], wt[1], k=2, n_scan=120)
    gt = e2_t - e1_t

    sign_ok = (gpp < 0) if kind == "negative_curv" else (gpp > 0)
    drop_ok = gt < g0
    stable_ok = rel_diff < mp.mpf("1e-3")

    print(
        f"  Witness ({bc}, a={float(a_w):.2f}, c={float(c_w):6.1f}, t={float(t_w):6.1f}): "
        f"Gamma(0)={mp.nstr(g0, 12)}, Gamma''(0)={mp.nstr(gpp, 10)}, "
        f"Gamma(t)={mp.nstr(gt, 12)}, ratio={float(gt/g0):.6f}, rel_dt_diff={mp.nstr(rel_diff, 3)}"
    )
    check(f"Witness ({bc}, {float(a_w):.2f}, {float(c_w):.1f})", sign_ok and drop_ok and stable_ok,
          f"Gamma''(0)={mp.nstr(gpp, 8)}, Gamma(t)/Gamma(0)={float(gt/g0):.6f}")

finish("check_witnesses.py")
