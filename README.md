# Even Safety, Repulsive Barrier Collapse, and Two-Scale Double-Well Stark Gap Separation for the 1D Schrödinger Operator with Two Symmetric Delta Interactions

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822984.svg)](https://doi.org/10.5281/zenodo.25822984)

Archived at [doi:10.5281/zenodo.25822984](https://doi.org/10.5281/zenodo.25822984).

We study the fundamental spectral gap $\Gamma(V; a, c) = E_2 - E_1$ of the one-dimensional Schrödinger operator $H_{a,c,V} = -d^2/dx^2 + V(x) + c(\delta(x - a) + \delta(x + a))$ on $L^2(-1, 1)$ with $a \in (0, 1)$, $c \in \mathbb{R}$, and Dirichlet or Neumann outer boundary conditions.

## Main results

- **Universal even safety.** Specializing the single-crossing comparison theorem of Ashbaugh and Benguria to symmetric point pairs, for every $a \in (0, 1)$, every $c \in \mathbb{R}$, both Dirichlet and Neumann boundary conditions, and every continuous even potential $V$ nondecreasing on $[0, 1]$, $\Gamma(V; a, c) \ge \Gamma(0; a, c)$, strict unless $V$ is constant.
- **Repulsive barrier collapse.** Under linear tilt $V_t(x) = tx$, letting $c \to +\infty$ on the open interior bands $1/3 < a < 1/2$ (Dirichlet) and $1/2 < a < 2/3$ (Neumann) forces $E_3 - E_2 \to 0$ with $|m_{23}|$ bounded below, driving $\Gamma''(0) \to -\infty$ and breaking convex gap safety.
- **Two-scale attractive reversal and finite-tilt separation.** For $c = -Q/a$ with fixed $Q \ge 2$ and $a \downarrow 0$, $\Gamma''(0)$ changes sign at least twice on $(-Q/a, 0)$ (positive at $c = 0$, negative at $c = -1/(2a)$, and positive at $c = -Q/a$), yet for any fixed $Q > 1$ and $\tau > \kappa_+^2$ the finite tilt $t = \tau/a^2$ drives the normalized gap ratio $\Gamma(\tau/a^2)/\Gamma(0) \to 0$ by partition-of-unity wall bounds.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `two-delta-schrodinger-repulsive-collapse-stark-gap.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (`lean/TwoDeltaGap/Core.lean`, zero `sorry`) plus `lean/Challenge.lean` statement file |
| `code/` | zero-libm C99 interval certifier, 50-digit working-precision Airy checks, and figure script |
| `figures/` | the two figures, as PDF and PNG |
| `results/` | outputs of the checks, C99 parity log, boundary scan, and Lean build |
| `PROVENANCE.md` | how the paper was made and unformalized-prose inventory |

## Verification

```
make check      # 50-digit working-precision asymptotic, witness, and boundary checks
make c99        # zero-libm C99 certifier (-O0 == -O2 == UBSan+ASan, FMA=0, --selftest 5/5)
make figures    # redraws the figures
make pdf        # builds paper and intro PDFs with mdtexpdf
make lean       # builds TwoDeltaGap in Lean 4 and runs AxiomsCheck + leanchecker
```

## Cite as

Michaël Perreault, *Even Safety, Repulsive Barrier Collapse, and Two-Scale Double-Well Stark Gap Separation for the 1D Schrödinger Operator with Two Symmetric Delta Interactions*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
