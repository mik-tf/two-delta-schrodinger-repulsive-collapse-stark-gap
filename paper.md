---
title: "Even Safety, Repulsive Barrier Collapse, and Two-Scale Double-Well Stark Gap Separation for the 1D Schrödinger Operator with Two Symmetric Delta Interactions"
description: "We prove universal even-potential gap safety, repulsive-barrier curvature collapse on open interior bands, and two-scale double-well Stark separation with positive local curvature and finite-tilt gap crash for the 1D Schrodinger operator with two symmetric Dirac delta interactions."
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
header_title: "Two symmetric delta interactions and the fundamental gap"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We investigate the fundamental spectral gap $\Gamma(V; a, c) = E_2 - E_1$ of the self-adjoint one-dimensional Schrödinger operator $H_{a,c,V} = -d^2/dx^2 + V(x) + c(\delta(x - a) + \delta(x + a))$ on $L^2(-1, 1)$ with $a \in (0, 1)$, $c \in \mathbb{R}$, and either Dirichlet (`D`) or Neumann (`N`) outer boundary conditions. First, by specializing the single-crossing comparison theorem of Ashbaugh and Benguria [AB89] to symmetric point pairs, we verify universal even gap safety $\Gamma(V; a, c) \ge \Gamma(0; a, c)$ for all $a \in (0, 1)$, $c \in \mathbb{R}$, and continuous even potentials $V$ nondecreasing on $[0, 1]$ (strict unless $V$ is constant). Second, under linear tilt $V_t(x) = tx$, letting $c \to +\infty$ on the open interior bands $1/3 < a < 1/2$ (`D`) and $1/2 < a < 2/3$ (`N`) forces $E_3 - E_2 \to 0$ with $|m_{23}|$ bounded below, driving $\Gamma''(0) \to -\infty$ and breaking convex gap safety for repulsive point pairs. Third, in the two-scale attractive regime $c = -Q/a$ ($Q \ge 2$, $a \downarrow 0$), $\Gamma''(0)$ changes sign at least twice on $(-Q/a, 0)$ (positive at $c = 0$, negative at $c = -1/(2a)$, and positive at $c = -Q/a$ via double-well Stark repulsion), yet finite tilt $t = \tau/a^2$ ($\tau > \kappa_+^2$, where $-\kappa_+^2$ is the ground energy of $-d^2/dy^2 - Q(\delta(y-1)+\delta(y+1))$ on $\mathbb{R}$) drives $\Gamma(\tau/a^2)/\Gamma(0) \to 0$ via partition-of-unity wall bounds without numerical sign oracles. The analytic arguments are accompanied by Lean 4 proofs, a zero-libm C99 directed-rounding certifier, and high-precision Airy transfer-matrix witnesses.

**Keywords.** fundamental gap, point interactions, Dirac delta potentials, Stark effect, spectral stability, Sturm-Liouville theory.

**MSC 2020.** 34L15 (primary); 34B24, 47E05, 81Q10 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822984](https://doi.org/10.5281/zenodo.25822984). Research paper. The text is licensed under CC BY 4.0; the accompanying code is MIT-licensed.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Motivation and setting {#sec.motivation}

For regular one-dimensional Schrödinger operators $-d^2/dx^2 + V(x)$ on a bounded interval with Dirichlet or Neumann boundary conditions, the fundamental spectral gap $\Gamma(V) = E_2 - E_1$ is minimized at the constant potential among symmetric single-well potentials by the theorem of Ashbaugh and Benguria [AB89] (whose Proposition 1 and accompanying discussion already cover symmetric distributional backgrounds) and among all convex potentials by Lavine's theorem [Lav94] (see also Horváth [Hor03] for single-well generalizations and Andrews and Clutterbuck [AC11] for the higher-dimensional fundamental gap theorem).

This paper examines how symmetric point interactions alter convex and single-well gap stability. Specifically, for $a \in (0, 1)$, coupling strength $c \in \mathbb{R}$, and real potential $V \in C([-1, 1])$, we consider the operator
$$H_{a,c,V} = -\frac{d^2}{dx^2} + V(x) + c\big(\delta(x - a) + \delta(x + a)\big) \quad \text{on } L^2(-1, 1), \tag{1}$$
with either Dirichlet (`D`, $u(\pm 1) = 0$) or Neumann (`N`, $u'(\pm 1) = 0$) outer boundary conditions. Whole-line double-delta Hamiltonians and their point-interaction resolvent formulas are treated in Albeverio, Gesztesy, Høegh-Krohn, and Holden [AGHH05], and whole-line electric polarizability for two delta wells is computed by Maize and Smetanka [MS08]. On the bounded interval $[-1, 1]$, using the Ashbaugh-Benguria symmetric baseline, we ask which features of convex gap safety survive two symmetric delta interactions and where local curvature $\Gamma''(0)$ under linear tilt $V_t(x) = t x$ fails to predict finite-tilt stability.

Whereas a single repulsive delta barrier at the midpoint $a = 0$ vanishes on the odd first excited state $u_2$ and only raises the even ground state $u_1$, two symmetric barriers at $\pm a$ couple directly to the outer modes. This creates an unexpected failure on the repulsive side ($c \to +\infty$) as well as a two-scale double-well separation on the attractive side ($c = -Q/a$, $a \downarrow 0$).

## Main results {#sec.results}

Let $E_1 < E_2 < E_3 < \dots$ be the simple eigenvalues of $H_{a,c,V}$ with $L^2(-1, 1)$-normalized real eigenfunctions $\{u_j\}_{j \ge 1}$, fundamental gap $\Gamma(V; a, c) = E_2 - E_1$, and dipole matrix elements $m_{ij} = \langle u_i, x u_j \rangle$ at $V = 0$. Under linear tilt $V_t(x) = t x$, denote $J(t) = \Gamma(tx; a, c)$ and $J = J(0)$.

```{=latex}
\begin{theorem}[Universal even safety]\label{thm:even}
```

For every $a \in (0, 1)$, every $c \in \mathbb{R}$, both Dirichlet (`D`) and Neumann (`N`) outer boundary conditions, and every continuous even potential $V(-x) = V(x)$ that is nondecreasing on $[0, 1]$,
$$\Gamma(V; a, c) \ge \Gamma(0; a, c),$$
with strict inequality unless $V$ is constant on $[-1, 1]$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.even
label: PROVED
-->

In contrast to symmetric single-well perturbations, antisymmetric linear tilts $V_t(x) = t x$ can collapse the gap on open bands of interior placements even when the delta interactions are purely repulsive ($c > 0$).

```{=latex}
\begin{theorem}[Repulsive barrier collapse]\label{thm:repulsive}
```

Assume $V_t(x) = t x$. Fix $a$ in the open interior band
$$\frac{1}{3} < a < \frac{1}{2} \quad (\text{Dirichlet}) \qquad \text{or} \qquad \frac{1}{2} < a < \frac{2}{3} \quad (\text{Neumann}).$$
Then as $c \to +\infty$, $E_3(c) - E_2(c) \to 0^+$ while $J(0) = E_2(c) - E_1(c)$ converges to a positive limit and $|m_{23}(c)|$ remains bounded below by $a > 0$. Consequently,
$$\Gamma''(0) = \left.\frac{d^2}{dt^2}\Gamma(t x; a, c)\right|_{t=0} \longrightarrow -\infty \qquad (c \to +\infty).$$
In particular, repulsive symmetric point pairs on these open bands violate convex gap safety under linear tilt.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.repulsive
label: PROVED
-->

On the attractive side ($c < 0$), local second-order stability under linear tilt can change sign twice and still fail completely at finite tilt. For $Q > 1$, let $\kappa_+(Q) > \kappa_-(Q) > 0$ be the unique positive roots of
$$2\kappa_\pm = Q\big(1 \pm e^{-2\kappa_\pm}\big). \tag{2}$$
These determine the asymptotic scaled bound-state levels $-a^{-2}\kappa_\pm^2$ of $H_{a, -Q/a, 0}$.

```{=latex}
\begin{theorem}[Two-scale attractive curvature reversal and Stark gap separation]\label{thm:twoscale}
```

Under linear tilt $V_t(x) = t x$ with either `D` or `N` outer boundary conditions:
1. At $c = 0$, $\Gamma''(0) > 0$ (explicitly $\Gamma''(0) > 0.0243$ for `D` and $\Gamma''(0) > 0.3877$ for `N`).
2. Along $c = -1/(2a)$, as $a \downarrow 0$, $E_1$ diverges as $-\Theta(a^{-2})$ while $E_2, E_3$ both converge to the lowest Dirichlet-at-$0$ outer eigenvalue on $(0, 1)$, forcing $E_3 - E_2 \to 0^+$ with $|m_{23}|$ bounded below and hence $\Gamma''(0) \to -\infty$.
3. Along $c = -Q/a$ for every fixed $Q \ge 2$ (and in particular every sufficiently large fixed $Q > 1$) and all sufficiently small $a > 0$, $\Gamma''(0) > 0$. Consequently, for each sufficiently small $a > 0$, $c \mapsto \Gamma''(0)$ changes sign at least twice on $[-Q/a, 0]$ and vanishes at least twice in $(-Q/a, 0)$.
4. For every fixed $Q > 1$ (including all $Q \ge 2$) and every fixed $\tau > \kappa_+(Q)^2$, under the finite tilt $t = \tau / a^2$,
$$\frac{\Gamma(\tau/a^2; a, -Q/a)}{\Gamma(0; a, -Q/a)} \longrightarrow 0 \qquad (a \downarrow 0).$$

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.twoscale
label: PROVED
-->

Theorem \ref{thm:twoscale} gives a purely analytic local-vs-finite-tilt separation without relying on numerical sign oracles: for small $a$ and large $Q$, the local curvature at $t = 0$ is strictly positive while the finite-tilt gap collapses relative to the untilted gap.

# Operator domain, nodal order, and perturbation identities {#sec.prelim}

## Quadratic form and simplicity {#sec.form}

Let $\mathcal{H} = L^2(-1, 1)$ and let $\mathcal{V}_{\mathrm{D}} = H_0^1(-1, 1)$ or $\mathcal{V}_{\mathrm{N}} = H^1(-1, 1)$ denote the Dirichlet or Neumann form domain. For $a \in (0, 1)$, $c \in \mathbb{R}$, and $V \in C([-1, 1])$, define the quadratic form on $\mathcal{V} \in \{\mathcal{V}_{\mathrm{D}}, \mathcal{V}_{\mathrm{N}}\}$ by
$$q_{a,c,V}[u] = \int_{-1}^1 \big(|u'(x)|^2 + V(x)|u(x)|^2\big)\,dx + c\big(|u(a)|^2 + |u(-a)|^2\big). \tag{3}$$

```{=latex}
\begin{lemma}[Form boundedness and spectral simplicity]\label{lem:form}
```

For every fixed $a \in (0, 1)$, $c \in \mathbb{R}$, and $V \in C([-1, 1])$, point evaluation at $\pm a$ has relative form bound zero with respect to $\int_{-1}^1 |u'|^2\,dx$. Hence $q_{a,c,V}$ is closed and bounded below, defining a self-adjoint operator $H_{a,c,V}$ with compact resolvent and simple eigenvalues $E_1 < E_2 < E_3 < \dots \to +\infty$, which for fixed $a \in (0, 1)$ and $V$ depend real-analytically on $(c, t)$ under $V_t(x) = tx$. Its domain $\mathcal{D}(H_{a,c,V})$ consists of functions $u \in \mathcal{V} \cap H^2((-1, 1) \setminus \{-a, a\})$ satisfying the outer boundary condition (`D` or `N`) and the derivative jump condition
$$u'(\pm a^+) - u'(\pm a^-) = c\, u(\pm a). \tag{4}$$
Furthermore, the $j$-th eigenfunction $u_j$ has exactly $j - 1$ simple zeros in $(-1, 1)$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.form
label: PROVED
-->

*Proof.* On any subinterval $I \subset (-1, 1)$ of length $\ell = \min(a, 1-a) > 0$ containing $a$, the fundamental theorem of calculus and Cauchy-Schwarz yield, for every $\varepsilon \in (0, \ell)$,
$$|u(a)|^2 \le \frac{2}{\varepsilon}\int_{I}|u|^2\,dx + \varepsilon \int_I |u'|^2\,dx,$$
and identically at $-a$. Thus the delta boundary term is infinitesimally form-bounded with respect to $\|u'\|^2$, so $q_{a,c,V}$ is closed and bounded below by the KLMN theorem [Kat95]. Compactness of the resolvent follows from the compact embedding $H^1(-1, 1) \hookrightarrow L^2(-1, 1)$. Standard integration by parts on $(-1, -a)$, $(-a, a)$, and $(a, 1)$ characterizes $\mathcal{D}(H_{a,c,V})$ and (4). Because Cauchy data $(u(-1), u'(-1))$ at $x = -1$ propagate uniquely across each subinterval and via the unimodular jump matrix $\begin{pmatrix} 1 & 0 \\ c & 1 \end{pmatrix}$ across $\pm a$, every eigenspace is one-dimensional. Writing $(u, u') = \rho(\sin\theta, \cos\theta)$ in Prüfer coordinates, the jump map $(u, u') \mapsto (u, u' + c u)$ across $\pm a$ leaves $\cot\theta$ shifted by $c$ while keeping $\sin\theta$ nonzero with unchanged sign, so each open strip $(k\pi, (k+1)\pi)$ is invariant whenever $u(\pm a) \ne 0$; at any zero ($\theta \equiv 0 \pmod{\pi}$), $u = 0$ eliminates the jump (4) and $\theta$ crosses continuously with $\theta' = \cos^2\theta + (E - V)\sin^2\theta = 1 > 0$. Standard Sturm oscillation then gives $j - 1$ simple interior zeros for $u_j$, and for fixed $a$ and $V$ Kato's analytic perturbation theory on a common form domain [Kat95] gives real-analyticity of $(E_j, u_j)$ in $(c, t)$. $\square$

## Curvature formula under linear tilt {#sec.curvature}

Now fix $V_t(x) = t x$ and let $E_j(t)$ be the $j$-th eigenvalue of $H_{a,c,tx}$ with $J(t) = E_2(t) - E_1(t)$ and $J = J(0)$. At $t = 0$, $H_{a,c,0}$ commutes with spatial reflection $u(x) \mapsto u(-x)$, so each eigenfunction $u_j$ has definite parity and $m_{jj} = \langle u_j, x u_j \rangle = 0$. Consequently $E_j'(0) = 0$, and second-order Rayleigh-Schrödinger perturbation theory [Kat95] gives
$$E_j''(0) = -2 \sum_{k \ne j} \frac{|m_{jk}|^2}{E_k - E_j}, \qquad m_{jk} = \langle u_j, x u_k \rangle.$$
Subtracting $E_1''(0)$ from $E_2''(0)$ yields the exact gap curvature identity
$$J''(0) = \frac{4|m_{12}|^2}{J} - 2 \sum_{j \ge 3} \frac{|m_{2j}|^2}{E_j - E_2} + 2 \sum_{j \ge 3} \frac{|m_{1j}|^2}{E_j - E_1}. \tag{5}$$

```{=latex}
\begin{lemma}[Curvature window]\label{lem:window}
```

Let $L = E_3 - E_2 > 0$, $m = |m_{12}|^2 \le 1$, $n = |m_{23}|^2$, $\Sigma_1 = \sum_{j \ge 3} |m_{1j}|^2 \le 1$, and $\Sigma_2 = \sum_{j \ge 3} |m_{2j}|^2 \le 1$. Then
$$\frac{4 m}{J} - \frac{2 \Sigma_2}{L} \le J''(0) \le \frac{4 + 2 \Sigma_1}{J} - \frac{2 n}{L}. \tag{6}$$
In particular, $2 m L > \Sigma_2 J$ implies $J''(0) > 0$, while $n J > (2 + \Sigma_1) L$ implies $J''(0) < 0$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.window
label: PROVED
-->

*Proof.* Set $A = \sum_{j \ge 3} |m_{1j}|^2/(E_j - E_1)$ and $B = \sum_{j \ge 3} |m_{2j}|^2/(E_j - E_2)$. Since $E_j \ge E_3 > E_2 > E_1$ for all $j \ge 3$, term-by-term comparison gives $0 \le A \le \Sigma_1/J$ and $n/L \le B \le \Sigma_2/L$. Because $|x| \le 1$ on $[-1, 1]$ and $\{u_j\}$ is a complete orthonormal basis with $m_{11} = m_{22} = 0$, Parseval's identity gives $m + \Sigma_1 = \|x u_1\|^2 \le 1$ and $m + \Sigma_2 = \|x u_2\|^2 \le 1$, so $m \le 1$, $\Sigma_1 \le 1$, and $\Sigma_2 \le 1$. Substituting these bounds into (5) yields (6) and the two sign criteria directly. $\square$

# Proof of universal even safety {#sec.even}

*Proof of Theorem \ref{thm:even}.* Following the symmetric single-crossing comparison method of Ashbaugh and Benguria [AB89, Proposition 1], adapted here to the distributional jump at $\pm a$ for both outer boundary conditions, let $V$ be continuous, even, and nondecreasing on $[0, 1]$. For each $s \in [0, 1]$, the potential $sV$ is even, so the eigenfunctions $u_1(\cdot; s)$ and $u_2(\cdot; s)$ of $H_{a,c,sV}$ have definite parity. By Lemma \ref{lem:form}, $u_1$ has no zeros in $(-1, 1)$, so $u_1$ is even; within this proof we renormalize on the half interval so that $u_1 > 0$ on $(-1, 1)$ with $\int_0^1 u_1^2\,dx = 1$. Likewise $u_2$ has exactly one zero in $(-1, 1)$; an even eigenfunction cannot have an odd number of interior zeros (nonzero zeros pair up, and $u_2(0) = u_2'(0) = 0$ forces $u_2 \equiv 0$), so $u_2$ is odd with $u_2(0) = 0$, $u_2 > 0$ on $(0, 1)$, and half-interval norm $\int_0^1 u_2^2\,dx = 1$.

Define the Wronskian $W(x) = u_1(x) u_2'(x) - u_1'(x) u_2(x)$ on $[0, 1]$. Across $x = a$, both $u_1$ and $u_2$ are continuous and satisfy (4), so
$$W(a^+) - W(a^-) = u_1(a)\big(c u_2(a)\big) - \big(c u_1(a)\big)u_2(a) = 0.$$
Thus $W$ is continuous on $[0, 1]$ and $C^1$ on $[0, 1] \setminus \{a\}$, with derivative
$$W'(x) = u_1(x) u_2''(x) - u_1''(x) u_2(x) = -\big(E_2(s) - E_1(s)\big)u_1(x) u_2(x) = -\Gamma(sV; a, c)\,u_1(x) u_2(x) < 0$$
on $(0, 1) \setminus \{a\}$. At $x = 1$, either $u_1(1) = u_2(1) = 0$ (`D`) or $u_1'(1) = u_2'(1) = 0$ (`N`), so $W(1) = 0$ in both cases. Integrating backward from $1$ gives
$$W(x) = \Gamma(sV; a, c) \int_x^1 u_1(y) u_2(y)\,dy > 0 \qquad \text{for all } x \in [0, 1).$$
Consequently, on $(0, 1)$,
$$\frac{d}{dx}\left(\frac{u_2(x)}{u_1(x)}\right) = \frac{W(x)}{u_1(x)^2} > 0,$$
so $u_2 / u_1$ is strictly increasing on $(0, 1)$ (note $u_1 > 0$ on $[0, 1)$ and $u_2(0) = 0$). Since $\int_0^1 u_1^2\,dx = \int_0^1 u_2^2\,dx = 1$, the continuous difference $u_2^2 - u_1^2 = u_1^2((u_2/u_1)^2 - 1)$ cannot retain one sign on $(0, 1)$, so there is a unique crossing point $x_0 = x_0(s) \in (0, 1)$ such that $u_2(x)^2 - u_1(x)^2 < 0$ on $(0, x_0)$ and $u_2(x)^2 - u_1(x)^2 > 0$ on $(x_0, 1)$.

By the Feynman-Hellmann theorem, $s \mapsto \Gamma(sV; a, c)$ is smooth on $[0, 1]$ with derivative
$$\frac{d}{ds}\Gamma(sV; a, c) = \int_0^1 V(x)\big(u_2(x; s)^2 - u_1(x; s)^2\big)\,dx = \int_0^1 \big(V(x) - V(x_0)\big)\big(u_2(x; s)^2 - u_1(x; s)^2\big)\,dx,$$
where we used $\int_0^1 (u_2^2 - u_1^2)\,dx = 0$. Since $V$ is nondecreasing on $[0, 1]$, $(V(x) - V(x_0))(u_2^2 - u_1^2) \ge 0$ everywhere on $[0, 1]$. Integrating over $s \in [0, 1]$ yields $\Gamma(V; a, c) \ge \Gamma(0; a, c)$. If $V$ is nonconstant and continuous on $[0, 1]$, then for every $s \in [0, 1]$ either $V(0) < V(x_0(s))$ or $V(x_0(s)) < V(1)$, making the integrand strictly positive on a nondegenerate subinterval; hence $\Gamma(V; a, c) > \Gamma(0; a, c)$. $\square$

# Repulsive barrier collapse on open interior bands {#sec.repulsive}

*Proof of Theorem \ref{thm:repulsive}.* Consider $H_{a,c,0}$ for $c > 0$. As $c$ increases, the quadratic form $q_{a,c,0}$ increases monotonically on $\mathcal{V}$ and converges pointwise on $\mathcal{V}_0 := \{u \in \mathcal{V} : u(\pm a) = 0\}$ to the decoupled Dirichlet form $q_\infty[u] = \int_{-1}^1 |u'(x)|^2\,dx$.
Thus $q_\infty$ is the decoupled Dirichlet form on $(-1, -a) \cup (-a, a) \cup (a, 1)$ with Dirichlet conditions at $\pm a$ and outer `D` or `N` conditions at $\pm 1$. On the central well $(-a, a)$, the first two Dirichlet eigenvalues are
$$\mu_1^{\mathrm{cen}} = \frac{\pi^2}{4a^2} \quad (\text{even}), \qquad \mu_2^{\mathrm{cen}} = \frac{\pi^2}{a^2} \quad (\text{odd}).$$
On each outer interval $(-1, -a)$ and $(a, 1)$ of length $1 - a$, the ground Dirichlet-outer eigenvalue (forming a symmetric-antisymmetric doublet of multiplicity two) is
$$\mu_1^{\mathrm{out}} = \begin{cases} \dfrac{\pi^2}{(1 - a)^2} & \text{(D)}, \\[10pt] \dfrac{\pi^2}{4(1 - a)^2} & \text{(N)}. \end{cases}$$
Ordering $\mu_1^{\mathrm{cen}} < \mu_1^{\mathrm{out}} < \mu_2^{\mathrm{cen}}$ holds if and only if
$$\frac{1}{2a} < \frac{1}{1 - a} < \frac{1}{a} \iff \frac{1}{3} < a < \frac{1}{2} \quad \text{(D)},$$
$$\frac{1}{2a} < \frac{1}{2(1 - a)} < \frac{1}{a} \iff \frac{1}{2} < a < \frac{2}{3} \quad \text{(N)}.$$

Assume $a$ lies in the corresponding open band. By min-max using $c$-independent test functions in $\mathcal{V}_0$, we have $E_j(c) \le \mu_j^{\mathrm{dec}}$ for every $j \ge 1$ and $c > 0$, where $\mu_1^{\mathrm{dec}} = \mu_1^{\mathrm{cen}}$, $\mu_2^{\mathrm{dec}} = \mu_3^{\mathrm{dec}} = \mu_1^{\mathrm{out}}$, and $\mu_4^{\mathrm{dec}} = \min(\mu_2^{\mathrm{cen}}, \mu_2^{\mathrm{out}}) > \mu_1^{\mathrm{out}}$. By monotonicity of $c \mapsto E_j(c)$, each limit $\bar{E}_j = \lim_{c \to +\infty} E_j(c) \le \mu_j^{\mathrm{dec}}$ exists, and the corresponding normalized eigenfunctions $u_j(\cdot; c)$ satisfy
$$\|u_j'(\cdot; c)\|_{L^2}^2 + c\big(|u_j(a; c)|^2 + |u_j(-a; c)|^2\big) = E_j(c) \le \mu_j^{\mathrm{dec}}.$$
Hence $\{u_j(\cdot; c)\}_{c > 0}$ is bounded in $H^1(-1, 1)$ with $u_j(\pm a; c) = O(c^{-1/2}) \to 0$. Along any sequence $c_k \to +\infty$, passing to a subsequence yields weak $H^1$ convergence (hence pointwise convergence at $\pm a$ so $\bar{u}_j \in \mathcal{V}_0$) and strong $L^2$ convergence $u_j(\cdot; c_k) \to \bar{u}_j$ ($j = 1, 2, 3$) preserving orthonormality $\langle \bar{u}_i, \bar{u}_j \rangle = \delta_{ij}$, with weak lower semicontinuity giving $q_\infty[\bar{u}_j] \le \bar{E}_j$. Applying successive variational min-max in $\mathcal{V}_0$, first $\bar{E}_1 \ge \mu_1^{\mathrm{dec}}$ (hence $\bar{E}_1 = \mu_1^{\mathrm{dec}}$), then $\bar{u}_2, \bar{u}_3 \perp \bar{u}_1$ forces $q_\infty[\bar{u}_j] \ge \mu_1^{\mathrm{out}}$ ($j = 2, 3$) alongside $\bar{E}_j \le \mu_1^{\mathrm{out}}$, so $\bar{E}_2 = \bar{E}_3 = \mu_1^{\mathrm{out}}$ and $\bar{u}_1, \bar{u}_2, \bar{u}_3$ span the decoupled ground and first-excited eigenspaces. Consequently,
$$E_1(c) \longrightarrow \mu_1^{\mathrm{cen}}, \qquad E_2(c), E_3(c) \longrightarrow \mu_1^{\mathrm{out}}, \qquad E_3(c) - E_2(c) \longrightarrow 0^+,$$
and $J(0) = E_2(c) - E_1(c) \to \mu_1^{\mathrm{out}} - \mu_1^{\mathrm{cen}} > 0$.

Furthermore, because $u_j$ has $j - 1$ simple interior zeros for every finite $c$ (Lemma \ref{lem:form}), $u_2(\cdot; c)$ is odd and $u_3(\cdot; c)$ is even for all $c$ (as in Section \ref{sec.even}, parity passes to the strong $L^2$ limit). Since the first outer ground state $\phi_R$ on $(a, 1)$ (extended by $0$ to $[-1, a]$, with $\phi_L(x) = \phi_R(-x)$) is simple, $\bar{u}_2$ and $\bar{u}_3$ coincide up to overall signs with
$$\bar{u}_2 = \pm\frac{1}{\sqrt{2}}\big(\phi_R(x) - \phi_L(x)\big), \qquad \bar{u}_3 = \pm\frac{1}{\sqrt{2}}\big(\phi_R(x) + \phi_L(x)\big).$$
Since $\phi_R$ and $\phi_L$ have disjoint supports $[a, 1]$ and $[-1, -a]$ and every convergent subsequence has the same absolute limit, strong $L^2$ convergence gives
$$|m_{23}(c)| = |\langle u_2, x u_3 \rangle| \longrightarrow \frac{1}{2}\left|\int_{-1}^1 x\big(\phi_R(x)^2 - \phi_L(x)^2\big)\,dx\right| = \int_a^1 x\,\phi_R(x)^2\,dx > a > 0,$$
so $|m_{23}(c)| > a$ holds for all sufficiently large $c$. Since $\Sigma_1 \le 1$, Lemma \ref{lem:window} gives
$$\Gamma''(0) \le \frac{6}{J(0)} - \frac{2|m_{23}(c)|^2}{E_3(c) - E_2(c)}. \tag{7}$$
As $c \to +\infty$, the first term remains bounded while $2|m_{23}(c)|^2/(E_3(c) - E_2(c)) \to +\infty$, proving $\Gamma''(0) \to -\infty$. $\square$

# Two-scale attractive reversal and Stark gap separation {#sec.twoscale}

## Free curvature at zero coupling {#sec.c0}

*Proof of Theorem \ref{thm:twoscale}(1).* At $c = 0$ and $t = 0$, the exact Dirichlet eigenstates on $[-1, 1]$ are $u_j(x) = \sin(j\pi(x+1)/2)$ with $E_j = j^2\pi^2/4$. Direct integration gives $J = 3\pi^2/4$, $E_3 - E_2 = 5\pi^2/4$, $|m_{12}| = 32/(9\pi^2)$, and $\|x u_2\|^2 = 1/3 - 1/(2\pi^2)$. Using Lemma \ref{lem:window} with $\Sigma_2 \le \|x u_2\|^2$,
$$\Gamma''_{\mathrm{D}}(0) \ge \frac{4\big(32/(9\pi^2)\big)^2}{3\pi^2/4} - \frac{2\big(1/3 - 1/(2\pi^2)\big)}{5\pi^2/4} = \frac{16384}{243\pi^6} - \frac{8}{5\pi^2}\left(\frac{1}{3} - \frac{1}{2\pi^2}\right) > 0.0243 > 0.$$
Similarly, for Neumann (`N`), $u_1(x) = 1/\sqrt{2}$, $u_2(x) = \sin(\pi x/2)$, $E_1 = 0$, $E_2 = \pi^2/4$, and $E_3 = \pi^2$, giving $J = \pi^2/4$, $E_3 - E_2 = 3\pi^2/4$, $|m_{12}| = 4\sqrt{2}/\pi^2$, and $\|x u_2\|^2 = 1/3 + 2/\pi^2$, so
$$\Gamma''_{\mathrm{N}}(0) \ge \frac{512}{\pi^6} - \frac{8}{3\pi^2}\left(\frac{1}{3} + \frac{2}{\pi^2}\right) > 0.3877 > 0.$$
Both quantitative lower bounds ($> 0.0243$ and $> 0.3877$) are formally verified at `Real.pi` in Lean 4 and enclosed by the C99 interval certifier. $\square$

## Intermediate attraction scale $c = -1/(2a)$ {#sec.halfscale}

*Proof of Theorem \ref{thm:twoscale}(2).* Fix $c = -1/(2a)$ and let $a \downarrow 0$. On the odd sector ($u(0) = 0$), Cauchy-Schwarz gives $|u(a)|^2 = |\int_0^a u'(x)\,dx|^2 \le a \int_0^a |u'(x)|^2\,dx$, so
$$q_{a,-1/(2a),0}[u] = 2\left(\int_0^1 |u'|^2\,dx - \frac{1}{2a}|u(a)|^2\right) \ge \int_0^1 |u'|^2\,dx \ge 0.$$
Thus the odd channel has no negative eigenvalues for any $a \in (0, 1)$. On the even sector ($u'(0) = 0$), the delta interaction at $x = a$ is a rank-one form perturbation of $-d^2/dx^2$ on $(0, 1)$ and therefore creates at most one negative eigenvalue. Under the scaling $x = a y$, $a^2 H_{a,-1/(2a),0}$ corresponds to $Q = 1/2$ in the even matching equation (9) below; since $2\kappa/(1 + e^{-2\kappa})$ increases strictly on $(0, \infty)$ from $0$ to $\infty$, the limit equation $2\kappa = \frac{1}{2}(1 + e^{-2\kappa})$ has a unique positive simple root $\kappa_0 > 0$, forcing $a^2 E_1^{\mathrm{even}}(a) \to -\kappa_0^2 < 0$ and hence $E_1^{\mathrm{even}}(a) = -\Theta(a^{-2}) \to -\infty$.

Now examine bounded energy windows $[-M, M]$ via matching at $x = a$. Let $v_E$ be the unique solution of $-v'' = E v$ on $[0, 1]$ satisfying the outer boundary condition at $x = 1$ ($v_E(1) = 0, v_E'(1) = -1$ for `D`; $v_E(1) = 1, v_E'(1) = 0$ for `N`), and write $k = \sqrt{E}$ (analytically continued across $E = 0$). Matching the inner even solution $\cos(k x)$ across the jump $c = -1/(2a)$ requires
$$v_E'(a) = \left(-\frac{1}{2a} - k\tan(k a)\right) v_E(a) \iff v_E(a) + 2a\,v_E'(a) + 2a k \tan(k a)\,v_E(a) = 0.$$
Matching the inner odd solution $\sin(k x)/k$ across $c = -1/(2a)$ requires
$$v_E'(a) = \left(-\frac{1}{2a} + k\cot(k a)\right) v_E(a) \iff \big(2a k \cot(k a) - 1\big)v_E(a) - 2a\,v_E'(a) = 0.$$
Since $2a k \tan(ka) = O(a^2)$ and $2a k \cot(ka) - 1 = 1 + O(a^2)$ uniformly in $C^1$ on compact energy windows $[-M, M]$, both matching equations converge in $C^1([-M, M])$ as $a \downarrow 0$ to $v_E(0) = 0$, whose lowest simple root is the first Dirichlet-at-$0$ eigenvalue on $(0, 1)$:
$$\mu_1^{\mathrm{dir0}} = \begin{cases} \pi^2 & \text{(D, }\phi_0(x) = \sqrt{2}\sin(\pi x)\text{)}, \\ \pi^2/4 & \text{(N, }\phi_0(x) = \sqrt{2}\sin(\pi x/2)\text{)}. \end{cases}$$
By rank-one eigenvalue interlacing with the $c = 0$ spectrum (strict for small $a$ because the lowest free even eigenfunctions do not vanish at $a$), $E_2^{\mathrm{even}}(a) \in (E_1^{\mathrm{even}}(0), E_2^{\mathrm{even}}(0))$, while $E_1^{\mathrm{odd}}(a) \in (0, E_1^{\mathrm{odd}}(0)]$. Since $\mu_1^{\mathrm{dir0}}$ is the unique root of $v_E(0) = 0$ in those compact windows, both $E_2^{\mathrm{even}}(a)$ and $E_1^{\mathrm{odd}}(a)$ converge to $\mu_1^{\mathrm{dir0}}$ as $a \downarrow 0$. Because $u_2$ is odd ($E_1^{\mathrm{odd}}$) and $u_3$ is even ($E_2^{\mathrm{even}}$) once $E_1^{\mathrm{even}} < 0$, $\{E_2(a), E_3(a)\} = \{E_1^{\mathrm{odd}}(a), E_2^{\mathrm{even}}(a)\}$ satisfies $E_3(a) - E_2(a) \to 0^+$ while $J(0) = E_2(a) - E_1(a) = \Theta(a^{-2}) \to +\infty$.

On $[a, 1]$, writing $u_j = A_j v_{E_j}$ where $\|u_j\|_{L^2(a, 1)} \le 1/\sqrt{2}$ and $\|v_{E_j}\|_{L^2(a, 1)} \to \|v_{\mu_1^{\mathrm{dir0}}}\|_{L^2(0, 1)} > 0$ implies boundedness of $A_j$ and of $u_j'(a) = A_j v_{E_j}'(a)$. From the matching equations, $u_j(a) = O(a)$ so $\int_0^a |u_j|^2\,dx \to 0$, and on $[a, 1]$ we obtain $u_j|_{(a, 1)} \to \pm \phi_0/\sqrt{2}$ in $L^2$. Accounting for parity ($u_2$ odd, $u_3$ even) gives full-interval limits $u_2(x) \to \pm \mathrm{sgn}(x)\phi_0(|x|)/\sqrt{2}$ and $u_3(x) \to \pm \phi_0(|x|)/\sqrt{2}$, so
$$|m_{23}(a)| \longrightarrow \int_0^1 x\,\phi_0(x)^2\,dx = \begin{cases} 1/2 & \text{(D)}, \\ 1/2 + 2/\pi^2 & \text{(N)}, \end{cases}$$
which is strictly positive in both cases. By Lemma \ref{lem:window}, $\Gamma''(0) \le 6/J(0) - 2|m_{23}(a)|^2/(E_3(a) - E_2(a)) \to -\infty$ as $a \downarrow 0$. $\square$

## Two-scale positive curvature at $c = -Q/a$ {#sec.twoscale_curv}

*Proof of Theorem \ref{thm:twoscale}(3).* Set $c = -Q/a$ with fixed $Q > 1$ and rescale $x = a y$ on $y \in (-1/a, 1/a)$, defining $\tilde{H}_{\mathrm{sc}}(t) = a^2 H_{a, -Q/a, t x} = -d^2/dy^2 - Q(\delta(y-1) + \delta(y+1)) + (t a^3) y$ with outer `D` or `N` conditions at $\pm 1/a$. At $t = 0$, the eigenvalues satisfy $E_j = a^{-2}\tilde{E}_j$, and since $\tilde{t} = t a^3$, the tilt curvatures satisfy
$$\Gamma''(0) = a^4 \tilde{J}''(0). \tag{8}$$
For negative scaled energies $\tilde{E} = -\kappa^2 < 0$ ($\kappa > 0$), matching $\cosh(\kappa y)$ (even) and $\sinh(\kappa y)$ (odd) on $[0, 1]$ to the exterior solutions $\sinh(\kappa(1/a - y))$ (`D`) or $\cosh(\kappa(1/a - y))$ (`N`) on $[1, 1/a]$ across the jump $-Q$ yields
$$\kappa\big(\tanh\kappa + \theta_{a,\mathrm{bc}}(\kappa)\big) = Q \quad (\text{even}), \qquad \kappa\big(\coth\kappa + \theta_{a,\mathrm{bc}}(\kappa)\big) = Q \quad (\text{odd}), \tag{9}$$
where $\theta_{a,\mathrm{D}}(\kappa) = \coth(\kappa(1/a - 1))$ and $\theta_{a,\mathrm{N}}(\kappa) = \tanh(\kappa(1/a - 1))$. As $a \downarrow 0$, $\theta_{a,\mathrm{bc}}(\kappa) \to 1$ locally uniformly on $(0, \infty)$, so (9) converges to $2\kappa_\pm = Q(1 \pm e^{-2\kappa_\pm})$, i.e., equation (2). Because $2\kappa/(1 - e^{-2\kappa})$ increases strictly from $1$ to $\infty$ on $(0, \infty)$ while $2\kappa/(1 + e^{-2\kappa})$ increases strictly from $0$ to $\infty$, for $Q > 1$ both simple roots $\kappa_+(Q) > \kappa_-(Q) > 0$ exist uniquely; hence $\tilde{E}_1(a) \to -\kappa_+(Q)^2$ and $\tilde{E}_2(a) \to -\kappa_-(Q)^2$. Since $\tilde{H}_{\mathrm{sc}}(0)$ is a rank-two perturbation of $-d^2/dy^2 \ge 0$, it has at most two negative eigenvalues, forcing $\tilde{E}_3(a) \ge 0$ and therefore $\tilde{E}_3(a) - \tilde{E}_2(a) \ge |\tilde{E}_2(a)| \to \kappa_-(Q)^2 > 0$.

For any fixed $\gamma \in (0, \kappa_-(Q))$, since the finite-box exponents satisfy $\sqrt{|\tilde{E}_j(a)|} \to \kappa_\pm(Q) > \gamma$, the explicit exterior hyperbolic solutions provide uniform exponential decay $|\tilde{u}_j(y)| \le C_\gamma e^{-\gamma|y|}$ ($j = 1, 2$), so $\tilde{u}_1(y), \tilde{u}_2(y)$ converge in $L^2(\mathbb{R})$ (extended by $0$ outside $(-1/a, 1/a)$) and with respect to weighted polynomial moments to the whole-line double-well bound states
$$\psi_\pm(y) = N_\pm^{-1/2}\big(e^{-\kappa_\pm|y - 1|} \pm e^{-\kappa_\pm|y + 1|}\big), \qquad N_\pm = \frac{2}{\kappa_\pm} \pm 2\left(2 + \frac{1}{\kappa_\pm}\right)e^{-2\kappa_\pm}. \tag{10}$$
Consequently, $\tilde{m}_{12}(a) = \langle \tilde{u}_1, y \tilde{u}_2 \rangle \to m_\infty(Q) := \langle \psi_+, y \psi_- \rangle$ and $\|y \tilde{u}_2\|^2 \to M_{2,\infty}(Q) := \|y \psi_-\|^2$. Writing $j_\infty(Q) = \kappa_+(Q)^2 - \kappa_-(Q)^2 > 0$ and applying Lemma \ref{lem:window} in the $y$-coordinate with $\tilde{L} = \tilde{E}_3 - \tilde{E}_2 \ge |\tilde{E}_2|$ and $\tilde{\Sigma}_2 \le \|y \tilde{u}_2\|^2$ gives
$$\liminf_{a \downarrow 0} \tilde{J}''(0) \ge C_{\mathrm{curv}}(Q) := \frac{4 m_\infty(Q)^2}{j_\infty(Q)} - \frac{2 M_{2,\infty}(Q)}{\kappa_-(Q)^2}. \tag{11}$$

We prove $C_{\mathrm{curv}}(Q) > 0$ for every real $Q \ge 2$ in two steps. First, for all real $Q \ge 3$: differentiating (2) gives $\kappa_\pm'(Q) > 0$, while $2(1.41) = 2.82 < 3(1 - e^{-2.82})$ and $2(1.56) = 3.12 < 3(1 + e^{-3.12})$ imply $\kappa_-(Q) \ge \kappa_-(3) > 1.41$ and $\kappa_+(Q) \ge \kappa_+(3) > 1.56$. Setting $s = \kappa_+ + \kappa_-$ and $d = \kappa_+ - \kappa_-$, (2) gives $\kappa_- \ge \frac{Q}{2}(1 - e^{-2.82}) > 0.469 Q$, $\kappa_+ \le \frac{Q}{2}(1 + e^{-3.12}) < 0.525 Q$, and $2s = Q(2 + e^{-2\kappa_+} - e^{-2\kappa_-}) < 2Q$ (since $\kappa_+ > \kappa_-$), so $s \in (2.97, Q)$ and $d = \frac{Q}{2}(e^{-2\kappa_+} + e^{-2\kappa_-}) < Q e^{-0.938 Q}$. Since $Q \mapsto Q e^{-0.938 Q}$ and $Q \mapsto Q^2 e^{-0.938 Q}$ decrease on $[3, \infty)$, every $Q \ge 3$ satisfies $d \le 3 e^{-2.814} < 0.180$ and $j_\infty = s d < Q^2 e^{-0.938 Q} \le 9 e^{-2.814} < 0.540$. Expanding the exact cross moment $M_{+-} = N_+^{1/2} N_-^{1/2} m_\infty(Q)$,
$$M_{+-} = \frac{4}{s} - 2\left[\big(e^{-2\kappa_-} - e^{-2\kappa_+}\big)\left(\frac{1}{s} + \frac{1}{s^2}\right) + \frac{2 e^{-s}(d\cosh d - \sinh d)}{d^2}\right],$$
where the power-series bound $0 \le d\cosh d - \sinh d = \sum_{m=1}^\infty \frac{2m}{(2m+1)!} d^{2m+1} \le \frac{1}{3}d^3 \cosh d$ and $2d = 2 Q e^{-s}\cosh d$ give $\frac{2 e^{-s}(d\cosh d - \sinh d)}{d^2} \le \frac{2 d^2}{3 Q}$. Thus $s M_{+-} > 4 - 2(e^{-2.82}(1 + 1/2.97) + \frac{2}{3}(0.180)^2) > 3.79$. Since $N_+ \le \frac{2}{\kappa_+}(1 + 4.12 e^{-3.12}) < \frac{2.37}{\kappa_+}$, $N_- < \frac{2}{\kappa_-}$, and $\frac{4\kappa_+\kappa_-}{s^2} = 1 - \frac{d^2}{s^2} > 0.996$, we obtain $\frac{4 m_\infty^2}{j_\infty} > \frac{3.79^2}{4.74 \cdot 0.540}\cdot 0.996 > 5.58$. Meanwhile on $(0, \infty)$, $(e^{-\kappa_-|y-1|} - e^{-\kappa_-(y+1)})^2 \le e^{-2\kappa_-|y-1|}$ gives $M_2 = N_- M_{2,\infty} < \frac{2}{\kappa_-}(1 + \frac{1}{2\kappa_-^2})$, and $(2x+1)e^{-2x}$ decreasing gives $N_- > \frac{2}{\kappa_-}(1 - 3.82 e^{-2.82}) > \frac{1.54}{\kappa_-}$, so $\frac{2 M_{2,\infty}}{\kappa_-^2} < \frac{2(1 + 1/(2\cdot 1.41^2))}{0.77\cdot 1.41^2} < 1.64$. Hence $C_{\mathrm{curv}}(Q) > 5.58 - 1.64 = 3.94 > 0$ for every $Q \ge 3$ (and indeed $C_{\mathrm{curv}}(Q) \sim 4 e^Q/Q^2 \to +\infty$ as $Q \to +\infty$). Second, for all real $Q \in [2, 3]$, the C99 directed-rounding interval certifier covers $[2, 3]$ in $200$ monotone subintervals $[2 + k/200, 2 + (k+1)/200]$ via $\kappa_\pm(Q) \in [\kappa_\pm(Q_{\mathrm{lo}}), \kappa_\pm(Q_{\mathrm{hi}})]$ and certifies $C_{\mathrm{curv}}(Q) > 0.564 > 0$ everywhere on $[2, 3]$ (with $C_{\mathrm{curv}}(2) > 1.202$). For any fixed $Q \ge 2$ and all sufficiently small $a > 0$, (8) and (11) give $\Gamma''(0) > 0$ at $c = -Q/a$.

Finally, for each fixed $Q \ge 2$ and sufficiently small $a > 0$, $c \mapsto \Gamma''(0)$ is continuous and real-analytic on $[-Q/a, 0]$ (Lemma \ref{lem:form}), taking values $> 0$ at $c = 0$, $< 0$ at $c = -1/(2a)$, and $> 0$ at $c = -Q/a$. By the intermediate value theorem, $\Gamma''(0)$ changes sign twice on $[-Q/a, 0]$ and vanishes at least once in $(-Q/a, -1/(2a))$ and at least once in $(-1/(2a), 0)$. $\square$

## Partition-of-unity Stark crash at $t = \tau/a^2$ {#sec.wall}

*Proof of Theorem \ref{thm:twoscale}(4).* Fix any $Q > 1$ and $\tau > \kappa_+(Q)^2$. Set $r = \sqrt{a}$, and restrict to small $a > 0$ so that $a < r < 2r < 1 - r < 1$ and $K + 2\tau r \le \tau$, where $K := \kappa_+(Q)^2$. Returning to the original spatial coordinate $x \in (-1, 1)$, let $\tilde{H}_{\mathrm{wall}}(\tau/a^2) = a^2 H_{a, -Q/a, (\tau/a^2)x}$ with quadratic form $\tilde{q}[u] = a^2\|u'\|^2 + \tau\int_{-1}^1 x|u|^2\,dx - Qa(|u(a)|^2 + |u(-a)|^2)$. First construct a two-dimensional trial subspace on $(-1, -1 + r)$ via the normalized Dirichlet modes $\phi_k(x) = \sqrt{2/r}\sin(k\pi(x+1)/r)$ ($k = 1, 2$) extended by zero. Since $-1 + r < -a$, every $v = b_1\phi_1 + b_2\phi_2$ with $b_1^2 + b_2^2 = 1$ lies in $H_0^1(-1, 1) \subset \mathcal{V}$, vanishes at $\pm a$, and satisfies
$$\tilde{q}[v] = a^2\left(b_1^2\frac{\pi^2}{r^2} + b_2^2\frac{4\pi^2}{r^2}\right) + \tau\int_{-1}^{-1+r} x |v|^2\,dx \le 4\pi^2 r^2 + (-\tau + \tau r) \le -\tau + D r, \quad D := \tau + 4\pi^2.$$
By the min-max principle on the quadratic form, $\tilde{E}_2(\tau/a^2) \le \sup_{\|v\|=1,\,v\in\mathrm{span}\{\phi_1,\phi_2\}} \tilde{q}[v] \le -\tau + D r$.

For the lower bound on $\tilde{E}_1(\tau/a^2)$, introduce the $W^{1,\infty}(\mathbb{R})$ quadratic partition of unity $\eta_1^2 + \eta_2^2 = 1$ with $\eta_1(x) = 1$ for $|x| \le r$, $\eta_1(x) = 0$ for $|x| \ge 2r$, and
$$\eta_1(x) = \cos\!\left(\frac{\pi(|x| - r)}{2r}\right), \qquad \eta_2(x) = \sin\!\left(\frac{\pi(|x| - r)}{2r}\right) \qquad (r \le |x| \le 2r).$$
For any normalized $u \in \mathcal{V}$, since $\eta_1 \eta_1' + \eta_2 \eta_2' = 0$ almost everywhere and $|\eta_1'|^2 + |\eta_2'|^2 = \frac{\pi^2}{4r^2}\mathbf{1}_{r \le |x| \le 2r}$, the IMS localization identity holds:
$$\tilde{q}[u] = q_{\mathrm{in}}[\eta_1 u] + q_{\mathrm{out}}[\eta_2 u] - a^2 \int_{-1}^1 \big(|\eta_1'|^2 + |\eta_2'|^2\big)|u|^2\,dx.$$
Let $s = \|\eta_1 u\|_{L^2}^2$ and $\sigma = \|\eta_2 u\|_{L^2}^2$, so $s, \sigma \ge 0$ and $s + \sigma = 1$. The localization error is bounded above by $a^2 \frac{\pi^2}{4r^2}\|u\|^2 = \frac{\pi^2}{4} r^2 =: C r^2$. Extending $\eta_1 u$ by zero to $\mathbb{R}$ (note $2r < 1$) and using $\tau x \ge -2\tau r$ on $\mathrm{supp}(\eta_1) \subset [-2r, 2r]$, the rescaled whole-line operator $-\partial_y^2 - Q(\delta(y-1) + \delta(y+1))$ has spectrum $[0, \infty) \cup \{-\kappa_+^2, -\kappa_-^2\}$ with ground energy $-K = -\kappa_+(Q)^2$, so
$$q_{\mathrm{in}}[\eta_1 u] \ge (-K - 2\tau r) s.$$
Because $\mathrm{supp}(\eta_2) \subset \{|x| \ge r\}$ and $r > a$, $\eta_2 u$ vanishes at $\pm a$, so the delta terms drop out of $q_{\mathrm{out}}[\eta_2 u]$ and $\tau x \ge -\tau$ yields $q_{\mathrm{out}}[\eta_2 u] \ge -\tau \sigma$. Combining all three pieces gives, uniformly for every normalized $u \in \mathcal{V}$,
$$\tilde{q}[u] \ge (-K - 2\tau r) s - \tau \sigma - C r^2 \ge -\tau - C r^2,$$
where the last step uses $K + 2\tau r \le \tau$ and $s + \sigma = 1$; taking the infimum over $u$ yields $\tilde{E}_1(\tau/a^2) \ge -\tau - C r^2$. Since $\tilde{J}(0) \to j_\infty(Q) > 0$, we have $\tilde{J}(0) \ge j_0 := j_\infty(Q)/2 > 0$ for all small $a$. Dividing by $\tilde{J}(0)$ yields
$$\frac{\Gamma(\tau/a^2; a, -Q/a)}{\Gamma(0; a, -Q/a)} = \frac{\tilde{E}_2(\tau/a^2) - \tilde{E}_1(\tau/a^2)}{\tilde{J}(0)} \le \frac{D r + C r^2}{j_0} \longrightarrow 0 \qquad (r = \sqrt{a} \downarrow 0),$$
proving asymptotic collapse of the normalized gap ratio (while the unscaled gap is $o(a^{-2})$). $\square$

![Left: repulsive curvature collapse of $\Gamma''(0)$ on the sampled curves inside the interior bands ($D$ at $a=0.40$, $N$ at $a=0.60$). Right: scaled attractive curvature $\Gamma''(0)/a^4$ versus $q = -ca$ on $[0, 2.8]$ for Dirichlet $a = 0.12$ and $a = 0.08$, crossing from positive ($q=0$) to negative before $q = 1/2$ (and remaining negative at $q = 1/2$) before turning positive again near $q \approx 1.6$.\label{fig:curv}](figures/fig1_curvature_regime.png){width=96%}

<!-- audio-description
Figure 1 has two panels. Left panel: gap curvature Gamma''(0) versus repulsive coupling c from 0 to 50 for Dirichlet a=0.40 (solid blue) and Neumann a=0.60 (dashed orange), showing monotonic collapse below zero toward negative infinity. Right panel: scaled curvature Gamma''(0)/a^4 on a symmetric log scale versus q = -ca from 0 to 2.8 for Dirichlet a=0.12 (solid blue) and a=0.08 (dashed green), crossing from positive at q=0 to negative before q=1/2 (vertical dash-dot line), reaching a negative trough near q=0.5 to 0.6, and returning above zero near q=1.6.
-->

Figure \ref{fig:curv} contrasts the two curvature failure mechanisms proved in Theorems \ref{thm:repulsive} and \ref{thm:twoscale}. Along the sampled repulsive trajectories inside the interior bands (`D` $a = 0.40$, `N` $a = 0.60$), the numerical curvature decreases steadily into negative values across $c \in [0, 50]$ as barrier strength $c$ decouples the outer wells (illustrating the proved divergence $\Gamma''(0) \to -\infty$). On the attractive two-scale family $c = -q/a$, Theorem \ref{thm:twoscale}(3) proves at least two sign changes on $(-Q/a, 0)$, and along the sampled trajectories $a = 0.12$ and $a = 0.08$ over $q \in [0, 2.8]$ the rescaled curvature $\Gamma''(0)/a^4$ crosses from positive at $q = 0$ to negative before $q = 1/2$ (remaining negative through the $q = 1/2$ marker) and recovers positivity before $q = 2$.

# High-precision Airy witnesses and computational checks {#sec.checks}

## High-precision Airy transfer-matrix witnesses {#sec.witnesses}

To illustrate Theorems \ref{thm:repulsive} and \ref{thm:twoscale} with concrete numbers, we evaluate the exact Airy transfer-matrix secular equation for $-u'' + (tx - E)u = 0$ on $(-1, -a)$, $(-a, a)$, and $(a, 1)$ at 50-digit working precision (`mpmath` `dps = 50`), computing $\Gamma''(0)$ by closed-form variation of parameters and cross-checking against finite-tilt Airy shooting (`Figures` use `dps = 15`). Note that the third and fourth rows correspond to $Q = -ca = 1.5$ and $Q = 1.725$, giving finite-$a$ positive-curvature examples alongside the $Q = 2 \in [2, \infty)$ asymptotic family in the fifth row.

| Case | $\Gamma(0)$ | $\Gamma''(0)$ | $t$ | $\Gamma(t)$ | $\Gamma(t)/\Gamma(0)$ |
|:-----|:-----------:|:-------------:|----:|:-----------:|:---------------------:|
| `D`, $a=0.50$, $c=6^*$ | $12.885807$ | $-0.02814720$ | $20$ | $10.405511$ | $0.8075$ |
| `N`, $a=0.65$, $c=6$ | $5.328802$ | $-0.09450469$ | $4$ | $4.948483$ | $0.9286$ |
| `D`, $a=0.15$, $c=-10$ | $26.058929$ | $+0.00117211$ | $100$ | $12.270444$ | $0.4709$ |
| `N`, $a=0.15$, $c=-11.5$ | $26.615599$ | $+0.00164700$ | $70$ | $6.094967$ | $0.2290$ |
| `D`, $a=0.02$, $c=-100$ | $1486.638755$ | $+1.068526 \times 10^{-6}$ | $7500$ | $670.460228$ | $0.4510$ |

: Airy transfer-matrix witnesses computed at 50-digit working precision. The asterisk on the first row notes that $a = 0.50$ lies on the upper boundary of the Dirichlet interior band $(1/3, 1/2)$ where $\mu_1^{\mathrm{out}} = \mu_2^{\mathrm{cen}}$; interior examples such as $a = 0.40$ exhibit divergent collapse as $c \to +\infty$.\label{tab:witnesses}

Table \ref{tab:witnesses} highlights the contrast between local and finite-tilt response across all five witness regimes. In the first two rows ($c = 6$), repulsive barrier decoupling drives $\Gamma''(0)$ negative right at $t = 0$, whereas in the attractive rows ($c < 0$) the local curvature $\Gamma''(0)$ is strictly positive. Nevertheless, applying a strong linear field reduces $\Gamma(t)/\Gamma(0)$ sharply to $0.4709$, $0.2290$, and $0.4510$ as the low eigenstates localize toward the outer endpoint $x = -1$.

Figure \ref{fig:crash} displays the full normalized tilt trajectories $\Gamma(t)/\Gamma(0)$ for the attractive and repulsive witnesses alongside the two-scale normalized gap ratio $\Gamma(\tau/a^2)/\Gamma(0)$ as $r = \sqrt{a} \to 0$ at $Q = 2, \tau = 3 > \kappa_+(2)^2 \approx 1.2296$.

![Left: normalized gap $\Gamma(t)/\Gamma(0)$ under linear tilt $t$ for two positive-curvature attractive witnesses and one repulsive witness. Right: two-scale normalized gap ratio $\Gamma(\tau/a^2)/\Gamma(0)$ versus $r = \sqrt{a}$ at $Q = 2, \tau = 3$ for Dirichlet and Neumann boundary conditions.\label{fig:crash}](figures/fig2_finite_tilt_crash.png){width=96%}

<!-- audio-description
Figure 2 has two panels. Left panel: normalized gap Gamma(t)/Gamma(0) versus tilt t from 0 to 100, with a dotted line at 1.0. Curves for (D, 0.15, -10) in solid blue and (N, 0.15, -11.5) in dashed orange rise marginally near t=0 and then fall deeply to 0.47 and 0.23; (D, 0.50, 6) in green dash-dot falls monotonically from t=0. Right panel: ratio Gamma(tau/a^2)/Gamma(0) versus r = sqrt(a) from 0.11 to 0.26 at Q=2, tau=3, dropping cleanly below 1.0 toward zero as r decreases for both Dirichlet (solid blue circles) and Neumann (dashed orange squares).
-->

Notice in the right panel of Figure \ref{fig:crash} that both Dirichlet and Neumann boundary conditions exhibit the same $O(\sqrt{a})$ downward decay of $\Gamma(\tau/a^2)/\Gamma(0)$ once $\tau > \kappa_+(Q)^2$. This aligns with Theorem \ref{thm:twoscale}(4), where the outer boundary condition enters neither the whole-line inner binding energy nor the outer-wall trial envelope at leading order.

## Zero-libm C99 interval certification and Lean 4 formalization {#sec.cert}

The algebraic and directed-rounding components of the proofs are checked in two independent ways. First, `code/cert_two_delta.c` is a zero-libm C99 interval certifier using GCC x86-64 SSE MXCSR directed rounding (`-std=c99 -Wall -Wextra -Werror -frounding-math -ffp-contract=off -mno-fma -fno-builtin`, zero `-lm`). It produces byte-identical output (`FMA=0`, `-O0 == -O2 == UBSan+ASan`) and rejects 5/5 paired sabotage mutants (`--selftest`), certifying $\pi$ via Machin's formula, an independent `exp(-1)` Taylor-remainder cross-check, the $c = 0$ curvature bounds (`D` $> 0.0243$, `N` $> 0.3877$), the transcendental roots $\kappa_\pm(Q)$ and $C_{\mathrm{curv}}(Q) > 0$ at $Q \in \{2, 3, 4, 6, 10\}$ together with a $200$-subinterval monotone enclosure over every real $Q \in [2, 3]$, and the finite-box partition-of-unity bounds using exact equation (9) denominators at $Q = 2, \tau = 3, a \in \{0.02, 0.002\}$ (giving ratio $< 0.37 < 1$ at $a = 0.002$ for both `D` and `N`).

Second, `lean/` is a Lean 4 project on Mathlib v4.36.0 (`lean/TwoDeltaGap/Core.lean` plus the separate unimported statement-audit file `lean/Challenge.lean`). The default build target `TwoDeltaGap` compiles with zero `sorry` and only the standard axioms `propext`, `Classical.choice`, and `Quot.sound`, verified by `lake env leanchecker`. It formalizes the finite spectral-sum bounds (`spectral_sum_bounds`), the sufficient sign criteria of the curvature window (`pair_curvature_window`), the two-negative-zero intermediate value theorem (`two_negative_zeros`), the partition-of-unity wall bound and limit (`wall_partition_bound`, `wall_partition_tendsto`), exponential splitting positivity (`two_scale_splitting_pos`), and the quantitative $c = 0$ curvature lower bounds both over `(3.1415, 3.1416)` (`c0_dirichlet_curvature_pos`, `c0_neumann_curvature_pos`) and directly instantiated at `Real.pi` (`c0_dirichlet_real_pi_bound`, `c0_neumann_real_pi_bound`). The ODE matching, compactness, and IMS localization steps are proved in prose in Sections \ref{sec.prelim} through \ref{sec.twoscale}.

# Concluding remarks {#sec.concluding}

Two symmetric Dirac delta interactions divide the one-dimensional fundamental gap landscape into three distinct mechanisms. Following the symmetric single-crossing comparison baseline of [AB89], even nondecreasing background potentials satisfy $\Gamma(V; a, c) \ge \Gamma(0; a, c)$ (strict unless constant) for every placement and coupling (Theorem \ref{thm:even}). On the repulsive side, barrier decoupling on the open bands $1/3 < a < 1/2$ (`D`) and $1/2 < a < 2/3$ (`N`) drives $E_3 - E_2 \to 0$ and collapses the linear-tilt curvature $\Gamma''(0) \to -\infty$ (Theorem \ref{thm:repulsive}). On the attractive side, two-scale double-well binding at $c = -Q/a$ ($Q \ge 2$) restores $\Gamma''(0) > 0$ after passing through a negative trough near $c = -1/(2a)$, yet finite tilts $t = \tau/a^2$ above the binding depth expel both low eigenstates to the outer wall and drive the normalized ratio $\Gamma(\tau/a^2)/\Gamma(0) \to 0$ (Theorem \ref{thm:twoscale}). Asymmetric point placements, higher-dimensional defects, and nonlinear interactions lie outside the scope of this work.

# Code and data {#sec.code}

This archive contains the Lean 4 project in `lean/`, the zero-libm C99 certifier and Python verification scripts in `code/`, their archived outputs in `results/`, the figures in `figures/`, and a plain-language introduction in `intro/`. The Python checks require Python 3 with NumPy, SymPy, and mpmath (`code/make_figures.py` additionally uses Matplotlib). `make check` runs the 50-digit working-precision Python checks, `make c99` runs the C99 parity and sabotage checks, `make figures` redraws the figures, and `make lean` builds the Lean project. The code and data are archived at https://github.com/mik-tf/two-delta-schrodinger-repulsive-collapse-stark-gap (DOI: 10.5281/zenodo.25822984).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Mark Ashbaugh and Rafael Benguria, whose optimal fundamental-gap bound in *Proceedings of the American Mathematical Society* [AB89], together with Richard Lavine's convex-gap theorem in the same journal [Lav94], is the starting point of the spectral comparison and perturbation analysis in this paper.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[AB89]** M. S. Ashbaugh, R. D. Benguria, *Optimal lower bound for the gap between the first two eigenvalues of one-dimensional Schrödinger operators with symmetric single-well potentials*, Proc. Amer. Math. Soc. **105** (1989), no. 2, 419-424, doi:10.1090/S0002-9939-1989-0942630-X.
- **[AC11]** B. Andrews, J. Clutterbuck, *Proof of the fundamental gap conjecture*, J. Amer. Math. Soc. **24** (2011), no. 3, 899-916, doi:10.1090/S0894-0347-2011-00699-1, arXiv:1006.1686.
- **[AGHH05]** S. Albeverio, F. Gesztesy, R. Høegh-Krohn, H. Holden, *Solvable Models in Quantum Mechanics*, 2nd ed., AMS Chelsea Publishing, Providence, RI, 2005.
- **[Hor03]** M. Horváth, *On the first two eigenvalues of Sturm-Liouville operators*, Proc. Amer. Math. Soc. **131** (2003), no. 4, 1215-1224.
- **[Kat95]** T. Kato, *Perturbation Theory for Linear Operators*, Classics in Mathematics, Springer-Verlag, Berlin, 1995.
- **[Lav94]** R. B. Lavine, *The eigenvalue gap for one-dimensional convex potentials*, Proc. Amer. Math. Soc. **121** (1994), no. 3, 815-821, doi:10.1090/S0002-9939-1994-1185270-4.
- **[MS08]** M. A. Maize, J. J. Smetanka, *The dynamic electric polarizability of a particle bound by a double delta potential*, Eur. J. Phys. **29** (2008), no. 3, 497, doi:10.1088/0143-0807/29/3/010, arXiv:0801.1499.
