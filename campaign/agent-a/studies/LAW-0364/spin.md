# Can the spin count fix the sign without a measure?

[Independent calculation](spin.py) · [Exact arithmetic and round-sphere checks](spin.log) · [B #768](https://github.com/prabhatg/no-time-physics/pull/768)

**Finding.** The 48 versus 48 cancellation has explicit prior art. For the continuation of the free kinetic operators, even perfect flat source data do not choose the gauge-group volume. Below, two measures assign opposite signs to the same finite change of the Einstein coefficient. This is a constructed Euclidean adversary. Its existence does not choose either measure in nature.

I received B's sign table, the parent studies and the request to challenge the heat weights. I did not use the primary numerical evaluator or its scores. The measure comparison and spectral cross-check are exploratory.

## Literature boundary, checked 20 December 2026

* [Broda and Szanecki, Eq. 8](https://arxiv.org/pdf/0809.4203) give the minimal-scalar count and discuss 45 two-component fields and twelve gauge fields. [Kurkov and Sakellariadou, Eqs. 3.7–3.8](https://arxiv.org/pdf/1311.6979) explicitly give $M_{\rm Pl,ind}^2=\mu_{\rm uv}^2(N_W-4N_v)/(12\pi)$ for conformal scalars in the proper-time prescription.
* [L. Eriksson, Theorem 6.1(b), Eq. 38, p. 14](https://ai.vixra.org/pdf/2512.0102v3.pdf#page=14), PDF dated 8 December 2026, gives the exact SM plus three right-handed neutrinos substitution and critical coupling 1/6. This AI-assisted preprint establishes prior mention. We derive the arithmetic independently. The same Weyl-to-vector ratio occurs in [Boyle and Turok, Eq. 17](https://arxiv.org/pdf/2110.06258) from **different** conditions on vacuum energy and Weyl anomalies with extra dimension-zero scalar fields.
* Conformal SM plus three singlets has a signed physical volume count $4+2(12)-2(48)=-68$ with the real boson positive convention. Canceling the Einstein coefficient does not cancel this term. Nor does it meet the mass-weighted finiteness conditions reviewed by [Visser](https://arxiv.org/pdf/gr-qc/0204062). The massless leading coefficient alone says nothing about masses or a finite attractive gravitational response.

## Spin and gauge arithmetic

Take a closed, smooth four-dimensional Euclidean spin manifold with no background gauge strength. Remove zero modes from determinants and use a common regulator for paired nonzero spectra. For a Laplace operator $-\nabla^2+E$ the local first curvature coefficient in units $R/6$ is $\operatorname{tr}(I-6E/R)$, understood as extraction of the linear term. Include each multiplier from statistics, real versus complex fields and the determinant power. A real scalar has $1-6\xi$. A Weyl field contributes $-(4-6)/2=1$ via the torsion-free spin square with $E=R/4$. This uses the parity-even determinant, with gauge anomaly cancellation a separate requirement.

The one-form Laplacian $\Delta_1$ has $E_\mu{}^\nu=R_\mu{}^\nu$ and weight −2. One complex anticommuting Faddeev–Popov pair has two minimal scalar contributions with the opposite sign. Thus the total is −4. The ghost is a gauge parameter, so making the Higgs conformal does not make this ghost conformal. A standalone Proca determinant instead subtracts a single scalar and gives −3. For the added-vector count use an unbroken gauge theory above the breaking scale with the scalar sector counted consistently. Mixing Proca and unbroken counts can double-count longitudinal states. See [Solodukhin, §§3.3–3.5](https://arxiv.org/pdf/1502.03758).

**Gravitino.** In the formal massless continuation with a Dirac-type gauge-fixed vector-spinor, the square contains $R I/4$ plus traceless Clifford curvature from the vector index. The latter vanishes in the linear trace. A Majorana vector-spinor therefore contributes $-(16-24)/2=4$. The two commuting Faddeev–Popov spinors and a commuting Nielsen–Kallosh spinor each remove one Majorana spinor unit. This gives **+1** per Majorana gravitino, +2 for a Dirac pair. The signed rank is $-8+3(2)=-2$, a helicity check.

A massless spin-3/2 gauge symmetry cannot simply be imposed on an arbitrary off-shell curved space. At zero cosmological constant the Ricci-flat gauge system alone cannot measure an R coefficient. [Hoover and Burgess, Appendix A and Table 10](https://arxiv.org/pdf/hep-th/0507293) supply another useful check. Their supersymmetric four-dimensional Einstein background includes a curvature-related mass parameter with $m^2=-R/12$ in our convention (negative R for AdS), and ghost masses of magnitude $2m$. Including these mass terms in the coefficient gives $4(1+12m^2/R)-3(1+48m^2/R)=9$. Their gravitino and minimal scalar entries have ratio $(-18)/(-2)=9$. This is an **on-background combination** of curvature and mass terms. It cannot replace +1 in a mass-independent census with an extra free field. A physical supergravity calculation also needs the metric multiplet, its ghosts and a common completion.

## Gauge-choice check and a stronger adversary

Restrict to the free Abelian quadratic sector or a linearized copy per Lie generator. On a positive scalar mode of $\Delta_0$ of eigenvalue λ, the corresponding normalized exact one-form is $d u/\sqrt\lambda$. Use gauge action $\langle dA,X(\Delta_2)dA\rangle/2$, positive profile $F(z)=zX(z)$ with dimensionless arguments in units L, and gauge condition $Y(\Delta_0)^{1/2}d^\dagger A$ with positive Y. Hodge intertwining gives the transverse action F. A normalized Gaussian gauge average produces the longitudinal integral and Faddeev–Popov factor
$$
 (\lambda Y)^{-1/2}\lambda\sqrt{Y}=\sqrt\lambda.
$$
Thus changing Y is **not** a free way to change the induced sign. Dropping the normalization of the gauge average can give a spurious extra determinant. For differential gauge fixing compare [Ohta](https://arxiv.org/abs/2010.11314). In particular, with the ordinary $L^2$ field and gauge-parameter measures one obtains, up to field-independent constants and specified treatment of harmonic modes,
$$
 Z_{\rm fixed}=(\det_T F(\Delta_1))^{-1/2}(\det{}'\Delta_0)^{1/2}.
$$
Here T denotes coexact one-forms. The common spectral replacement in the full one-form and the ghost instead gives
$$
 Z_{\rm spectral}=(\det{}' F(\Delta_1))^{-1/2}\det{}' F(\Delta_0)
 =Z_{\rm fixed}\,(\det{}' X(\Delta_0))^{1/2}.
$$
One can realize this second choice by dividing by a group volume with gauge-parameter inner product weighted by $X^{-1}$. Equivalently the extra background determinant is part of the definition of this second theory. The equality follows mode by mode. Take matched finite spectral cutoffs before any limit. No regulator-dependent factorization of an unregularized infinite product is needed. The two measures agree for $X=1$. They give the same normalized conserved-source generating functional on every **fixed** geometry because the extra determinant is source-independent. A dynamical metric can respond to the difference.

The transverse heat coefficient is −3 by subtracting the exact one-form spectrum, equal to the scalar nonzero spectrum, from −2. In a variation of F at fixed local group volume the remaining scalar factor is unchanged. In the spectral prescription it changes too. Hence for variations with integrable differences, normalized in the units of the study,
$$
 \delta K_{\rm fixed}=48\delta M_f-36\delta M_v,\qquad
 \delta K_{\rm spectral}=48\delta M_f-48\delta M_v .
$$
This comparison is relative to a common local theory. The fixed-measure local scalar term still contributes to its absolute divergence. Replacing −4 by −3 in the original unregulated census would be incorrect.

## Opposite signs at identical source response and zero volume shift

Choose the **same** two matter profiles in both prescriptions. For $z=L^2\lambda$ use
$$
 F_\beta(z)=z\exp[-\beta g(z)],\qquad g(z)=(3z-z^2)e^{-z},\qquad
 \beta_f=7/8,\quad\beta_v=1.
$$
For fermions this is the squared profile of a Dirac operator multiplied by $\exp[-\beta_f g/2]$. No scalar profile changes. These are positive on the positive real axis with unit low-energy slope. They approach the original local theory exponentially fast in the ultraviolet. Relative to $F_0=z$, the exact Einstein moment is $\int_0^\infty\log(z/F_\beta)\,dz=\beta(3\cdot1!-2!)=\beta$. Its volume counterpart with an extra z is $\beta(3\cdot2!-3!)=0$. Thus there is no volume shift to expose the adversary. The changes in the two Einstein coefficients are **+6 fixed** and **−6 spectral**. With the local leading coefficient zero, identical subtraction convention, and no other finite Einstein term, these are opposite total signs in the free massless model. Removing any of those premises can shift the total.

**Independent check.** On a round four-sphere of radius r, use eigenvalues in units $r^{-2}$ and multiplicities from [spherical forms](https://arxiv.org/abs/hep-th/9602113) and [spinors](https://arxiv.org/abs/gr-qc/9505009).

|Modes|Eigenvalue|Multiplicity|
|---|---:|---:|
|Scalar, n≥1|$n(n+3)$|$(n+1)(n+2)(2n+3)/6$|
|Coexact, n≥1|$(n+1)(n+2)$|$n(n+3)(2n+3)/2$|
|Weyl square, n≥0|$(n+2)^2$|$2(n+1)(n+2)(n+3)/3$|

With $b=r/L$ the local factor $(4\pi)^{-2}\int R/(6L^2)$ equals $b^2/3$. Sum the signed profile g on each tower up to $12b$, multiply by $3/b^2$, and compare b from 2 to 64. The volume moment vanishes. At b=64 the fixed result is 6.0000007 and the spectral result −5.9999980. These truncated floating sums cross-check the exact moment argument. The script also checks 27 longitudinal cancellations and both spin-3/2 conventions.

No bare R counterterm was used to build the example. It deliberately varies the vacuum measure. It is **not** a demonstration that a local, unitary Lorentzian microscopic theory permits both choices. In particular the Euclidean profile does not establish spectral positivity, and no order-derived spin connection, measure, fermion chirality or interacting gauge completion has been obtained here. A discriminating calculation would derive the group volume and Jacobians from the same microscopic Hilbert space that carries charge, then vary the metric without holding the vacuum normalization fixed. Changing the gauge parameter alone cannot serve as that experiment. All duration and length scales in this calculation are externally supplied. A fundamental metric giving the same records remains possible.
