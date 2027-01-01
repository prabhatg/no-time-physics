# What is protected when a charge is present?

[Kernel and integer residuals](source.md) · [Analytic controls](contact.py) · [Output](contact.log) · [Lean components](Work.lean)

Start from the compact, one-flavor weight of LAW-0507. Integrate over every link on the periodic $4^4$ torus with twists absorbed into links, no gauge action. The hop B sets both $Q=\gamma_5\,{\rm sign}H$ and $R=|H|$, with $H=\gamma_5B$. Write $D_m=a+bQ$, $a=1+m/2$, $b=1-m/2$, $A_m=D_m R$, $w_m=\det A_m$, $Z(m)=\int w_m$. The range here is $0\le m\le2$. The independent [crossing construction](source.md) gives a simple zero of H on a codimension-one patch with a nonsingular negative side for $D_0$. Everything below is at finite volume.

## A gauge invariant diverging estimator at every site

On $w_m>0$, $Q$ is unitary. Write $x=\Re z$ for an eigenvalue z. Then

$$2\Re(a+bz)-|a+bz|^2=m(1-m/2)(1-x)\ge0.$$

It follows that the Hermitian part of $D_m^{-1}$ is at least $I/2$. Cyclicity and positivity give

$$\sum_y L_y=\Re\,{\rm Tr}\, A_m^{-1}
={\rm Tr}(R^{-1}\Re D_m^{-1})\ge \tfrac12{\rm Tr}\, R^{-1}\ge 1/(2|s|),$$

where $L_y=\Re\,{\rm tr}_{\rm spin}(A_m^{-1})_{yy}$ and s is the signed crossing eigenvalue. Only the full trace inequality is used. Positivity of each summand is unnecessary. Squaring the sum bounds $\sum_y L_y^2$ below by $1/(4\cdot256 s^2)$. The measure on the negative side is bounded below by a positive multiple of $|s|ds$ times transverse volume. Translation invariance of the integrated measure then forces **each fixed site's** second moment to diverge. The local spin trace is gauge invariant. This sharpens the norm argument and works even on the massless support. First absolute moments are finite by the cofactor bound. A source coupled to the diagonal of A is distinct from varying its bare mass.

For physical insertions of the same flavor, keep the full Grassmann generating polynomial. At degree two the double pole in the direct term cancels its exchange partner because the residue has rank one. At any degree Jacobi's identity gives complementary minors of A, bounded here by $14^{1024-k}$ for k contractions. This includes multiplication by any bounded Wilson or plaquette observable. The **expectations** of these coefficients exist. The variance of a particular sampling strategy can still diverge. An unrestricted squared inverse is not a second same-flavor Grassmann insertion. Neither this cancellation nor a finite coefficient implies long-range charged propagation.

## A nonzero mass response missed entirely by vacuum sampling

The eigenvalues of Q are real signs and conjugate pairs. Each +1 gives 2, each −1 gives m, and a conjugate pair gives

$$2+2x+(m^2/2)(1-x).$$

Thus almost everywhere $w_m=\sum_{j=0}^{1024} c_j m^j$ has nonnegative coefficients. They are integrable by boundedness at m=1. On the support of $w_0$ the coefficient $c_1$ vanishes. On the positive side of the crossing patch the index forces at least one −1. The one-sided limits of Q differ by rank one and the negative side is uniformly invertible for $D_0$. Hence the limiting positive side has exactly one −1, with a finite gap for the remaining modes. By continuity and the index the same holds in a small open positive region. There $c_1>0$ because R is nonsingular. Consequently

$$0<Z'(0)/Z(0)=\int_{w_0=0}c_1\,dU/Z(0),\qquad
\mathbb E_{w_0}[\partial_m\log w_m|_{0}]=0.$$

The derivative of A is $(I-Q)R/2$. Substituting the local inverse trace for that derivative would give the wrong operator. The strict finite-volume derivative can arise from topology in one flavor. It is no evidence of spontaneous symmetry breaking, an additive radiative pole mass or a continuum limit.

**Constructive sampler.** Sample $w_h$ at any $0<h\le2$. Estimate the ratio by sample means of $c_1/w_h$ and $c_0/w_h$. The two weights lie respectively in $[0,1/h]$ and $[0,1]$. Their expectations are $Z'(0)/Z(h)$ and $Z(0)/Z(h)$. A small denominator, autocorrelation and topology freezing still matter. For a general signed minor B, sampling $w_m+|B|$ similarly bounds both ratios. This may be expensive and establishes no volume-uniform precision. Recording sector changes is essential.

## A field-response term localized at the crossing

A common rotation of all direction-3 links has derivative greater than .1 for the crossing eigenvalue. Some individual link derivative therefore exceeds $.1/256$. Use its phase coordinate t centered at its local crossing while holding the remaining phases fixed. Changing this one link varies adjacent fluxes. On a smaller patch $w_m=c_+ t_++c_-(-t)_++O(t^2)$ piecewise analytically, where $t_+=\max(t,0)$ and these slope coefficients refer to t. Both are positive for positive mass. At zero mass the positive side is identically zero and the negative slope magnitude remains positive. In distributions, for a smooth test f compactly supported across that crossing,

$$\int w_m f''\,dt=\int w_{m,\mathrm{reg}}'' f\,dt+(c_++c_-)f(0).$$

This follows by two one-sided integrations by parts. On the occupied side the squared logarithmic derivative has infinite mean. Its leading inverse-square term cancels against the second logarithmic derivative in $w''/w$ away from zero. Pointwise differentiation still misses the contact term. A bounded smooth test can include a local plaquette factor. A global change of Haar integration variables with no probe leaves Z unchanged. This local calculation alone cannot determine flux stiffness or a photon propagator.

[Exact low-dimensional checks](contact.log) use $G={\rm diag}(1,-1)$ and $H={\rm diag}(1,t)$, integrated over $[-1,1]$ with dt. They give $Z=2+m$, $Z'=1$, contact $4+2m$ and linearly growing truncated second moment versus logarithmic cutoff. The separate four-dimensional witness is indispensable.

## Relation to existing work

Compare [Lüscher on exact chiral symmetry](https://arxiv.org/abs/hep-lat/9802011), [kernel-mode suppression](https://arxiv.org/abs/hep-lat/0607020), [Shi and Zhang on infinite variance](https://arxiv.org/abs/1511.04084) and [lattice variance and estimators](https://arxiv.org/abs/2205.01001). Topology, exchange cancellation and importance sampling have extensive precedents. Our specific contribution is to pin down the crossing, local divergence, strict missing response and bounded alternative for this magnitude-retaining candidate. A lattice, orientation, mass, integration law and source prescriptions have all been supplied. No laboratory identification of this response with an ionization veto has been derived.
