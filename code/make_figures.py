"""Draw publication figures for the two-delta Schrodinger gap paper into ../figures."""
import os
for _k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import F_tpos, exact_second_derivative_t0, find_first_k_roots, find_t0_spectrum

mp.mp.dps = 15

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT.mkdir(parents=True, exist_ok=True)
INTRO_OUT = Path(__file__).resolve().parent.parent / "intro" / "figures"
INTRO_OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#555555"
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 9.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})


def save(fig, name, also_intro=False):
    for ext in ("pdf", "png"):
        meta = {"CreationDate": None} if ext == "pdf" else None
        fig.savefig(OUT / f"{name}.{ext}", dpi=220, bbox_inches="tight", metadata=meta)
        if also_intro:
            fig.savefig(INTRO_OUT / f"{name}.{ext}", dpi=220, bbox_inches="tight", metadata=meta)
    plt.close(fig)


def exact_gap_tilt(a, c, bc, t_vals, e_lo, e_hi):
    """Exact Airy transfer-matrix gap Gamma(t) for plotting."""
    a_mp, c_mp = mp.mpf(str(a)), mp.mpf(str(c))
    spec = find_t0_spectrum(a_mp, c_mp, bc, e_lo, e_hi, k_each=1, n_scan=50)
    e1_prev, e2_prev = spec[0][0], spec[1][0]
    gaps = [float(e2_prev - e1_prev)]
    t_prev = 0.0
    for tv in t_vals[1:]:
        dt = float(tv) - t_prev
        t_prev = float(tv)
        t_mp = mp.mpf(str(float(tv)))
        lo1 = float(e1_prev) - 1.5 * dt - 2.0
        hi1 = float(e1_prev) + 1.5 * dt + 2.0
        r1 = find_first_k_roots(lambda E: F_tpos(E, a_mp, c_mp, t_mp, bc), lo1, hi1, k=1, n_scan=16, tol_bits=45)[0]
        lo2 = max(float(r1) + 0.05, float(e2_prev) - 1.5 * dt - 2.0)
        hi2 = float(e2_prev) + 1.5 * dt + 2.0
        r2 = find_first_k_roots(lambda E: F_tpos(E, a_mp, c_mp, t_mp, bc), lo2, hi2, k=1, n_scan=16, tol_bits=45)[0]
        e1_prev, e2_prev = r1, r2
        gaps.append(float(r2 - r1))
    return np.array(gaps)


def fig_curvature_regimes():
    """Fig 1: Left: repulsive collapse Gamma''(0) -> -inf. Right: two-scale double sign reversal."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.0, 2.95))

    # Left panel: Repulsive c in [0.1, 50] (starts smoothly above c=0)
    cs_pos = np.linspace(0.1, 50.0, 32)
    gpp_d, gpp_n = [], []
    for c_val in cs_pos:
        c_mp = mp.mpf(float(c_val))
        spec_d = find_t0_spectrum(mp.mpf("0.40"), c_mp, "D", -0.5, 80, k_each=1, n_scan=90)
        e1_d, p1_d = spec_d[0]
        e2_d, p2_d = spec_d[1]
        gpp_d.append(float(exact_second_derivative_t0(e2_d, mp.mpf("0.40"), c_mp, "D", p2_d)
                           - exact_second_derivative_t0(e1_d, mp.mpf("0.40"), c_mp, "D", p1_d)))

        spec_n = find_t0_spectrum(mp.mpf("0.60"), c_mp, "N", -0.5, 60, k_each=1, n_scan=90)
        e1_n, p1_n = spec_n[0]
        e2_n, p2_n = spec_n[1]
        gpp_n.append(float(exact_second_derivative_t0(e2_n, mp.mpf("0.60"), c_mp, "N", p2_n)
                           - exact_second_derivative_t0(e1_n, mp.mpf("0.60"), c_mp, "N", p1_n)))

    ax.axhline(0.0, color=GREY, lw=0.85, ls=":")
    ax.plot(cs_pos, gpp_d, color=BLUE, lw=1.4, label=r"Dirichlet ($a=0.40$)")
    ax.plot(cs_pos, gpp_n, color=ORANGE, lw=1.4, ls="--", label=r"Neumann ($a=0.60$)")
    ax.set_xlim(0, 50)
    ax.set_ylim(-6.8, 0.8)
    ax.set_xlabel(r"repulsive coupling $c > 0$")
    ax.set_ylabel(r"gap curvature $\Gamma''(0)$")
    ax.set_title("Repulsive barrier collapse", fontsize=10)
    ax.legend(loc="lower left")

    # Right panel: Scaled curvature Gamma''(0)/a^4 vs q = -c*a on [0, 2.8] with symlog scale
    qs = np.linspace(0.0, 2.8, 45)
    for a_str, col, ls in (("0.12", BLUE, "-"), ("0.08", GREEN, "--")):
        a_mp = mp.mpf(a_str)
        a_f = float(a_mp)
        vals = []
        for qv in qs:
            c_mp = -mp.mpf(float(qv)) / a_mp
            elo = -float(qv**2 + 2.0) / (a_f**2) - 2.0
            spec = find_t0_spectrum(a_mp, c_mp, "D", elo, 26, k_each=1, n_scan=90)
            (e1, p1), (e2, p2) = spec[0], spec[1]
            gpp = float(exact_second_derivative_t0(e2, a_mp, c_mp, "D", p2)
                        - exact_second_derivative_t0(e1, a_mp, c_mp, "D", p1))
            vals.append(gpp / (a_f**4))
        bx.plot(qs, vals, color=col, ls=ls, lw=1.4, label=rf"Dirichlet ($a={a_str}$)")

    bx.set_yscale("symlog", linthresh=1.0)
    bx.axhline(0.0, color=GREY, lw=0.85, ls=":")
    bx.axvline(0.5, color=GREY, lw=0.8, ls="-.", alpha=0.7)
    bx.text(0.54, 15.0, r"$q = 1/2$", fontsize=8.5, color=GREY)
    bx.set_xlim(0, 2.8)
    bx.set_xlabel(r"scaled attraction $q = -ca$")
    bx.set_ylabel(r"scaled curvature $\Gamma''(0)/a^4$")
    bx.set_title("Attractive double sign reversal", fontsize=10)
    bx.legend(loc="upper right")

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig1_curvature_regime", also_intro=True)


def fig_finite_tilt_crash():
    """Fig 2: Left: positive-curvature finite-tilt witnesses. Right: exact two-scale crash vs sqrt(a)."""
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(7.0, 2.95))

    # Left panel: normalized gap Gamma(t)/Gamma(0) vs tilt t (exact Airy!)
    t_grid_1 = np.linspace(0.0, 100.0, 21)
    g_d_att = exact_gap_tilt(0.15, -10.0, "D", t_grid_1, -60, 10)
    ax.plot(t_grid_1, g_d_att / g_d_att[0], color=BLUE, lw=1.4, label=r"D, $a=0.15, c=-10$")

    t_grid_2 = np.linspace(0.0, 70.0, 18)
    g_n_att = exact_gap_tilt(0.15, -11.5, "N", t_grid_2, -65, 10)
    ax.plot(t_grid_2, g_n_att / g_n_att[0], color=ORANGE, lw=1.4, ls="--", label=r"N, $a=0.15, c=-11.5$")

    t_grid_3 = np.linspace(0.0, 20.0, 13)
    g_d_rep = exact_gap_tilt(0.50, 6.0, "D", t_grid_3, -2, 25)
    ax.plot(t_grid_3, g_d_rep / g_d_rep[0], color=GREEN, lw=1.4, ls="-.", label=r"D, $a=0.50, c=6$")

    ax.axhline(1.0, color=GREY, lw=0.85, ls=":")
    ax.set_xlim(0, 100)
    ax.set_ylim(0.10, 1.32)
    ax.set_xlabel(r"linear tilt strength $t$")
    ax.set_ylabel(r"normalized gap $\Gamma(t)/\Gamma(0)$")
    ax.set_title("Finite-tilt gap collapse", fontsize=10)
    ax.legend(loc="upper right", fontsize=8.0)

    # Right panel: Exact Airy two-scale crash Gamma(tau/a^2)/Gamma(0) vs r = sqrt(a) for Q=2, tau=3
    a_vals = [0.06, 0.04, 0.03, 0.02, 0.015]
    r_vals = [np.sqrt(a) for a in a_vals]
    Q, tau = 2.0, 3.0
    ratios_d, ratios_n = [], []
    for a_v in a_vals:
        a_mp = mp.mpf(str(a_v))
        c_mp = -mp.mpf(str(Q)) / a_mp
        t_mp = mp.mpf(str(tau)) / (a_mp**2)
        for bc, lst in (("D", ratios_d), ("N", ratios_n)):
            spec = find_t0_spectrum(a_mp, c_mp, bc, -float(tau / a_v**2) - 500, 10, k_each=1, n_scan=50)
            g0 = spec[1][0] - spec[0][0]
            r1, r2 = find_first_k_roots(
                lambda E: F_tpos(E, a_mp, c_mp, t_mp, bc),
                -float(tau / a_v**2) * 1.15, -float(tau / a_v**2) * 0.45, k=2, n_scan=45, tol_bits=50
            )
            lst.append(float((r2 - r1) / g0))

    bx.plot(r_vals, ratios_d, "o-", color=BLUE, ms=4.0, lw=1.4, label=r"Dirichlet ($Q=2, \tau=3$)")
    bx.plot(r_vals, ratios_n, "s--", color=ORANGE, ms=3.8, lw=1.4, label=r"Neumann ($Q=2, \tau=3$)")
    bx.axhline(1.0, color=GREY, lw=0.85, ls=":")
    bx.set_xlim(0.11, 0.26)
    bx.set_ylim(0.25, 1.25)
    bx.set_xlabel(r"scale parameter $r = \sqrt{a}$")
    bx.set_ylabel(r"$\Gamma(\tau/a^2)/\Gamma(0)$")
    bx.set_title(r"Two-scale Stark crash ($r \to 0$)", fontsize=10)
    bx.legend(loc="upper left")

    fig.tight_layout(w_pad=2.2)
    save(fig, "fig2_finite_tilt_crash", also_intro=False)


if __name__ == "__main__":
    fig_curvature_regimes()
    fig_finite_tilt_crash()
    print("wrote figures cleanly")
