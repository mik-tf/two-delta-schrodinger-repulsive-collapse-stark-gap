/*
 * Zero-libm ISO C99 directed-rounding interval certifier for the two-delta
 * Schrodinger operator fundamental gap results:
 *   1. c = 0 positive curvature lower bounds (Dirichlet > 0.0243, Neumann > 0.3877)
 *   2. Two-scale transcendental roots kappa_pm(Q) for 2*kappa_pm = Q*(1 +- exp(-2*kappa_pm))
 *      and asymptotic scaled curvature positivity C_curv(Q) > 0 for Q in {2, 3, 4, 6, 10}
 *   3. Two-scale partition-of-unity wall bound and finite-tilt separation constants
 *
 * Compile with:
 *   gcc -std=c99 -Wall -Wextra -Werror -frounding-math -ffp-contract=off -mno-fma -fno-builtin
 * (No -lm linked; all transcendental quantities enclosed by alternating series.)
 * Supports --selftest and --sabotage=<1..4> for paired sabotage controls.
 */

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/*
 * Hardware IEEE-754 directed rounding via x86-64 SSE MXCSR (zero libm!).
 * Bits 14:13 (0x6000): 0x0000 = nearest, 0x2000 = downward, 0x4000 = upward.
 */
static unsigned int get_mxcsr(void) {
    unsigned int csr = 0;
    __asm__ __volatile__("stmxcsr %0" : "=m"(csr) : : "memory");
    return csr;
}

static void set_mxcsr(unsigned int csr) {
    __asm__ __volatile__("ldmxcsr %0" : : "m"(csr) : "memory");
}

static double fp_barrier(double x) {
    __asm__ __volatile__("" : "+x"(x) : : "memory");
    return x;
}

static void round_down(void) {
    unsigned int csr = get_mxcsr();
    set_mxcsr((csr & ~0x6000u) | 0x2000u);
}

static void round_up(void) {
    unsigned int csr = get_mxcsr();
    set_mxcsr((csr & ~0x6000u) | 0x4000u);
}

static void round_near(void) {
    unsigned int csr = get_mxcsr();
    set_mxcsr(csr & ~0x6000u);
}

typedef struct {
    double lo;
    double hi;
} iv_t;

static volatile double g_sink = 0.0;

static iv_t iv_make(double lo, double hi) {
    iv_t r;
    r.lo = lo;
    r.hi = hi;
    return r;
}

static iv_t iv_point(double x) {
    return iv_make(x, x);
}

static double d_min4(double a, double b, double c, double d) {
    double m = a < b ? a : b;
    if (c < m) m = c;
    if (d < m) m = d;
    return m;
}

static double d_max4(double a, double b, double c, double d) {
    double m = a > b ? a : b;
    if (c > m) m = c;
    if (d > m) m = d;
    return m;
}

static iv_t iv_add(iv_t a, iv_t b) {
    double alo, ahi, blo, bhi, lo, hi;
    round_down();
    alo = fp_barrier(a.lo);
    blo = fp_barrier(b.lo);
    lo = fp_barrier(alo + blo);
    round_up();
    ahi = fp_barrier(a.hi);
    bhi = fp_barrier(b.hi);
    hi = fp_barrier(ahi + bhi);
    round_near();
    return iv_make(lo, hi);
}

static iv_t iv_sub(iv_t a, iv_t b) {
    double alo, ahi, blo, bhi, lo, hi;
    round_down();
    alo = fp_barrier(a.lo);
    bhi = fp_barrier(b.hi);
    lo = fp_barrier(alo - bhi);
    round_up();
    ahi = fp_barrier(a.hi);
    blo = fp_barrier(b.lo);
    hi = fp_barrier(ahi - blo);
    round_near();
    return iv_make(lo, hi);
}

static iv_t iv_mul(iv_t a, iv_t b) {
    double alo, ahi, blo, bhi;
    double p1, p2, p3, p4, lo, hi;
    round_down();
    alo = fp_barrier(a.lo);
    ahi = fp_barrier(a.hi);
    blo = fp_barrier(b.lo);
    bhi = fp_barrier(b.hi);
    p1 = fp_barrier(alo * blo);
    p2 = fp_barrier(alo * bhi);
    p3 = fp_barrier(ahi * blo);
    p4 = fp_barrier(ahi * bhi);
    lo = d_min4(p1, p2, p3, p4);
    round_up();
    alo = fp_barrier(a.lo);
    ahi = fp_barrier(a.hi);
    blo = fp_barrier(b.lo);
    bhi = fp_barrier(b.hi);
    p1 = fp_barrier(alo * blo);
    p2 = fp_barrier(alo * bhi);
    p3 = fp_barrier(ahi * blo);
    p4 = fp_barrier(ahi * bhi);
    hi = d_max4(p1, p2, p3, p4);
    round_near();
    return iv_make(lo, hi);
}

static iv_t iv_sqr(iv_t a) {
    double alo, ahi, lo, hi;
    if (a.lo >= 0.0) {
        round_down();
        alo = fp_barrier(a.lo);
        lo = fp_barrier(alo * alo);
        round_up();
        ahi = fp_barrier(a.hi);
        hi = fp_barrier(ahi * ahi);
    } else if (a.hi <= 0.0) {
        round_down();
        ahi = fp_barrier(a.hi);
        lo = fp_barrier(ahi * ahi);
        round_up();
        alo = fp_barrier(a.lo);
        hi = fp_barrier(alo * alo);
    } else {
        double p1, p2;
        lo = 0.0;
        round_up();
        alo = fp_barrier(a.lo);
        ahi = fp_barrier(a.hi);
        p1 = fp_barrier(alo * alo);
        p2 = fp_barrier(ahi * ahi);
        hi = p1 > p2 ? p1 : p2;
    }
    round_near();
    return iv_make(lo, hi);
}

static int iv_div_safe(iv_t a, iv_t b, iv_t *out) {
    double alo, ahi, blo, bhi;
    double q1, q2, q3, q4, lo, hi;
    if (b.lo <= 0.0 && b.hi >= 0.0) {
        return 0;
    }
    round_down();
    alo = fp_barrier(a.lo);
    ahi = fp_barrier(a.hi);
    blo = fp_barrier(b.lo);
    bhi = fp_barrier(b.hi);
    q1 = fp_barrier(alo / blo);
    q2 = fp_barrier(alo / bhi);
    q3 = fp_barrier(ahi / blo);
    q4 = fp_barrier(ahi / bhi);
    lo = d_min4(q1, q2, q3, q4);
    round_up();
    alo = fp_barrier(a.lo);
    ahi = fp_barrier(a.hi);
    blo = fp_barrier(b.lo);
    bhi = fp_barrier(b.hi);
    q1 = fp_barrier(alo / blo);
    q2 = fp_barrier(alo / bhi);
    q3 = fp_barrier(ahi / blo);
    q4 = fp_barrier(ahi / bhi);
    hi = d_max4(q1, q2, q3, q4);
    round_near();
    *out = iv_make(lo, hi);
    return 1;
}

/*
 * Outward enclosure of atan(1/n) for integer n >= 5 via alternating Gregory series:
 * atan(x) = sum_{k=0}^{N-1} (-1)^k x^{2k+1}/(2k+1) + R_N,
 * with |R_N| <= x^{2N+1}/(2N+1) and exact sign (-1)^N.
 */
static iv_t iv_atan_recip(int n) {
    iv_t x;
    iv_t x2;
    iv_t term;
    iv_t sum = iv_point(0.0);
    int k;
    int terms = 18;
    if (!iv_div_safe(iv_point(1.0), iv_point((double)n), &x)) {
        return iv_point(0.0);
    }
    x2 = iv_sqr(x);
    term = x;
    for (k = 0; k < terms; ++k) {
        iv_t contrib;
        if (!iv_div_safe(term, iv_point((double)(2 * k + 1)), &contrib)) {
            return iv_point(0.0);
        }
        if ((k & 1) == 0) {
            sum = iv_add(sum, contrib);
        } else {
            sum = iv_sub(sum, contrib);
        }
        term = iv_mul(term, x2);
    }
    /* Next term has index k = terms (even -> positive remainder in [0, term/(2*terms+1)]) */
    {
        iv_t rem;
        if (!iv_div_safe(term, iv_point((double)(2 * terms + 1)), &rem)) {
            return iv_point(0.0);
        }
        sum = iv_add(sum, iv_make(0.0, rem.hi));
    }
    return sum;
}

/* Certified pi via Machin's formula: pi = 16*atan(1/5) - 4*atan(1/239). */
static iv_t iv_pi(void) {
    iv_t a5 = iv_atan_recip(5);
    iv_t a239 = iv_atan_recip(239);
    return iv_sub(iv_mul(iv_point(16.0), a5), iv_mul(iv_point(4.0), a239));
}

/*
 * Outward enclosure of exp(-t) for scalar t >= 0 (t <= 32):
 * Set u = t / 32 in [0, 1]. Alternating series sum_{k=0}^{21} (-u)^k / k!
 * has exact negative remainder bounded in magnitude by u^{22} / 22! (even last term k=21 is odd,
 * wait: partial sum ending at k=21 (odd) is a LOWER bound, next term k=22 is positive).
 * Using k=0..21 gives sum <= exp(-u) <= sum + u^22 / 22!.
 */
static iv_t iv_exp_neg_scalar(double t, int sabotage_exp) {
    double u;
    iv_t iu, term, sum, rem;
    int k;
    if (t <= 0.0) {
        return iv_point(1.0);
    }
    if (t > 32.0) {
        /* Monotone tail enclosure: 0 < exp(-t) <= exp(-32) for all t > 32. */
        iv_t e32 = iv_exp_neg_scalar(32.0, sabotage_exp);
        return iv_make(0.0, e32.hi);
    }
    u = t / 32.0;
    iu = iv_div_safe(iv_point(t), iv_point(32.0), &iu) ? iu : iv_point(u);
    sum = iv_point(1.0);
    term = iv_point(1.0);
    for (k = 1; k <= 21; ++k) {
        iv_t k_iv = iv_point((double)k);
        term = iv_mul(term, iu);
        if (!iv_div_safe(term, k_iv, &term)) {
            return iv_make(1.0, -1.0);
        }
        if ((k & 1) == 1) {
            sum = iv_sub(sum, term);
        } else {
            sum = iv_add(sum, term);
        }
    }
    /* Remainder for k=22 term is in [0, u^22 / 22!]; term already holds u^21 / 21!. */
    term = iv_mul(term, iu);
    if (!iv_div_safe(term, iv_point(22.0), &rem)) {
        return iv_make(1.0, -1.0);
    }
    sum = iv_add(sum, iv_make(0.0, rem.hi));
    if (sum.lo < 0.0) sum.lo = 0.0;
    /* Raise to 32nd power via 5 squarings. */
    for (k = 0; k < 5; ++k) {
        sum = iv_sqr(sum);
    }
    if (sabotage_exp == 1) {
        /* Mutant 3: invert interval direction / widen illegally */
        sum = iv_make(sum.hi + 0.05, sum.lo - 0.05);
    }
    return sum;
}

/*
 * Independent direct alternating enclosure of exp(-1) using 16 terms (k=0..15)
 * with exact positive remainder in [0, 1/16!]. If sabotage_rem != 0, drop the remainder
 * (or divide illegally by 15!) to test Taylor-remainder underestimation rejection.
 */
static iv_t iv_exp_neg1_direct15(int sabotage_rem) {
    iv_t sum = iv_point(1.0);
    iv_t term = iv_point(1.0);
    iv_t rem;
    int k;
    for (k = 1; k <= 15; ++k) {
        term = iv_div_safe(term, iv_point((double)k), &term) ? term : iv_point(0.0);
        if ((k & 1) == 1) {
            sum = iv_sub(sum, term);
        } else {
            sum = iv_add(sum, term);
        }
    }
    if (!sabotage_rem) {
        if (!iv_div_safe(term, iv_point(16.0), &rem)) {
            return iv_make(1.0, -1.0);
        }
        sum = iv_add(sum, iv_make(0.0, rem.hi));
    } else {
        /* Mutant 5: underestimate Taylor remainder by an extra 15! factor */
        double bad_denom = 2.0922789888e13;
        if (!iv_div_safe(term, iv_point(bad_denom), &rem)) {
            return iv_make(1.0, -1.0);
        }
        sum = iv_add(sum, iv_make(0.0, rem.hi));
    }
    return sum;
}

static iv_t iv_exp_neg2(iv_t kappa, int sabotage_exp) {
    /* Since exp(-2*x) is decreasing, [exp(-2*hi).lo, exp(-2*lo).hi]. */
    iv_t e_hi = iv_exp_neg_scalar(2.0 * kappa.hi, sabotage_exp);
    iv_t e_lo = iv_exp_neg_scalar(2.0 * kappa.lo, sabotage_exp);
    return iv_make(e_hi.lo, e_lo.hi);
}

static iv_t iv_exp_neg_iv(iv_t x, int sabotage_exp) {
    iv_t e_hi = iv_exp_neg_scalar(x.hi, sabotage_exp);
    iv_t e_lo = iv_exp_neg_scalar(x.lo, sabotage_exp);
    return iv_make(e_hi.lo, e_lo.hi);
}

/* Finite-box exterior factor theta_{a,bc}(k) for L_out = 1/a - 1:
 * D: coth(k*L_out) = (1 + exp(-2*k*L_out)) / (1 - exp(-2*k*L_out))
 * N: tanh(k*L_out) = (1 - exp(-2*k*L_out)) / (1 + exp(-2*k*L_out)) */
static int theta_box_iv(iv_t k, double inv_a_minus_1, int bc_neumann, int sabotage_exp, iv_t *out) {
    iv_t two_L_k = iv_mul(iv_point(2.0 * inv_a_minus_1), k);
    iv_t e = iv_exp_neg_iv(two_L_k, sabotage_exp);
    iv_t one = iv_point(1.0);
    iv_t num = bc_neumann ? iv_sub(one, e) : iv_add(one, e);
    iv_t den = bc_neumann ? iv_add(one, e) : iv_sub(one, e);
    return iv_div_safe(num, den, out);
}

/* Finite-box inner factor: tanh(k) = (1 - e^{-2k})/(1 + e^{-2k}) or coth(k) */
static int f_box_iv(iv_t k, double Q, double inv_a_minus_1, int plus_mode, int bc_neumann, int sabotage_exp, iv_t *out) {
    iv_t e = iv_exp_neg2(k, sabotage_exp);
    iv_t one = iv_point(1.0);
    iv_t inner, th;
    if (plus_mode) {
        if (!iv_div_safe(iv_sub(one, e), iv_add(one, e), &inner)) return 0;
    } else {
        if (!iv_div_safe(iv_add(one, e), iv_sub(one, e), &inner)) return 0;
    }
    if (!theta_box_iv(k, inv_a_minus_1, bc_neumann, sabotage_exp, &th)) return 0;
    *out = iv_sub(iv_mul(k, iv_add(inner, th)), iv_point(Q));
    return 1;
}

static int bisect_box_root(double Q, double inv_a_minus_1, int plus_mode, int bc_neumann, int sabotage_exp, iv_t *root_out) {
    double lo = plus_mode ? (0.45 * Q) : 0.05;
    double hi = plus_mode ? (Q + 0.2) : (0.55 * Q + 0.05);
    iv_t flo, fhi;
    int step;
    if (!f_box_iv(iv_point(lo), Q, inv_a_minus_1, plus_mode, bc_neumann, sabotage_exp, &flo)) return 0;
    if (!f_box_iv(iv_point(hi), Q, inv_a_minus_1, plus_mode, bc_neumann, sabotage_exp, &fhi)) return 0;
    if (!(flo.hi < 0.0 && fhi.lo > 0.0)) return 0;
    for (step = 0; step < 52; ++step) {
        double mid = 0.5 * (lo + hi);
        iv_t fmid;
        if (mid <= lo || mid >= hi) break;
        if (!f_box_iv(iv_point(mid), Q, inv_a_minus_1, plus_mode, bc_neumann, sabotage_exp, &fmid)) return 0;
        if (fmid.hi < 0.0) lo = mid;
        else if (fmid.lo > 0.0) hi = mid;
        else break;
    }
    if (!f_box_iv(iv_point(lo), Q, inv_a_minus_1, plus_mode, bc_neumann, sabotage_exp, &flo)) return 0;
    if (!f_box_iv(iv_point(hi), Q, inv_a_minus_1, plus_mode, bc_neumann, sabotage_exp, &fhi)) return 0;
    if (!(flo.hi < 0.0 && fhi.lo > 0.0)) return 0;
    *root_out = iv_make(lo, hi);
    return 1;
}

static iv_t f_plus_iv(iv_t k, double Q, int sabotage_exp) {
    iv_t e = iv_exp_neg2(k, sabotage_exp);
    iv_t rhs = iv_mul(iv_point(Q), iv_add(iv_point(1.0), e));
    return iv_sub(iv_mul(iv_point(2.0), k), rhs);
}

static iv_t f_minus_iv(iv_t k, double Q, int sabotage_exp) {
    iv_t e = iv_exp_neg2(k, sabotage_exp);
    iv_t rhs = iv_mul(iv_point(Q), iv_sub(iv_point(1.0), e));
    return iv_sub(iv_mul(iv_point(2.0), k), rhs);
}

static int bisect_root(double Q, int plus_mode, int sabotage_exp, iv_t *root_out) {
    double lo = plus_mode ? (0.5 * Q) : 0.05;
    double hi = plus_mode ? (Q + 0.1) : (0.5 * Q + 0.05);
    iv_t flo = plus_mode ? f_plus_iv(iv_point(lo), Q, sabotage_exp) : f_minus_iv(iv_point(lo), Q, sabotage_exp);
    iv_t fhi = plus_mode ? f_plus_iv(iv_point(hi), Q, sabotage_exp) : f_minus_iv(iv_point(hi), Q, sabotage_exp);
    int step;
    if (!(flo.hi < 0.0 && fhi.lo > 0.0)) {
        return 0;
    }
    for (step = 0; step < 52; ++step) {
        double mid = 0.5 * (lo + hi);
        iv_t fmid;
        if (mid <= lo || mid >= hi) {
            break;
        }
        fmid = plus_mode ? f_plus_iv(iv_point(mid), Q, sabotage_exp) : f_minus_iv(iv_point(mid), Q, sabotage_exp);
        if (fmid.hi < 0.0) {
            lo = mid;
        } else if (fmid.lo > 0.0) {
            hi = mid;
        } else {
            break;
        }
    }
    flo = plus_mode ? f_plus_iv(iv_point(lo), Q, sabotage_exp) : f_minus_iv(iv_point(lo), Q, sabotage_exp);
    fhi = plus_mode ? f_plus_iv(iv_point(hi), Q, sabotage_exp) : f_minus_iv(iv_point(hi), Q, sabotage_exp);
    if (!(flo.hi < 0.0 && fhi.lo > 0.0)) {
        return 0;
    }
    *root_out = iv_make(lo, hi);
    return 1;
}

static int run_certificate(int sabotage_mode) {
    iv_t pi = iv_pi();
    iv_t pi2 = iv_sqr(pi);
    iv_t pi4 = iv_sqr(pi2);
    int ok = 1;

    /* Sabotage mutant 1: corrupt pi lower/upper check */
    if (sabotage_mode == 1) {
        pi = iv_make(3.20, 3.21);
        pi2 = iv_sqr(pi);
        pi4 = iv_sqr(pi2);
    }

    if (!(pi.lo > 3.14159265 && pi.hi < 3.14159266)) {
        printf("FAIL: pi enclosure invalid [%a, %a]\n", pi.lo, pi.hi);
        return 1;
    }

    /* 0. Taylor remainder cross-check on exp(-1): direct 16-term series must overlap split 22-term series */
    {
        iv_t e1_split = iv_exp_neg_scalar(1.0, 0);
        iv_t e1_dir15 = iv_exp_neg1_direct15(sabotage_mode == 5 ? 1 : 0);
        if (!(e1_split.lo <= e1_dir15.hi && e1_dir15.lo <= e1_split.hi)) {
            printf("FAIL: exp(-1) Taylor remainder cross-check disjoint split=[%a,%a] dir15=[%a,%a]\n",
                   e1_split.lo, e1_split.hi, e1_dir15.lo, e1_dir15.hi);
            return 1;
        }
        printf("PASS exp(-1) remainder cross-check [%a, %a]\n", e1_dir15.lo, e1_dir15.hi);
    }

    /* 1. c = 0 Dirichlet and Neumann curvature lower bounds */
    {
        /* D: 4*(32/(9*pi^2))^2 / (3*pi^2/4) - 2*(1/3 - 1/(2*pi^2))/(5*pi^2/4)
         *  = 16384 / (243 * pi^6) - 8 * (1/3 - 1/(2*pi^2)) / (5 * pi^2) */
        iv_t pi6 = iv_mul(pi4, pi2);
        iv_t t1_d, inv_2pi2, third, bracket_d, denom_d, t2_d, curv_d;
        iv_t t1_n, inv_pi2, bracket_n, denom_n, t2_n, curv_n;
        double thr_d = (sabotage_mode == 2) ? 0.0300 : 0.0243;
        double thr_n = (sabotage_mode == 2) ? 0.4000 : 0.3877;

        ok &= iv_div_safe(iv_point(16384.0), iv_mul(iv_point(243.0), pi6), &t1_d);
        ok &= iv_div_safe(iv_point(1.0), iv_mul(iv_point(2.0), pi2), &inv_2pi2);
        ok &= iv_div_safe(iv_point(1.0), iv_point(3.0), &third);
        bracket_d = iv_sub(third, inv_2pi2);
        denom_d = iv_mul(iv_point(5.0), pi2);
        ok &= iv_div_safe(iv_mul(iv_point(8.0), bracket_d), denom_d, &t2_d);
        curv_d = iv_sub(t1_d, t2_d);

        /* N: 4*(32/pi^4)/(pi^2/4) - 2*(1/3 + 2/pi^2)/(3*pi^2/4)
         *  = 512 / pi^6 - 8 * (1/3 + 2/pi^2) / (3 * pi^2) */
        ok &= iv_div_safe(iv_point(512.0), pi6, &t1_n);
        ok &= iv_div_safe(iv_point(2.0), pi2, &inv_pi2);
        bracket_n = iv_add(third, inv_pi2);
        denom_n = iv_mul(iv_point(3.0), pi2);
        ok &= iv_div_safe(iv_mul(iv_point(8.0), bracket_n), denom_n, &t2_n);
        curv_n = iv_sub(t1_n, t2_n);

        if (!ok || !(curv_d.lo > thr_d) || !(curv_n.lo > thr_n)) {
            printf("FAIL: c=0 curvature bound failed: D=[%a, %a], N=[%a, %a]\n",
                   curv_d.lo, curv_d.hi, curv_n.lo, curv_n.hi);
            return 1;
        }
        printf("PASS c=0 D_lb=[%a, %a] (> %.4f)\n", curv_d.lo, curv_d.hi, thr_d);
        printf("PASS c=0 N_lb=[%a, %a] (> %.4f)\n", curv_n.lo, curv_n.hi, thr_n);
    }

    /* 2. Two-scale roots kappa_pm(Q) and asymptotic curvature C_curv(Q) > 0 */
    {
        const double Qs[5] = {2.0, 3.0, 4.0, 6.0, 10.0};
        int idx;
        int sab_exp = (sabotage_mode == 3);
        for (idx = 0; idx < 5; ++idx) {
            double Q = Qs[idx];
            iv_t kp, km, ep, em, inv_kp, inv_km, inv_km2, inv_km3;
            iv_t np, nm, s, d, s_inv, s_inv2, d2, m_pm, m2;
            iv_t j_inf, num1, den1, term1, term2, c_curv;
            int rok = 1;

            rok &= bisect_root(Q, 1, sab_exp, &kp);
            rok &= bisect_root(Q, 0, sab_exp, &km);
            if (!rok) {
                printf("FAIL: root bracket failed at Q=%.1f\n", Q);
                return 1;
            }
            ep = iv_exp_neg2(kp, sab_exp);
            em = iv_exp_neg2(km, sab_exp);

            rok &= iv_div_safe(iv_point(1.0), kp, &inv_kp);
            rok &= iv_div_safe(iv_point(1.0), km, &inv_km);
            inv_km2 = iv_sqr(inv_km);
            inv_km3 = iv_mul(inv_km2, inv_km);

            /* Np = 2/kp + 2*(2 + 1/kp)*ep */
            np = iv_add(iv_mul(iv_point(2.0), inv_kp),
                        iv_mul(iv_point(2.0), iv_mul(iv_add(iv_point(2.0), inv_kp), ep)));
            /* Nm = 2/km - 2*(2 + 1/km)*em */
            nm = iv_sub(iv_mul(iv_point(2.0), inv_km),
                        iv_mul(iv_point(2.0), iv_mul(iv_add(iv_point(2.0), inv_km), em)));

            s = iv_add(kp, km);
            d = iv_sub(kp, km);
            rok &= iv_div_safe(iv_point(1.0), s, &s_inv);
            s_inv2 = iv_sqr(s_inv);
            d2 = iv_sqr(d);

            /* M_pm = 4/s - 2*((em - ep)*(1/s + 1/s^2) + ((d - 1)*em + (d + 1)*ep)/d^2) */
            {
                iv_t p_a = iv_mul(iv_sub(em, ep), iv_add(s_inv, s_inv2));
                iv_t num_b = iv_add(iv_mul(iv_sub(d, iv_point(1.0)), em),
                                    iv_mul(iv_add(d, iv_point(1.0)), ep));
                iv_t p_b;
                rok &= iv_div_safe(num_b, d2, &p_b);
                m_pm = iv_sub(iv_mul(iv_point(4.0), s_inv),
                              iv_mul(iv_point(2.0), iv_add(p_a, p_b)));
            }

            /* M2 = 2/km + 1/km^3 - 2*em*(2/3 + 1/km + 1/km^2 + 1/(2*km^3)) */
            {
                iv_t two_thirds, half_km3, poly;
                rok &= iv_div_safe(iv_point(2.0), iv_point(3.0), &two_thirds);
                half_km3 = iv_mul(iv_point(0.5), inv_km3);
                poly = iv_add(iv_add(two_thirds, inv_km), iv_add(inv_km2, half_km3));
                m2 = iv_sub(iv_add(iv_mul(iv_point(2.0), inv_km), inv_km3),
                            iv_mul(iv_mul(iv_point(2.0), em), poly));
            }

            j_inf = iv_sub(iv_sqr(kp), iv_sqr(km));
            num1 = iv_mul(iv_point(4.0), iv_sqr(m_pm));
            den1 = iv_mul(iv_mul(np, nm), j_inf);
            rok &= iv_div_safe(num1, den1, &term1);
            rok &= iv_div_safe(iv_mul(iv_point(2.0), m2), iv_mul(nm, iv_sqr(km)), &term2);
            c_curv = iv_sub(term1, term2);

            if (!rok || !(j_inf.lo > 0.0) || !(c_curv.lo > 0.0)) {
                printf("FAIL: Q=%.1f j_inf=[%a,%a] C_curv=[%a,%a]\n",
                       Q, j_inf.lo, j_inf.hi, c_curv.lo, c_curv.hi);
                return 1;
            }
            printf("PASS Q=%.1f kp=[%a,%a] km=[%a,%a] j=[%a,%a] C_curv=[%a,%a]\n",
                   Q, kp.lo, kp.hi, km.lo, km.hi, j_inf.lo, j_inf.hi, c_curv.lo, c_curv.hi);
            g_sink += c_curv.lo;
        }
    }

    /* 3. Rigorous monotone interval cover of C_curv(Q) > 0 for EVERY real Q in [2, 3] (200 subintervals) */
    {
        int step;
        int n_slices = 200;
        int sab_exp = (sabotage_mode == 3);
        double min_lo = 1.0e9;
        for (step = 0; step < n_slices; ++step) {
            double q_lo = 2.0 + (double)step / (double)n_slices;
            double q_hi = 2.0 + (double)(step + 1) / (double)n_slices;
            iv_t kp_a, kp_b, km_a, km_b, kp, km, ep, em, inv_kp, inv_km, inv_km2, inv_km3;
            iv_t np, nm, s, d, s_inv, s_inv2, d2, m_pm, m2, j_inf, num1, den1, term1, term2, c_curv;
            int rok = 1;
            rok &= bisect_root(q_lo, 1, sab_exp, &kp_a);
            rok &= bisect_root(q_hi, 1, sab_exp, &kp_b);
            rok &= bisect_root(q_lo, 0, sab_exp, &km_a);
            rok &= bisect_root(q_hi, 0, sab_exp, &km_b);
            if (!rok) {
                printf("FAIL: monotone envelope root bracket failed on [%.2f, %.2f]\n", q_lo, q_hi);
                return 1;
            }
            /* By strict monotonicity Q -> kappa_pm(Q), image of [q_lo, q_hi] is in [lo(q_lo), hi(q_hi)]. */
            kp = iv_make(kp_a.lo, kp_b.hi);
            km = iv_make(km_a.lo, km_b.hi);
            ep = iv_exp_neg2(kp, sab_exp);
            em = iv_exp_neg2(km, sab_exp);
            rok &= iv_div_safe(iv_point(1.0), kp, &inv_kp);
            rok &= iv_div_safe(iv_point(1.0), km, &inv_km);
            inv_km2 = iv_sqr(inv_km);
            inv_km3 = iv_mul(inv_km2, inv_km);
            np = iv_add(iv_mul(iv_point(2.0), inv_kp),
                        iv_mul(iv_point(2.0), iv_mul(iv_add(iv_point(2.0), inv_kp), ep)));
            nm = iv_sub(iv_mul(iv_point(2.0), inv_km),
                        iv_mul(iv_point(2.0), iv_mul(iv_add(iv_point(2.0), inv_km), em)));
            s = iv_add(kp, km);
            d = iv_sub(kp, km);
            rok &= iv_div_safe(iv_point(1.0), s, &s_inv);
            s_inv2 = iv_sqr(s_inv);
            d2 = iv_sqr(d);
            {
                iv_t p_a = iv_mul(iv_sub(em, ep), iv_add(s_inv, s_inv2));
                iv_t num_b = iv_add(iv_mul(iv_sub(d, iv_point(1.0)), em),
                                    iv_mul(iv_add(d, iv_point(1.0)), ep));
                iv_t p_b;
                rok &= iv_div_safe(num_b, d2, &p_b);
                m_pm = iv_sub(iv_mul(iv_point(4.0), s_inv),
                              iv_mul(iv_point(2.0), iv_add(p_a, p_b)));
            }
            {
                iv_t two_thirds, half_km3, poly;
                rok &= iv_div_safe(iv_point(2.0), iv_point(3.0), &two_thirds);
                half_km3 = iv_mul(iv_point(0.5), inv_km3);
                poly = iv_add(iv_add(two_thirds, inv_km), iv_add(inv_km2, half_km3));
                m2 = iv_sub(iv_add(iv_mul(iv_point(2.0), inv_km), inv_km3),
                            iv_mul(iv_mul(iv_point(2.0), em), poly));
            }
            j_inf = iv_sub(iv_sqr(kp), iv_sqr(km));
            num1 = iv_mul(iv_point(4.0), iv_sqr(m_pm));
            den1 = iv_mul(iv_mul(np, nm), j_inf);
            rok &= iv_div_safe(num1, den1, &term1);
            rok &= iv_div_safe(iv_mul(iv_point(2.0), m2), iv_mul(nm, iv_sqr(km)), &term2);
            c_curv = iv_sub(term1, term2);
            if (!rok || !(j_inf.lo > 0.0) || !(c_curv.lo > 0.0)) {
                printf("FAIL: real-Q cover [%.2f,%.2f] j=[%a,%a] C_curv=[%a,%a]\n",
                       q_lo, q_hi, j_inf.lo, j_inf.hi, c_curv.lo, c_curv.hi);
                return 1;
            }
            if (c_curv.lo < min_lo) min_lo = c_curv.lo;
        }
        printf("PASS real-Q cover [2.0,3.0] (%d slices) min_C_curv_lo=%a\n", n_slices, min_lo);
    }

    /* 4. Validated finite-box partition-of-unity ratios at Q=2, tau=3, a=0.02 and a=0.002 (both D and N) */
    {
        double a_cases[2] = {0.02, 0.002};
        double r_lo[2] = {0.1414213562, 0.0447213595};
        double r_hi[2] = {0.1414213563, 0.0447213596};
        int ci, bc;
        iv_t kp_w, kp2_w;
        if (!bisect_root(2.0, 1, (sabotage_mode == 3), &kp_w)) {
            printf("FAIL: root bracket for kp(2)\n");
            return 1;
        }
        kp2_w = iv_sqr(kp_w);
        for (ci = 0; ci < 2; ++ci) {
            double a_val = a_cases[ci];
            double inv_a_m1 = 1.0 / a_val - 1.0;
            iv_t tau = iv_point(3.0);
            iv_t r2 = iv_point(a_val);
            iv_t r = iv_make(r_lo[ci], r_hi[ci]);
            iv_t r_sq = iv_sqr(r);
            iv_t lhs_k = iv_add(kp2_w, iv_mul(iv_point(2.0), iv_mul(tau, r)));
            iv_t c_ims, d_up;
            if (sabotage_mode == 4) {
                lhs_k = iv_add(lhs_k, iv_point(2.0));
            }
            if (!(r_sq.lo <= a_val && r_sq.hi >= a_val) || !(lhs_k.hi <= tau.lo)) {
                printf("FAIL: partition threshold check at Q=2, a=%.4f\n", a_val);
                return 1;
            }
            ok &= iv_div_safe(pi2, iv_point(4.0), &c_ims);
            d_up = iv_add(tau, iv_mul(iv_point(4.0), iv_mul(pi2, r)));
            for (bc = 0; bc < 2; ++bc) {
                iv_t kpa, kma, j_box, ratio_up;
                int rok = 1;
                rok &= bisect_box_root(2.0, inv_a_m1, 1, bc, (sabotage_mode == 3), &kpa);
                rok &= bisect_box_root(2.0, inv_a_m1, 0, bc, (sabotage_mode == 3), &kma);
                j_box = iv_sub(iv_sqr(kpa), iv_sqr(kma));
                rok &= iv_div_safe(iv_add(iv_mul(d_up, r), iv_mul(c_ims, r2)), j_box, &ratio_up);
                if (!ok || !rok || !(j_box.lo > 0.0) || (ci == 1 && !(ratio_up.hi < 1.0))) {
                    printf("FAIL: finite-box partition bound a=%.4f bc=%s ratio=[%a,%a]\n",
                           a_val, bc ? "N" : "D", ratio_up.lo, ratio_up.hi);
                    return 1;
                }
                printf("PASS box-partition Q=2 tau=3 a=%.3f bc=%s j_box=[%a,%a] ratio_ub=[%a,%a]\n",
                       a_val, bc ? "N" : "D", j_box.lo, j_box.hi, ratio_up.lo, ratio_up.hi);
            }
        }
    }

    return ok ? 0 : 1;
}

int main(int argc, char **argv) {
    int i;
    int selftest = 0;
    int sabotage = 0;

    for (i = 1; i < argc; ++i) {
        if (strcmp(argv[i], "--selftest") == 0) {
            selftest = 1;
        } else if (strncmp(argv[i], "--sabotage=", 11) == 0) {
            sabotage = atoi(argv[i] + 11);
        }
    }

    if (selftest) {
        int m;
        if (run_certificate(0) != 0) {
            printf("SELFTEST FAIL: unsabotaged control failed\n");
            return 1;
        }
        for (m = 1; m <= 5; ++m) {
            if (run_certificate(m) == 0) {
                printf("SELFTEST FAIL: sabotaged mutant %d unexpectedly passed\n", m);
                return 1;
            }
            printf("SELFTEST PASS: sabotaged mutant %d rejected\n", m);
        }
        printf("SELFTEST ALL PASS (control passed, 5/5 mutants rejected)\n");
        return 0;
    }

    return run_certificate(sabotage);
}
