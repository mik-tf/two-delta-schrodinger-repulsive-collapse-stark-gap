---
title: "Can two symmetric pins stabilize a quantum wire?"
description: "A plain-language introduction to the paper: symmetric walls stabilize a quantum interval against symmetric potentials, yet repulsive barriers collapse under a slight tilt while strongly attractive pairs hide a sudden collapse behind local stability."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "Can two symmetric pins stabilize a quantum wire?"
---

**Abstract.** A quantum particle trapped on a segment has a discrete ladder of allowed energies. The distance between the lowest two energies, the fundamental gap, governs how fast the system relaxes and how robustly it resists outside disturbances. For ordinary smooth confining bowls, a classical theorem guarantees that adding a bowl-shaped potential only widens this gap. This introduction explains how placing two symmetric point impurities inside the segment reverses that intuition in two contrasting ways. Repulsive pins tuned into specific interior bands force the second and third energies together, causing the gap to shrink as soon as a gentle linear electric field tilts the wire. Strongly attractive pins placed close to the midpoint pass the small-tilt curvature test twice over, yet still surrender their gap abruptly under a finite field. It accompanies the research paper that contains the complete proofs.

**Keywords.** fundamental gap; point interactions; Dirac delta potentials; Stark effect; quantum wells.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822984](https://doi.org/10.5281/zenodo.25822984). This text is licensed under CC BY 4.0.*

# The gap of a quantum wire {#sec.wire}

Imagine a single electron free to move along a straight wire of length two, running from $-1$ to $1$. In quantum mechanics, the particle behaves like a standing wave, and only certain energies $E_1 < E_2 < E_3 < \dots$ are permitted. If the ends of the wire are clamped to zero (Dirichlet boundaries), the lowest wave has one broad arch and the second wave crosses zero once in the middle. If the ends are left free to slope flat (Neumann boundaries), the lowest wave is constant and the second wave slopes once across the midpoint.

The difference $\Gamma = E_2 - E_1$ is the **fundamental gap**. When you bend the wire's background potential $V(x)$ upward near the ends while keeping it lowest at the center, you push the outer parts of the second wave harder than the middle-heavy ground wave. In 1989 Mark Ashbaugh and Rafael Benguria [AB89] and in 1994 Richard Lavine [Lav94] proved that for regular potentials on an interval, symmetric single-well or convex potentials always widen $\Gamma$ compared with the flat wire.

# Placing two symmetric pins {#sec.pins}

Now insert two identical point impurities at symmetric positions $-a$ and $+a$, modeled by Dirac delta interactions $c(\delta(x - a) + \delta(x + a))$ [AGHH05]. When $c > 0$, each pin acts as a narrow repulsive barrier that penalizes wave amplitude at $\pm a$. When $c < 0$, each pin acts as an attractive point trap that pulls the wave toward $\pm a$.

One property survives without any restriction on $a$ or $c$, following the symmetric comparison mechanism of Ashbaugh and Benguria [AB89]: if the background potential $V(x)$ is even and rises smoothly from the center toward both ends, the ground state remains concentrated closer to the origin than the first excited state, so the gap never decreases and strictly grows unless $V$ is constant. Every symmetric single-well potential remains safe.

# Why repulsive barriers collapse under a tilt {#sec.repulsive}

Suppose instead we apply a gentle linear tilt $V_t(x) = t x$, like switching on a uniform electric field across the wire. Because the unperturbed system is symmetric, the gap starts flat at $t = 0$: its first derivative vanishes, and local stability is decided by the second derivative $\Gamma''(0)$.

On a completely flat wire ($c = 0$), $\Gamma''(0)$ is strictly positive for both clamped and free ends. A single repulsive pin placed at the exact midpoint $a = 0$ also keeps $\Gamma''(0) > 0$, because the second wave already vanishes at the midpoint and feels no repulsion while the ground wave is pushed upward.

Two symmetric repulsive pins behave very differently. As $c \to +\infty$, the two pins slice the wire into three nearly isolated rooms: a central room $(-a, a)$ and two identical side rooms $(-1, -a)$ and $(a, 1)$. Whenever $a$ lies inside the open band $1/3 < a < 1/2$ for clamped ends (or $1/2 < a < 2/3$ for free ends), the lowest energy of the central room sits below the shared ground energy of the two side rooms, while the second central mode sits above it. Thus $E_2$ and $E_3$ form a nearly degenerate left-right pair separated by an exponentially shrinking tunnel splitting $E_3 - E_2 \to 0$. Switching on even an infinitesimal tilt $t$ mixes these two side rooms strongly, bending $E_2$ downward toward the lower side room while pushing $E_3$ upward, so $\Gamma''(0) \to -\infty$. Repulsive barriers can make a quantum wire unstable to the tiniest linear tilt.

# Double-well traps and the finite-tilt surprise {#sec.twoscale}

On the attractive side ($c < 0$), the curvature $\Gamma''(0)$ performs an unexpected double reversal as the pins deepen at small spacing $a \ll 1$.

![Left: repulsive barrier collapse of the gap curvature on the sampled curves inside the Dirichlet and Neumann bands. Right: scaled attractive curvature $\Gamma''(0)/a^4$ versus $q = -ca$, crossing from positive ($q = 0$) to negative before $q = 1/2$ (remaining negative at $q = 1/2$) before turning positive again near $q \approx 1.6$.](figures/fig1_curvature_regime.png){width=90%}

<!-- audio-description
Figure 1 shows two side-by-side panels on a white background. The left panel plots gap curvature Gamma''(0) against repulsive coupling c from 0 to 50 for Dirichlet a = 0.40 (solid blue) and Neumann a = 0.60 (dashed orange), both starting slightly above zero at c = 0, crossing zero, and falling steadily toward negative values across the sampled range. The right panel plots scaled curvature Gamma''(0)/a^4 on a symmetric log scale against scaled attraction q = -ca from 0 to 2.8 for Dirichlet a = 0.12 (solid blue) and a = 0.08 (dashed green), starting positive at q = 0, crossing zero before q = 1/2 into a deep negative trough around q = 0.5 to 0.6 (marked by a vertical dash-dot line), and crossing zero a second time near q = 1.6 into positive values.
-->

At $c = 0$, $\Gamma''(0) > 0$. At the intermediate scale $c = -1/(2a)$, one bound state plunges deep into negative energy while $E_2$ and $E_3$ crowd together near the first mode that vanishes at the midpoint, forcing $\Gamma''(0) < 0$. Yet if the attraction strengthens further to $c = -Q/a$ with fixed $Q \ge 2$, the two pins bind a symmetric-antisymmetric doublet at asymptotic energies $-a^{-2}\kappa_\pm^2$ separated by a tiny tunneling gap, where $-\kappa_+^2 < -\kappa_-^2 < 0$ are the two bound-state energies of the rescaled whole-line double-delta operator $-d^2/dy^2 - Q(\delta(y - 1) + \delta(y + 1))$ [MS08]. Here $E_3$ stays far above $E_2$ near zero energy, so the interaction between $E_1$ and $E_2$ dominates and pushes $\Gamma''(0)$ back above zero.

One might expect this positive curvature at $c = -Q/a$ to guarantee gap safety under tilt. In fact, it only hides a cliff. When the linear tilt reaches the finite scale $t = \tau / a^2$ with $\tau > \kappa_+^2$, the outer end of the wire at $x = -1$ drops deeper in potential energy than the double-well traps at $\pm a$. Both the lowest and second eigenstates abandon the central traps and pile into the outer corner near $x = -1$, squeezing the normalized gap ratio $\Gamma(\tau/a^2) / \Gamma(0)$ toward zero as $a \to 0$ even though the local curvature at $t = 0$ is strictly positive.

# Scope {#sec.scope}

The theorems apply to one-dimensional Schrödinger operators on $(-1, 1)$ with two symmetric Dirac delta interactions and Dirichlet or Neumann outer boundary conditions. Asymmetric point placements, nonlinear interactions, and higher-dimensional point defects lie outside the scope of this work.

# Concluding remarks {#sec.conclusion}

Two symmetric point interactions split the standard gap intuition into three distinct regimes. Even single-well backgrounds remain nondecreasing for $\Gamma$, repulsive barriers on interior bands collapse the gap curvature to $-\infty$, and strong attractive pairs pass the local curvature test while still surrendering their normalized gap ratio to a finite tilt.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark Ashbaugh and Rafael Benguria, whose optimal fundamental-gap bound in *Proceedings of the American Mathematical Society* [AB89], together with Richard Lavine's convex-gap theorem in the same journal [Lav94], is the starting point of the spectral comparison and perturbation analysis in this paper.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Even Safety, Repulsive Barrier Collapse, and Two-Scale Double-Well Stark Gap Separation for the 1D Schrödinger Operator with Two Symmetric Delta Interactions*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the complete proofs, the Lean 4 formalization, the zero-libm C99 interval certifier, and the high-precision Airy transfer-matrix checks.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[AGHH05]** S. Albeverio, F. Gesztesy, R. Høegh-Krohn, H. Holden, *Solvable Models in Quantum Mechanics*, 2nd ed., AMS Chelsea Publishing, Providence, RI, 2005.
- **[Lav94]** R. B. Lavine, *The eigenvalue gap for one-dimensional convex potentials*, Proc. Amer. Math. Soc. **121** (1994), no. 3, 815-821, doi:10.1090/S0002-9939-1994-1185270-4.
- **[MS08]** M. A. Maize, J. J. Smetanka, *The dynamic electric polarizability of a particle bound by a double delta potential*, Eur. J. Phys. **29** (2008), no. 3, 497, doi:10.1088/0143-0807/29/3/010, arXiv:0801.1499.
