import Mathlib

namespace TwoDeltaGap

open Filter Topology

/-- Finite spectral-sum upper and lower bounds used to derive the curvature window.
For `E 1 < E 2 < E 3` and `E 3 ≤ E j` on `j ∈ Ico 3 N`, the Rayleigh-Schrodinger sums
`A = ∑ j ∈ Ico 3 N, m1 j / (E j - E 1)` and `B = ∑ j ∈ Ico 3 N, m2 j / (E j - E 2)`
satisfy `0 ≤ A ≤ U / (E 2 - E 1)` and `m2 3 / (E 3 - E 2) ≤ B ≤ V / (E 3 - E 2)`. -/
theorem spectral_sum_bounds
    (N : ℕ) (hN : 3 < N) (E m1 m2 : ℕ → ℝ)
    (h12 : E 1 < E 2) (h23 : E 2 < E 3)
    (hmono : ∀ j ∈ Finset.Ico 3 N, E 3 ≤ E j)
    (hm1_nn : ∀ j ∈ Finset.Ico 3 N, 0 ≤ m1 j)
    (hm2_nn : ∀ j ∈ Finset.Ico 3 N, 0 ≤ m2 j) :
    0 ≤ ∑ j ∈ Finset.Ico 3 N, m1 j / (E j - E 1) ∧
    (∑ j ∈ Finset.Ico 3 N, m1 j / (E j - E 1)) ≤ (∑ j ∈ Finset.Ico 3 N, m1 j) / (E 2 - E 1) ∧
    m2 3 / (E 3 - E 2) ≤ ∑ j ∈ Finset.Ico 3 N, m2 j / (E j - E 2) ∧
    (∑ j ∈ Finset.Ico 3 N, m2 j / (E j - E 2)) ≤ (∑ j ∈ Finset.Ico 3 N, m2 j) / (E 3 - E 2) := by
  set J := E 2 - E 1
  set L := E 3 - E 2
  set A := ∑ j ∈ Finset.Ico 3 N, m1 j / (E j - E 1)
  set B := ∑ j ∈ Finset.Ico 3 N, m2 j / (E j - E 2)
  set U := ∑ j ∈ Finset.Ico 3 N, m1 j
  set V := ∑ j ∈ Finset.Ico 3 N, m2 j
  have hJ : 0 < J := sub_pos.mpr h12
  have hL : 0 < L := sub_pos.mpr h23
  have h3_mem : 3 ∈ Finset.Ico 3 N := Finset.mem_Ico.mpr ⟨le_rfl, hN⟩
  have hA_nn : 0 ≤ A := by
    apply Finset.sum_nonneg
    intro j hj
    have hden : 0 < E j - E 1 := by linarith [hmono j hj]
    exact div_nonneg (hm1_nn j hj) (le_of_lt hden)
  have hA_ub : A ≤ U / J := by
    rw [Finset.sum_div]
    apply Finset.sum_le_sum
    intro j hj
    exact div_le_div_of_nonneg_left (hm1_nn j hj) hJ (by linarith [hmono j hj])
  have hB_lb : m2 3 / L ≤ B := by
    have hterm : ∀ j ∈ Finset.Ico 3 N, 0 ≤ m2 j / (E j - E 2) := by
      intro j hj
      have hden : 0 < E j - E 2 := by linarith [hmono j hj]
      exact div_nonneg (hm2_nn j hj) (le_of_lt hden)
    exact Finset.single_le_sum hterm h3_mem
  have hB_ub : B ≤ V / L := by
    rw [Finset.sum_div]
    apply Finset.sum_le_sum
    intro j hj
    exact div_le_div_of_nonneg_left (hm2_nn j hj) hL (by linarith [hmono j hj])
  exact ⟨hA_nn, hA_ub, hB_lb, hB_ub⟩

/-- Spectral-sum curvature window for `J'' = 4 * m / J - 2 * B + 2 * A`. -/
theorem pair_curvature_window
    (J L m n U V A B : ℝ)
    (hJ : 0 < J) (hL : 0 < L)
    (hm : 0 ≤ m) (hm1 : m ≤ 1) (hn : 0 ≤ n)
    (hA : 0 ≤ A) (hAU : A ≤ U / J) (hBn : n / L ≤ B) (hBV : B ≤ V / L) :
    (2 * m * L > V * J → 4 * m / J - 2 * B + 2 * A > 0) ∧
    (n * J > (2 + U) * L → 4 * m / J - 2 * B + 2 * A < 0) := by
  have _ := hm
  have _ := hn
  constructor
  · intro hpos
    have h1 : 4 * m / J - 2 * (V / L) ≤ 4 * m / J - 2 * B + 2 * A := by linarith
    have h2 : 0 < 4 * m / J - 2 * (V / L) := by
      have hnum : 0 < 2 * (2 * m * L - V * J) := by linarith
      have hden : 0 < J * L := mul_pos hJ hL
      have hid : 4 * m / J - 2 * (V / L) = 2 * (2 * m * L - V * J) / (J * L) := by
        field_simp
        ring
      rw [hid]
      exact div_pos hnum hden
    linarith
  · intro hneg
    have h1 : 4 * m / J - 2 * B + 2 * A ≤ 4 * (1 : ℝ) / J - 2 * (n / L) + 2 * (U / J) := by
      have h4m : 4 * m / J ≤ 4 * (1 : ℝ) / J := by
        exact div_le_div_of_nonneg_right (by linarith) (le_of_lt hJ)
      linarith
    have h2 : 4 * (1 : ℝ) / J - 2 * (n / L) + 2 * (U / J) < 0 := by
      have hnum : 2 * ((2 + U) * L - n * J) < 0 := by linarith
      have hden : 0 < J * L := mul_pos hJ hL
      have hid : 4 * (1 : ℝ) / J - 2 * (n / L) + 2 * (U / J) =
          2 * ((2 + U) * L - n * J) / (J * L) := by
        field_simp
        ring
      rw [hid]
      exact div_neg_of_neg_of_pos hnum hden
    linarith

/-- Intermediate Value Theorem root separation on `(-Q / a, 0)` from alternating signs
at `-Q / a`, `-1 / (2 * a)`, and `0`. -/
theorem two_negative_zeros
    (f : ℝ → ℝ) (Q a : ℝ) (hQ : 1 < Q) (ha : 0 < a)
    (hf : ContinuousOn f (Set.Icc (-Q / a) 0))
    (h0 : 0 < f 0) (hm : f (-1 / (2 * a)) < 0) (hq : 0 < f (-Q / a)) :
    ∃ c1 ∈ Set.Ioo (-Q / a) (-1 / (2 * a)),
    ∃ c2 ∈ Set.Ioo (-1 / (2 * a)) 0, f c1 = 0 ∧ f c2 = 0 := by
  have hlt1 : -Q / a < -1 / (2 * a) := by
    have h2a : 0 < 2 * a := by positivity
    rw [div_lt_div_iff₀ ha h2a]
    nlinarith
  have hlt2 : -1 / (2 * a) < 0 := by
    exact div_neg_of_neg_of_pos (by norm_num) (by positivity)
  have hsub1 : Set.Icc (-Q / a) (-1 / (2 * a)) ⊆ Set.Icc (-Q / a) 0 :=
    Set.Icc_subset_Icc_right (le_of_lt hlt2)
  have hsub2 : Set.Icc (-1 / (2 * a)) 0 ⊆ Set.Icc (-Q / a) 0 :=
    Set.Icc_subset_Icc_left (le_of_lt hlt1)
  have hiv1 : (0 : ℝ) ∈ Set.Icc (f (-1 / (2 * a))) (f (-Q / a)) := ⟨le_of_lt hm, le_of_lt hq⟩
  obtain ⟨c1, hc1_mem, hc1_eq⟩ :=
    intermediate_value_Icc' (le_of_lt hlt1) (hf.mono hsub1) hiv1
  have hiv2 : (0 : ℝ) ∈ Set.Icc (f (-1 / (2 * a))) (f 0) := ⟨le_of_lt hm, le_of_lt h0⟩
  obtain ⟨c2, hc2_mem, hc2_eq⟩ :=
    intermediate_value_Icc (le_of_lt hlt2) (hf.mono hsub2) hiv2
  have hc1_left : -Q / a < c1 := by
    rcases eq_or_lt_of_le hc1_mem.1 with h_eq | h_lt
    · exfalso; linarith [h_eq ▸ hc1_eq]
    · exact h_lt
  have hc1_right : c1 < -1 / (2 * a) := by
    rcases eq_or_lt_of_le hc1_mem.2 with h_eq | h_lt
    · exfalso; linarith [h_eq ▸ hc1_eq]
    · exact h_lt
  have hc2_left : -1 / (2 * a) < c2 := by
    rcases eq_or_lt_of_le hc2_mem.1 with h_eq | h_lt
    · exfalso; linarith [h_eq ▸ hc2_eq]
    · exact h_lt
  have hc2_right : c2 < 0 := by
    rcases eq_or_lt_of_le hc2_mem.2 with h_eq | h_lt
    · exfalso; linarith [h_eq ▸ hc2_eq]
    · exact h_lt
  exact ⟨c1, ⟨hc1_left, hc1_right⟩, c2, ⟨hc2_left, hc2_right⟩, hc1_eq, hc2_eq⟩

/-- Two-scale partition-of-unity wall bound on the scaled gap ratio `(E2 - E1) / j0`. -/
theorem wall_partition_bound
    (s t K tau r C D j0 E1 E2 : ℝ)
    (hs : 0 ≤ s) (ht : 0 ≤ t) (hst : s + t = 1) (hr : 0 < r) (hj0 : 0 < j0)
    (hK : K + 2 * tau * r ≤ tau)
    (hE1 : (-K - 2 * tau * r) * s - tau * t - C * r ^ 2 ≤ E1)
    (hE2 : E2 ≤ -tau + D * r) :
    (E2 - E1) / j0 ≤ (D * r + C * r ^ 2) / j0 := by
  have _ := hr
  have _ := ht
  have hs1 : (-tau) * s ≤ (-K - 2 * tau * r) * s := by
    exact mul_le_mul_of_nonneg_right (by linarith) hs
  have hE1_lb : -tau - C * r ^ 2 ≤ E1 := by
    have hsum : (-tau) * s - tau * t = -tau := by
      calc
        (-tau) * s - tau * t = -tau * (s + t) := by ring
        _ = -tau * 1 := by rw [hst]
        _ = -tau := by ring
    linarith
  have hgap : E2 - E1 ≤ D * r + C * r ^ 2 := by linarith
  exact div_le_div_of_nonneg_right hgap (le_of_lt hj0)

/-- The partition-of-unity upper envelope `(D * r + C * r^2) / j0` vanishes as `r → 0`. -/
theorem wall_partition_tendsto (C D j0 : ℝ) (hj0 : 0 < j0) :
    Tendsto (fun r : ℝ => (D * r + C * r ^ 2) / j0) (𝓝 0) (𝓝 0) := by
  have _ := hj0
  have hcont : Continuous (fun r : ℝ => (D * r + C * r ^ 2) / j0) := by fun_prop
  have h0 : (D * (0 : ℝ) + C * (0 : ℝ) ^ 2) / j0 = 0 := by ring
  simpa [h0] using (hcont.continuousAt (x := (0 : ℝ))).tendsto

/-- Exponential splitting positivity for the two-scale double-well bound states:
`2 * kp = Q * (1 + exp (-2 * kp))` and `2 * km = Q * (1 - exp (-2 * km))` imply `0 < kp^2 - km^2`. -/
theorem two_scale_splitting_pos
    (Q kp km : ℝ) (hQ : 0 < Q) (hkp : 0 < kp) (hkm : 0 < km)
    (hp : 2 * kp = Q * (1 + Real.exp (-2 * kp)))
    (hm : 2 * km = Q * (1 - Real.exp (-2 * km))) :
    0 < kp ^ 2 - km ^ 2 := by
  have hep : 0 < Real.exp (-2 * kp) := Real.exp_pos _
  have hem : 0 < Real.exp (-2 * km) := Real.exp_pos _
  have hlt : km < kp := by nlinarith
  nlinarith

/-- Analytic `c = 0` Dirichlet curvature lower bound using `3.1415 < π < 3.1416`: `> 0.0243`. -/
theorem c0_dirichlet_curvature_pos (pi : ℝ) (hpi_lo : 3.1415 < pi) (hpi_hi : pi < 3.1416) :
    (0.0243 : ℝ) < 4 * (32 / (9 * pi ^ 2)) ^ 2 / (3 * pi ^ 2 / 4) -
        2 * (1 / 3 - 1 / (2 * pi ^ 2)) / (5 * pi ^ 2 / 4) := by
  have hpi : 0 < pi := by linarith
  have hpi2_lo : (3.1415 : ℝ) ^ 2 < pi ^ 2 := by nlinarith
  have hpi2_hi : pi ^ 2 < (3.1416 : ℝ) ^ 2 := by nlinarith
  have hpi4_hi : pi ^ 4 < (3.1416 : ℝ) ^ 4 := by nlinarith
  have hpi6_hi : pi ^ 6 < (3.1416 : ℝ) ^ 6 := by nlinarith
  have hdiv : 16384 / (243 * pi ^ 6) - 8 * (1 / 3 - 1 / (2 * pi ^ 2)) / (5 * pi ^ 2) - 0.0243 =
      (16384 * 5 - 8 * 243 * (pi ^ 4 / 3 - pi ^ 2 / 2) - 0.0243 * 1215 * pi ^ 6) / (1215 * pi ^ 6) := by
    field_simp
    ring
  have hnorm : 4 * (32 / (9 * pi ^ 2)) ^ 2 / (3 * pi ^ 2 / 4) -
      2 * (1 / 3 - 1 / (2 * pi ^ 2)) / (5 * pi ^ 2 / 4) - 0.0243 =
      16384 / (243 * pi ^ 6) - 8 * (1 / 3 - 1 / (2 * pi ^ 2)) / (5 * pi ^ 2) - 0.0243 := by
    field_simp
    ring
  rw [← sub_pos, hnorm, hdiv]
  apply div_pos
  · linarith
  · positivity

/-- Analytic `c = 0` Neumann curvature lower bound using `3.1415 < π < 3.1416`: `> 0.3877`. -/
theorem c0_neumann_curvature_pos (pi : ℝ) (hpi_lo : 3.1415 < pi) (hpi_hi : pi < 3.1416) :
    (0.3877 : ℝ) < 4 * (32 / pi ^ 4) / (pi ^ 2 / 4) -
        2 * (1 / 3 + 2 / pi ^ 2) / (3 * pi ^ 2 / 4) := by
  have hpi : 0 < pi := by linarith
  have hpi2_lo : (3.1415 : ℝ) ^ 2 < pi ^ 2 := by nlinarith
  have hpi2_hi : pi ^ 2 < (3.1416 : ℝ) ^ 2 := by nlinarith
  have hpi4_hi : pi ^ 4 < (3.1416 : ℝ) ^ 4 := by nlinarith
  have hpi6_hi : pi ^ 6 < (3.1416 : ℝ) ^ 6 := by nlinarith
  have hnorm : 4 * (32 / pi ^ 4) / (pi ^ 2 / 4) -
      2 * (1 / 3 + 2 / pi ^ 2) / (3 * pi ^ 2 / 4) - 0.3877 =
      (1536 - 8 * (pi ^ 4 / 3 + 2 * pi ^ 2) - 0.3877 * 3 * pi ^ 6) / (3 * pi ^ 6) := by
    field_simp
    ring
  rw [← sub_pos, hnorm]
  apply div_pos
  · linarith
  · positivity

/-- Concrete instantiation of the `c = 0` Dirichlet curvature lower bound at `Real.pi`. -/
theorem c0_dirichlet_real_pi_bound :
    (0.0243 : ℝ) < 4 * (32 / (9 * Real.pi ^ 2)) ^ 2 / (3 * Real.pi ^ 2 / 4) -
        2 * (1 / 3 - 1 / (2 * Real.pi ^ 2)) / (5 * Real.pi ^ 2 / 4) :=
  c0_dirichlet_curvature_pos Real.pi Real.pi_gt_d4 Real.pi_lt_d4

/-- Concrete instantiation of the `c = 0` Neumann curvature lower bound at `Real.pi`. -/
theorem c0_neumann_real_pi_bound :
    (0.3877 : ℝ) < 4 * (32 / Real.pi ^ 4) / (Real.pi ^ 2 / 4) -
        2 * (1 / 3 + 2 / Real.pi ^ 2) / (3 * Real.pi ^ 2 / 4) :=
  c0_neumann_curvature_pos Real.pi Real.pi_gt_d4 Real.pi_lt_d4

end TwoDeltaGap
