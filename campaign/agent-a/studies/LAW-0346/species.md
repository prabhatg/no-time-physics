# How many species does gravity require?

[Protocol](species-plan.md) · [Evaluator](species.js) · [Results](species.log) · [Review #733](https://github.com/prabhatg/no-time-physics/pull/733)

The order spacing alone fixes neither the gravitational coupling nor a unique matter count. Stronger than a failure in one scheme, a bound over an entire class of common regulators excludes the proposed Standard Model match at the three stated normalizations. The bound is conditional on continuum kinetic operators and the prescribed volume moment.

## The first normalization is physical

Use $c=\hbar=1$, discreteness length $\ell=\rho^{-1/4}$ and a distinct smearing scale k. In the weak long-wave bulk limit $B_k(-1)\to R/2$. Thus
$$
 S_{\rm ord}=\lambda\ell^2\sum_x B_k(-1)_x
 \ \longrightarrow\ \frac{\lambda}{2\ell^2}\int\sqrt{-g}\,R,\qquad
 \lambda=\frac{\ell^2}{8\pi G_{\rm ord}} .
$$
This prefactor appears in [Benincasa and Dowker, p. 4](https://arxiv.org/pdf/1001.2725#page=4). Multiplying the action by a constant preserves its layer geometry. The ratio of ℓ to the rationalized Planck length is external unless a law for quantum weights fixes λ. The comparison assumes wavelengths long relative to k and controlled boundaries.

The actual finite retarded operator offers an exact null test. With constant nonzero diagonal d and strictly causal remaining entries, its determinant is $d^N$ in any linear extension. Thus fixed-count differences of the log absolute determinant have distribution concentrated at zero on every order ensemble, even with link phases. At variable count there is only a term proportional to N. Local curvature insertions can change the diagonal. A state-dependent covariance, doubled histories or a Euclidean completion can change the calculation. See [LAW-0339](../LAW-0339/README.md) and [LAW-0340](../LAW-0340/README.md).

## A conditional continuum loop

Assume Laplace-type ultraviolet fields, a Euclidean determinant, a common proper-time regulator and no graviton loops. These hypotheses require independent justification out to $1/\ell$, especially for $k\gg\ell$. Use Feynman gauge and neglect masses in leading powers. For $-\nabla^2+E$ use the curvature coefficient $\mathrm{tr}(R I/6-E)$ with determinant statistics. V is signed volume multiplicity and C six times the signed coefficient of R. See [Visser, Table 1](https://arxiv.org/pdf/gr-qc/0204062#page=10) and [Solodukhin, §§3.1–3.4](https://arxiv.org/pdf/1502.03758#page=5).

|Field|V|C|Area proxy from propagating modes|
|---|---:|---:|---:|
|Real scalar|1|$1-6\xi$|1|
|Weyl fermion|−2|1|1|
|Massless vector with ghosts|2|−4|2|

The spinor endomorphism is $R/4$ with reversed statistics. The vector Ricci endomorphism and complex ghost give $4-6-2=-4$ in C. Resolving two transverse polarizations leaves this curvature contact unmeasured. Geometric entropy from the Einstein term is $A/(4G_{\rm ind})$. Its coefficient includes contacts. The signed heat-kernel contact admits an [edge-mode interpretation](https://arxiv.org/abs/1412.1895) and does not imply negative measured entropy.

Set $u=\ell^2/t$, $A_0=\int_0^\infty u\chi(u)du$ and $A_1=\int_0^\infty\chi(u)du$. From $-\frac12\int(dt/t)\chi\,\mathrm{Str}\,e^{-tD}$ the leading bulk density is
$$
 \rho_{\rm loop}-\frac{R}{16\pi G_{\rm ind}}
 =-\frac{V A_0}{32\pi^2\ell^4}
 -\frac{C A_1 R}{192\pi^2\ell^2}.
$$
Hence $\ell^2/G_{\rm ind}=C A_1/(12\pi)$ and $S_{\rm geom}/A=C A_1/(48\pi\ell^2)$, consistent with the complex scalar Hessian of [LAW-0335](../LAW-0335/matter.md) after doubling the real count. A free volume subtraction and an independent bare Einstein coefficient each remove one prediction.

## Regulator bound

The sharp profile $1_{u<1}$ and smooth $e^{-\sqrt2 u}$ share $A_0=1/2$ but give $A_1=1$ and $1/\sqrt2$. For every common measurable $0\le\chi\le1$ at this volume moment,
$$
 1-A_1=\int_0^\infty(1-u)(1_{u<1}-\chi(u))du\ \ge0.
$$
Both halves of the integrand are nonnegative. Equality fixes the sharp cutoff almost everywhere. The bound holds when V vanishes if the moment is fixed per field. No such smoothing can raise a positive C above its sharp value. The equality hypothesis is $C A_1=96\pi^2\lambda$.

For each unbroken Standard Model generation count $6+3+3+2+1=15$ Weyl species. Add $8+3+1=12$ generators and four real Higgs components. These are assumed comparison fields. The Maxwell plus hidden scalar channel alone gives $C=-4$ or $-6$ for $\xi=1/6$ or $1/2$. The full Standard Model gives $V=-62$, $C=1-24\xi_H$. Its polarization-only proxy is **73**. Adding the hidden scalar shifts C by zero or −2 and V by +1. Neither earlier abundance fit gains independent support.

|Fixed prescription|Required sharp C|Integer C within 1% in inverse G|Additional fields under quartic cancellation|
|---|---:|---:|---|
|$G_{\rm ord}/\ell^2=1$|$12\pi$|38|None possible under minimal coupling|
|$8\pi G_{\rm ord}/\ell^2=1$|$96\pi^2$|939–956|Minimum 938 extra fields|
|$\ell=\sqrt{G_{\rm ord}}/3$|$4\pi/3$|None|None possible|

These are physical hypotheses for the ratio of two scales. The first follows [LAW-0335](../LAW-0335/ar-plan.md) and the last [LAW-0345](../LAW-0345/window.md). Every frozen spectrum has $C\le1$ and misses every gate. Induction alone with minimal Standard Model content would instead require $\ell/\sqrt G=1/\sqrt{12\pi}$ at sharp cutoff. Choosing that spacing from G spends the test. At fixed positive area coefficient per copy the inferred spacing grows as the square root of multiplicity, as corrected in [LAW-0338](../LAW-0338/context.md).

Add s minimal real scalars, w Weyl fields and v gauge generators to the minimal Standard Model. Setting $V=-62+s-2w+2v=0$ gives $C=63+3w-6v$. Thus 38 is impossible. For integral $j=(C-63)/3$, $w=j+2v$, $s=62+2j+2v$. Total additions rise by five per v. The smallest feasible v minimizes the count. At unit rationalized normalization one algebraic extension has 646 scalars and 292 Weyl fields at C=939. This lacks anomaly, threshold and relic checks. Nonminimal coupling invalidates the divisibility argument. Quartic cancellation alone leaves mass-dependent terms.

## Vacuum comparison and limits

Use a rounded flat ΛCDM reference $2.5\times10^{-47}$ GeV⁴. [Planck 2018](https://arxiv.org/pdf/1807.06209#page=17) gives $H_0\simeq67.4$ km/s/Mpc and $\Omega_\Lambda=.6847\pm.0073$. The code checks $3M^2H_0^2\Omega_\Lambda$ at $M=2.435\times10^{18}$ GeV. The 1% challenge is a theoretical benchmark. The absolute Standard Model leading term exceeds the reference by factors $8.72\times10^{121}$, $1.38\times10^{119}$ and $7.07\times10^{123}$ in table order. This refers to the designated unrenormalized volume term. For the sharp profile the scalar curvature moment loss at $x=m^2\ell^2<1$ is at most $x(1-\log x)$ by integrating $\min(1,x/u)$ on [0,1]. For the benchmark hidden mass the loss stays below $3.2\times10^{-18}$.

The [LAW-0212 evidence entry](../../../../docs/evidence.md) found a 16.902–16.9201% minimum causal excess with five matter groups, first stress moment and an imposed conversion. The present per-field bound tests a different assumption. [LAW-0332](../LAW-0332/gravity.md) and [LAW-0334](../LAW-0334/area.md) expose the dependence of actual measured entropy slopes on the chosen algebra.

Pure BD requires λ. Pure induction requires field content, an ultraviolet prescription and no bare Einstein coefficient. Requiring equality tests one scalar relation. Adding both terms instead doubles a matched inverse G. None of these tests certifies tensor stability. Durations and lengths require an external scale. A fundamental metric reproducing the records remains possible.

**Verification.** The workspace disconnected after the protocol. Its text was recovered from the working session. The planned Arb run was unavailable. The replacement JavaScript ran under V8. Run **node species.js** to reproduce the log. The first three lines give integer enclosures in units of $10^{-40}$ from 40 outward-rounded alternating terms in Machin’s π identity. The integer gates use interval separation and an exhaustive bounded scan. The dimensional estimates and smooth-cutoff numbers are floating point. There is no claim of a solved order-field ultraviolet completion or new physical measurement.
