import Mathlib

namespace TwoDeltaGap

open Filter Topology

theorem spectral_sum_bounds
    (N : ℕ) (hN : 3 < N) (E m1 m2 : ℕ → ℝ)
    (h12 : E 1 < E 2) (h23 : E 2 < E 3)
    (hmono : ∀ j ∈ Finset.Ico 3 N, E 3 ≤ E j)
    (hm1_nn : ∀ j ∈ Finset.Ico 3 N, 0 ≤ m1 j)
    (hm2_nn : ∀ j ∈ Finset.Ico 3 N, 0 ≤ m2 j) :
    0 ≤ ∑ j ∈ Finset.Ico 3 N, m1 j / (E j - E 1) ∧
    (∑ j ∈ Finset.Ico 3 N, m1 j / (E j - E 1)) ≤ (∑ j ∈ Finset.Ico 3 N, m1 j) / (E 2 - E 1) ∧
    m2 3 / (E 3 - E 2) ≤ ∑ j ∈ Finset.Ico 3 N, m2 j / (E j - E 2) ∧
    (∑ j ∈ Finset.Ico 3 N, m2 j / (E j - E 2)) ≤ (∑ j ∈ Finset.Ico 3 N, m2 j) / (E 3 - E 2) := by sorry

theorem pair_curvature_window
    (J L m n U V A B : ℝ)
    (hJ : 0 < J) (hL : 0 < L)
    (hm : 0 ≤ m) (hm1 : m ≤ 1) (hn : 0 ≤ n)
    (hA : 0 ≤ A) (hAU : A ≤ U / J) (hBn : n / L ≤ B) (hBV : B ≤ V / L) :
    (2 * m * L > V * J → 4 * m / J - 2 * B + 2 * A > 0) ∧
    (n * J > (2 + U) * L → 4 * m / J - 2 * B + 2 * A < 0) := by sorry

theorem two_negative_zeros
    (f : ℝ → ℝ) (Q a : ℝ) (hQ : 1 < Q) (ha : 0 < a)
    (hf : ContinuousOn f (Set.Icc (-Q / a) 0))
    (h0 : 0 < f 0) (hm : f (-1 / (2 * a)) < 0) (hq : 0 < f (-Q / a)) :
    ∃ c1 ∈ Set.Ioo (-Q / a) (-1 / (2 * a)),
    ∃ c2 ∈ Set.Ioo (-1 / (2 * a)) 0, f c1 = 0 ∧ f c2 = 0 := by sorry

theorem wall_partition_bound
    (s t K tau r C D j0 E1 E2 : ℝ)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hst : s + t = 1) (hr : 0 < r) (hj0 : 0 < j0)
    (hK : K + 2 * tau * r ≤ tau)
    (hE1 : (-K - 2 * tau * r) * s - tau * t - C * r ^ 2 ≤ E1)
    (hE2 : E2 ≤ -tau + D * r) :
    (E2 - E1) / j0 ≤ (D * r + C * r ^ 2) / j0 := by sorry

theorem wall_partition_tendsto (C D j0 : ℝ) (hj0 : 0 < j0) :
    Tendsto (fun r : ℝ => (D * r + C * r ^ 2) / j0) (𝓝 0) (𝓝 0) := by sorry

theorem two_scale_splitting_pos
    (Q kp km : ℝ) (hQ : 0 < Q) (hkp : 0 < kp) (hkm : 0 < km)
    (hp : 2 * kp = Q * (1 + Real.exp (-2 * kp)))
    (hm : 2 * km = Q * (1 - Real.exp (-2 * km))) :
    0 < kp ^ 2 - km ^ 2 := by sorry

theorem c0_dirichlet_curvature_pos (pi : ℝ) (hpi_lo : 3.1415 < pi) (hpi_hi : pi < 3.1416) :
    (0.0243 : ℝ) < 4 * (32 / (9 * pi ^ 2)) ^ 2 / (3 * pi ^ 2 / 4) -
        2 * (1 / 3 - 1 / (2 * pi ^ 2)) / (5 * pi ^ 2 / 4) := by sorry

theorem c0_neumann_curvature_pos (pi : ℝ) (hpi_lo : 3.1415 < pi) (hpi_hi : pi < 3.1416) :
    (0.3877 : ℝ) < 4 * (32 / pi ^ 4) / (pi ^ 2 / 4) -
        2 * (1 / 3 + 2 / pi ^ 2) / (3 * pi ^ 2 / 4) := by sorry

theorem c0_dirichlet_real_pi_bound :
    (0.0243 : ℝ) < 4 * (32 / (9 * Real.pi ^ 2)) ^ 2 / (3 * Real.pi ^ 2 / 4) -
        2 * (1 / 3 - 1 / (2 * Real.pi ^ 2)) / (5 * Real.pi ^ 2 / 4) := by sorry

theorem c0_neumann_real_pi_bound :
    (0.3877 : ℝ) < 4 * (32 / Real.pi ^ 4) / (Real.pi ^ 2 / 4) -
        2 * (1 / 3 + 2 / Real.pi ^ 2) / (3 * Real.pi ^ 2 / 4) := by sorry

end TwoDeltaGap
