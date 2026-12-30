# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI), Qwen (Alibaba)
Priority auditor model family: ChatGPT (OpenAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `e06aa4d` | Initial formulation, analytic proofs, Lean 4 formalization, C99 certifier, Airy witnesses, and Round 1 adversarial audit |
| 2026-12-30 | `b8cf017` | Fix C99 remainder and finite-box `j_box`, prove `C_curv(Q) > 0` for all `Q >= 2`, upgrade `Real.pi` Lean bounds, credit [AB89] Prop. 1, Round 2 audit |
| 2026-12-30 | `654242b` | Fix Section 5.2-5.4 bounds (`s < Q`, `0.564`, norm limit), Mutant 3 diagnostic, boundary suite, `Makefile`, and `lean_run.commit` |
| 2026-12-30 | `6a92c4c` | Fix `N_+` factor (`< 2.37/kappa_+`) and `C_curv(Q) > 3.94 > 0` (`Q >= 3`), Round 4 referee acceptance & priority clearance |
| 2026-12-30 | `0721d62` | Qualify Figure 1 crossings and intro asymptotic doublet energies, define `kappa_+` in abstracts, rebuild PDFs, Round 5 audit & Grok writing acceptance |

## Authorship

- Idea and mathematical direction: Michaël Perreault (with consent of all named authors).
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`ChatGPT (OpenAI)`, `Gemini (Google)`, `Grok (xAI)`, `Qwen (Alibaba)`), verified by an independent cross-family referee.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 1 (`lem:form`, form boundedness, KLMN self-adjointness, Prüfer oscillation) | cited | functional analysis / Sturm-Liouville outside core Mathlib | ChatGPT (OpenAI) |
| Theorem 1 (`thm:even`, Ashbaugh-Benguria Proposition 1 comparison specialized to symmetric $\pm a$ delta pairs and D/N strictness) | cited | ODE Wronskian integration and spectral perturbation outside Lean scope | ChatGPT (OpenAI) |
| Theorem 2 (`thm:repulsive`, $c \to +\infty$ decoupling convergence and $m_{23}$ lower bound) | new | weak $H^1$ / strong $L^2$ compactness limit outside Lean scope | ChatGPT (OpenAI) |
| Theorem 3(2)-(3) ($Q = 1/2$ scaling and interlacing at $c = -1/(2a)$, two-scale $e^{-\gamma|y|}$ decay, analytic $Q \ge 3$ lower bound on $C_{\mathrm{curv}}(Q)$) | new | matched ODE asymptotics and $L^2(\mathbb{R})$ decay outside Lean scope | ChatGPT (OpenAI) |
| Theorem 3(4) (IMS localization identity and whole-line spectral bottom $-K$) | new | distribution/Sobolev IMS partition identity in prose (algebraic wall bound and limit verified in Lean 4) | ChatGPT (OpenAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Adjacent works audited (proof bodies and intermediate estimates checked): [AB89] doi:10.1090/S0002-9939-1989-0942630-X (Proposition 1 symmetric distributional comparison); [Lav94] doi:10.1090/S0002-9939-1994-1185270-4; [Hor03] Proc. Amer. Math. Soc. 131 (2003); [AGHH05] AMS Chelsea 2005; [MS08] doi:10.1088/0143-0807/29/3/010 / arXiv:0801.1499; [AC11] arXiv:1006.1686.
- Scope note: Inspected proof bodies, comparison mechanisms, and intermediate estimates across the cited literature, confirming that Theorem 1 is cleanly credited to [AB89] Proposition 1 while Theorems 2 and 3 (open-band repulsive collapse and two-scale double-well Stark separation) have no prior overlap.
- Verdict: CLEAR
