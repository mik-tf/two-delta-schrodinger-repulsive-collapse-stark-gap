"""Shared test helpers and 50-digit Airy transfer-matrix solver (stdlib + mpmath only)."""
import mpmath as mp

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))
    status = "PASS" if ok else "FAIL"
    msg = f"[{status}] {name}"
    if detail:
        msg += f" -- {detail}"
    print(msg)


def finish(label):
    n_ok = sum(1 for _, ok, _ in CHECKS if ok)
    n_tot = len(CHECKS)
    if n_ok != n_tot:
        print(f"FAIL {label}: {n_ok}/{n_tot} passed")
        raise SystemExit(1)
    print(f"ALL PASS {label}: {n_ok}/{n_tot} checks passed")


def transfer_matrix_free(E, L):
    """Propagate [u, u']^T across length L under -u'' = E u."""
    if E == 0:
        return mp.matrix([[1, L], [0, 1]])
    if abs(E) < mp.mpf("1e-12"):
        L2 = L * L
        L3 = L2 * L
        L4 = L3 * L
        L5 = L4 * L
        L6 = L5 * L
        c = 1 - E * L2 / 2 + (E ** 2) * L4 / 24 - (E ** 3) * L6 / 720
        s_over_k = L - E * L3 / 6 + (E ** 2) * L5 / 120 - (E ** 3) * (L5 * L2) / 5040
        k_s = E * L - (E ** 2) * L3 / 6 + (E ** 3) * L5 / 120 - (E ** 4) * (L5 * L2) / 5040
        return mp.matrix([[c, s_over_k], [-k_s, c]])
    if E > 0:
        k = mp.sqrt(E)
        return mp.matrix([[mp.cos(k * L), mp.sin(k * L) / k],
                          [-k * mp.sin(k * L), mp.cos(k * L)]])
    k = mp.sqrt(-E)
    return mp.matrix([[mp.cosh(k * L), mp.sinh(k * L) / k],
                      [k * mp.sinh(k * L), mp.cosh(k * L)]])


def F_t0(E, a, c, bc="D"):
    """Exact secular determinant at t = 0 across [-1, -a], (-a, a), [a, 1]."""
    J = mp.matrix([[1, 0], [c, 1]])
    P_out = transfer_matrix_free(E, mp.mpf(1) - a)
    P_in = transfer_matrix_free(E, 2 * a)
    T = P_out * J * P_in * J * P_out
    return T[0, 1] if bc == "D" else T[1, 0]


def F_t0_even(E, a, c, bc="D"):
    """Even-channel secular function on [0, 1]: u(0)=1, u'(0)=0."""
    J = mp.matrix([[1, 0], [c, 1]])
    v0 = transfer_matrix_free(E, a) * mp.matrix([[1], [0]])
    v1 = transfer_matrix_free(E, mp.mpf(1) - a) * (J * v0)
    return v1[0, 0] if bc == "D" else v1[1, 0]


def F_t0_odd(E, a, c, bc="D"):
    """Odd-channel secular function on [0, 1]: u(0)=0, u'(0)=1."""
    J = mp.matrix([[1, 0], [c, 1]])
    v0 = transfer_matrix_free(E, a) * mp.matrix([[0], [1]])
    v1 = transfer_matrix_free(E, mp.mpf(1) - a) * (J * v0)
    return v1[0, 0] if bc == "D" else v1[1, 0]


def airy_prop(x0, x1, E, t):
    """Exact fundamental matrix of -u'' + (t*x - E) u = 0 from x0 to x1."""
    s = mp.cbrt(t)
    z0 = s * (x0 - E / t)
    z1 = s * (x1 - E / t)
    ai0, aip0 = mp.airyai(z0), mp.airyai(z0, derivative=1) * s
    bi0, bip0 = mp.airybi(z0), mp.airybi(z0, derivative=1) * s
    ai1, aip1 = mp.airyai(z1), mp.airyai(z1, derivative=1) * s
    bi1, bip1 = mp.airybi(z1), mp.airybi(z1, derivative=1) * s
    W0_inv = (mp.pi / s) * mp.matrix([[bip0, -bi0], [-aip0, ai0]])
    W1 = mp.matrix([[ai1, bi1], [aip1, bip1]])
    return W1 * W0_inv


def F_tpos(E, a, c, t, bc="D"):
    """Exact Airy transfer-matrix secular determinant for -u'' + (t*x + c*(delta(x-a)+delta(x+a))) u = E u."""
    J = mp.matrix([[1, 0], [c, 1]])
    P_left = airy_prop(-1, -a, E, t)
    P_mid = airy_prop(-a, a, E, t)
    P_right = airy_prop(a, 1, E, t)
    T = P_right * J * P_mid * J * P_left
    return T[0, 1] if bc == "D" else T[1, 0]


def find_first_k_roots(fn, e_lo, e_hi, k=2, n_scan=120, tol_bits=150):
    """Locate and bisect the first k simple roots of fn on [e_lo, e_hi]."""
    e_lo = mp.mpf(e_lo)
    e_hi = mp.mpf(e_hi)
    xs = [e_lo + (e_hi - e_lo) * i / n_scan for i in range(n_scan + 1)]
    vals = [fn(x) for x in xs]
    roots = []
    for i in range(len(xs) - 1):
        if vals[i] * vals[i + 1] <= 0:
            lo, hi = xs[i], xs[i + 1]
            vlo = vals[i]
            for _ in range(tol_bits):
                mid = (lo + hi) / 2
                vmid = fn(mid)
                if vmid == 0:
                    lo = hi = mid
                    break
                if (vlo < 0) == (vmid < 0):
                    lo, vlo = mid, vmid
                else:
                    hi = mid
            r = (lo + hi) / 2
            if not roots or abs(r - roots[-1]) > mp.mpf("1e-12"):
                roots.append(r)
                if len(roots) == k:
                    return roots
    raise RuntimeError(f"Expected {k} roots in [{float(e_lo)}, {float(e_hi)}], found {len(roots)}")


def eval_eigenfunction_half(E, a, c, parity):
    """Evaluate unnormalized parity eigenfunction u(x) on [0, 1] and return (u_fn, norm2_full)."""
    if parity == "even":
        u_in0 = mp.mpf(1)
        up_in0 = mp.mpf(0)
    else:
        u_in0 = mp.mpf(0)
        up_in0 = mp.mpf(1)

    def u_val(x):
        if x <= a:
            P = transfer_matrix_free(E, x)
            return P[0, 0] * u_in0 + P[0, 1] * up_in0
        Pa = transfer_matrix_free(E, a)
        ua = Pa[0, 0] * u_in0 + Pa[0, 1] * up_in0
        upa = Pa[1, 0] * u_in0 + Pa[1, 1] * up_in0 + c * ua
        Pr = transfer_matrix_free(E, x - a)
        return Pr[0, 0] * ua + Pr[0, 1] * upa

    norm2_half = mp.quad(lambda x: u_val(x) ** 2, [0, a]) + mp.quad(lambda x: u_val(x) ** 2, [a, 1])
    return u_val, 2 * norm2_half


def _particular_sol(c1, c2, E, x_shift, x_val):
    """Closed-form particular solution of -w'' - E w = -(x_shift + x0) (c1 phi1 + c2 phi2).

    With phi1(0)=1, phi1'(0)=0 and phi2(0)=0, phi2'(0)=1, let P(x_shift) be the free
    transfer matrix. The polynomial limit E = 0 solves -w'' = -(x_shift + x0)(c1 + c2 x_shift)
    with w(0) = w'(0) = 0 directly.
    """
    x0 = x_val - x_shift
    if E == 0:
        x2 = x_shift ** 2
        x3 = x2 * x_shift
        x4 = x3 * x_shift
        f1 = x0 * x2 / 2 + x3 / 6
        f1p = x0 * x_shift + x2 / 2
        f2 = x0 * x3 / 6 + x4 / 12
        f2p = x0 * x2 / 2 + x3 / 3
        return c1 * f1 + c2 * f2, c1 * f1p + c2 * f2p
    P = transfer_matrix_free(E, x_shift)
    p1, p2, p1p, p2p = P[0, 0], P[0, 1], P[1, 0], P[1, 1]
    # Solve -w'' - E w = -(x_shift + x0) (c1 p1 + c2 p2) with w(0)=w'(0)=0 at x_shift=0
    f1 = (x_shift ** 2) / 4 * p2 + (x_shift / (4 * E)) * p1 + (x0 / 2) * x_shift * p2 - (1 / (4 * E)) * p2
    f1p = (x_shift / 2) * p2 + (x_shift ** 2) / 4 * p2p + (1 / (4 * E)) * p1 + (x_shift / (4 * E)) * p1p + (x0 / 2) * (p2 + x_shift * p2p) - (1 / (4 * E)) * p2p
    f2 = -(x_shift ** 2) / (4 * E) * p1 + (x_shift / (4 * E)) * p2 - (x0 / (2 * E)) * x_shift * p1 + (x0 / (2 * E)) * p2
    f2p = -(x_shift / (2 * E)) * p1 - (x_shift ** 2) / (4 * E) * p1p + (1 / (4 * E)) * p2 + (x_shift / (4 * E)) * p2p - (x0 / (2 * E)) * (p1 + x_shift * p1p) + (x0 / (2 * E)) * p2p
    return c1 * f1 + c2 * f2, c1 * f1p + c2 * f2p


def exact_second_derivative_t0(E, a, c, bc, parity):
    """Exact second derivative E''(0) = 2 <u, x w> via closed-form variation of parameters."""
    if abs(E) < mp.mpf("1e-35"):
        E = mp.mpf(0)
    u_raw, norm2 = eval_eigenfunction_half(E, a, c, parity)
    inv_norm = 1 / mp.sqrt(norm2)
    u = lambda x: u_raw(x) * inv_norm

    if parity == "even":
        c1_in, c2_in = inv_norm, mp.mpf(0)
        h0, hp0 = mp.mpf(0), mp.mpf(1)
    else:
        c1_in, c2_in = mp.mpf(0), inv_norm
        h0, hp0 = mp.mpf(1), mp.mpf(0)

    Pa = transfer_matrix_free(E, a)
    c1_out = Pa[0, 0] * c1_in + Pa[0, 1] * c2_in
    c2_out = Pa[1, 0] * c1_in + Pa[1, 1] * c2_in + c * c1_out

    # Homogeneous opposite-parity solution across [0, a] -> jump -> [a, 1]
    ha = Pa[0, 0] * h0 + Pa[0, 1] * hp0
    hpa = Pa[1, 0] * h0 + Pa[1, 1] * hp0 + c * ha
    P1a = transfer_matrix_free(E, mp.mpf(1) - a)
    h1 = P1a[0, 0] * ha + P1a[0, 1] * hpa
    hp1 = P1a[1, 0] * ha + P1a[1, 1] * hpa

    # Particular solution on [0, a] (x0 = 0), jump at a, then [a, 1] (x0 = a)
    wpa, wppa_minus = _particular_sol(c1_in, c2_in, E, a, a)
    wppa_plus = wppa_minus + c * wpa
    # At x = 1: propagate (wpa, wppa_plus) homogeneously across 1-a, plus _particular_sol(c1_out, c2_out, E, 1-a, 1)
    wp_part1, wpp_part1 = _particular_sol(c1_out, c2_out, E, mp.mpf(1) - a, mp.mpf(1))
    w1 = P1a[0, 0] * wpa + P1a[0, 1] * wppa_plus + wp_part1
    wp1 = P1a[1, 0] * wpa + P1a[1, 1] * wppa_plus + wpp_part1

    alpha = (-w1 / h1) if bc == "D" else (-wp1 / hp1)

    def w_val(x):
        if x <= a:
            P = transfer_matrix_free(E, x)
            wp_x, _ = _particular_sol(c1_in, c2_in, E, x, x)
            return alpha * (P[0, 0] * h0 + P[0, 1] * hp0) + wp_x
        Pr = transfer_matrix_free(E, x - a)
        wp_x, _ = _particular_sol(c1_out, c2_out, E, x - a, x)
        return Pr[0, 0] * (alpha * ha + wpa) + Pr[0, 1] * (alpha * hpa + wppa_plus) + wp_x

    inner = mp.quad(lambda x: x * u(x) * w_val(x), [0, a]) + mp.quad(lambda x: x * u(x) * w_val(x), [a, 1])
    return 4 * inner


def find_t0_spectrum(a, c, bc, e_lo, e_hi, k_each=2, n_scan=120):
    """Find lowest t=0 eigenvalues by factoring into even and odd parity channels."""
    ev_roots = find_first_k_roots(lambda E: F_t0_even(E, a, c, bc), e_lo, e_hi, k=k_each, n_scan=n_scan)
    od_roots = find_first_k_roots(lambda E: F_t0_odd(E, a, c, bc), e_lo, e_hi, k=k_each, n_scan=n_scan)
    labeled = [(r, "even") for r in ev_roots] + [(r, "odd") for r in od_roots]
    labeled.sort(key=lambda pair: pair[0])
    return labeled


def gamma_and_curvature(a, c, bc, e_lo, e_hi):
    """Compute E1(0), E2(0), Gamma(0), and exact Gamma''(0) at working dps."""
    labeled = find_t0_spectrum(a, c, bc, e_lo, e_hi, k_each=1, n_scan=140)
    (e1_0, p1), (e2_0, p2) = labeled[0], labeled[1]
    g0 = e2_0 - e1_0
    e1_pp = exact_second_derivative_t0(e1_0, a, c, bc, p1)
    e2_pp = exact_second_derivative_t0(e2_0, a, c, bc, p2)
    return e1_0, e2_0, g0, e2_pp - e1_pp
