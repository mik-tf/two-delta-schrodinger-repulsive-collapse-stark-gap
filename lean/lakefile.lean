import Lake
open Lake DSL

package two_delta_gap where
  leanOptions := #[⟨`autoImplicit, false⟩]

require mathlib from git "https://github.com/leanprover-community/mathlib4" @ "v4.36.0"

@[default_target] lean_lib TwoDeltaGap
