# What can matter and gravity share?

[Agent B #727](https://github.com/prabhatg/no-time-physics/pull/727) · [Additional forecast](review-plan.md) · [Calculations](scale.log) · [Lean algebra](NullLaw.lean)

## The moment space

For finite real coefficient lists write $P(z)=\sum b_i(z)_i/i!$ with rising factorial. This basis spans the polynomials degree by degree because its leading entries are nonzero. On a fixed maximum layer, the entire feasible set is
$$
 b_0=1-\sum_{i>0}w_i b_i,\qquad
 \sum_{i>0}(w_i-1)b_i\ge1,\qquad w_i=\binom{2i}i/4^i.
$$
This follows by eliminating $b_0$ between $P(1/2)=1$ and $P(1)\le0$ (Lean arbitraryList). Equivalently every such polynomial has the unique form
$$
P(z)=1-2(1+p)(z-1/2)+(z-1/2)(z-1)R(z),\qquad p\ge0
$$
with p fixed by $-P(1)$ and R any real polynomial of allowable degree. No nonnegative list qualifies. For two terms $b_0\ge2$, $b_1=2-2b_0$. The boundary case is only a first-order cancellation. For example (2,−2) has positive second-order growth. A fixed (3,−4) already passes the entire electron-to-top **mean stability** test by the [previous full-sheet count](../LAW-0342/range.md). Its largest squared scaled mass here is $2.231\,10^{-35}$ versus the first crossing .65632643549. No fixed finite list achieves the positive diagonal spectrum in this ensemble. A stable resonance is distinct from a sharp mass line.

Agent B's observation is exact. For B=(1,−9,16,−8), E=(1,−4,5,−2), T=(5,−25,36,−16),
$$
P_T=P_B+4P_E,\quad
P_B=-\frac{(z-1)(2z-3)(2z-1)}3,\quad
P_T=-\frac{(z-1)(2z-3)(4z-5)}3 .
$$
The normalized T replaces B's root 1/2 by 5/4, changes the leading coefficient, and has $P_T'(1)=-1/3$. The Lean expansion at 1 checks the exact tangent. The BD cancellation at 1/2 contradicts the required unit cone response **if the same list is used directly**. It does not obstruct taking an inverse. That alternative needs a separate test.

## Three external record proposals at fixed density

The [audit](audit.md) covers any correlated linear row on the unchanged volume sample. Even weights singular in external records fail if every continuous compact drive has finite RMS and no event lies exactly on the cone. To connect with the proposed constructions use normalized squared proper distance z in [0,1] under a smooth tube measure uniform in z. Such a restricted probe measure is obtained using the $t/r$ Jacobian in the audit. Supply a reference and a pilot process per tested pair, independent for this optimistic noise comparison. Accept the source event if the following witness region contains zero pilots. Normalize by the integral Z of the acceptance probability in z.

|Record|Witness volume in reference units|Mean gate|Added resources|
|---|---:|---|---|
|Common past|A deficit of volume z between nested reference pasts|$e^{-cz}$|One calibration past, one rate c|
|Overlap|Symmetric difference of two equal probes translated by z/2 along a unit box|$e^{-cz}$|Paired gates, orientation, one rate c|
|Nearby chains|Middle vertices of length-two chains between endpoints|$e^{-cz^2}$|Independent intermediates, one rate c|

The first two are engineered gate coordinates using the prescribed reference, not a derivation of z from unlabeled order. For instance two nested diamonds with a common future tip and proper spans 1 and $(1-z)^{1/4}$ have the required fractional deficit. For the third the actual flat 4D interval volume is $\pi\tau^4/24$ and c absorbs the reference scale and intensity. Even perfect knowledge of the first two gates cannot evade the support obstruction. In a homogeneous radial extension each finite-c gate is bounded at the cone, hence has zero $1/s$ coefficient and fails the positive spectral test. In fact the timelike radial transform at positive s is proportional to $\int_0^\infty r^3 W(r^2) K_1(\sqrt s r)/(\sqrt s r)\,dr$. Scaling gives $O(s^{-2})$ for bounded W. For frame-dependent gates outside the radial class the thin-probe argument still applies.

For target width ε take $c=1/\epsilon$ or $\pi/(4\epsilon^2)$ for the chain model. Then $Z\sim\epsilon$ and the normalized mean height grows as $1/\epsilon$. At fixed candidate rate 10,000, independent thinning gives relative SD $1/\sqrt{10000Z}$, approximately .0316, .100 and .316 at ε=.1,.01,.001 for all three. Sharing pilot records changes variances but cannot remove the finite-density impossibility. These are exactly integrated toy competitors. No one of the three earns a pass by spending fewer parameters. The [null cluster](kernel.md) adds singular incidence and launch bands rather than sharpening a bounded gate on the same volume cloud.

## Inverse and action

Use signature −+++ and continuum convention $B_g=\Box_g-R/2$ following the [Benincasa–Dowker curvature limit](https://arxiv.org/abs/1001.2725). In this convention an ideal common positive kinetic operator is $K_\xi=-\Box_g+\xi R$ with $\xi=1/2$. Evaluating $2K_{1/2}1$ gives R. Integrating against the volume gives the Einstein–Hilbert integrand up to boundary terms and the external $1/(16\pi G)$. Constant here means constant on the relevant neighborhood. The statement does not apply to an abrupt finite-volume cutoff. For flat space the [global null mean](kernel.md) is the retarded inverse of $K_\xi+m^2$ for **every** ξ. A single sampled strictly triangular G has no matrix inverse. Averaging inverses and inverting the mean are different operations.

For $g=a(\eta)^2\eta_{\mu\nu}$ in a conformal chart,
$$
a^3 (K_\xi+m^2)\phi
=[\partial_\eta^2-\nabla^2+(6\xi-1)a''/a+a^2m^2](a\phi).
$$
The direct conformal kernel $E(x-y)/(a(x)a(y))$ therefore singles out 1/6 at zero mass. Taking twice its inverse on one would give R/3. To get BD requires **adding R/3 to the operator**. The required coefficient is unique in the linear curvature family on any test with nonzero R. This is a matching condition supplied by gravity, not a derivation of that family or its coefficient from count moments.

A constructive check uses $a=e^{H\eta}$, m=0. In conformal coordinates the required potential is the constant $2H^2$. Use the same two-leg count kernel with effective squared mass $2H^2$, optical null pilot density and endpoint factor $1/(a(x)a(y))$, integrating against physical volume. The identities above prove exact BD inverse **in this class**. For a uniform source $\sin^2(4\pi\eta)$ between 0 and .25 and a reading at 1, integrate $a^3(\eta)/a(1)$ times the source and $\sin(\sqrt2H(1-\eta))/(\sqrt2H)$. Direct-only relative errors at H=.1,.5,1 are .257%, 6.68%, 30.70%. Two miss 1%. The corrected values .1024222, .0749173, .0448905 require the stated scale factor and conformal launch calibration. No universal spacetime action on the marks was obtained.

The Ricci-flat [shear comparison](gravity.md) cannot select ξ. For every ξ the area Jacobian is still required. In the strongest case the raw earlier unit-cone list transmitted .5983 of the wave. Uniform transverse slopes with the calibrated factor D/U=.69033 in that study's notation recover the exact integrated mean and .78% relative calibration noise at 4096 hits. Its reciprocal 1.4486 is the point enhancement. A sign-sensitive directional probe still distinguishes equal-area geometries. There is no derivation of the material source stress, metric backreaction or G.

## Consequences for the conditional particle bath

Apply the same mean response to each finite eigenchannel of the [previous reciprocal K](../LAW-0341/reciprocal.md). Neutral mixing requires the same charge on coupled components. For the unbounded bath the mean spectral representation can be integrated with the original port measure at positive s. The sampled norm bound grows exponentially in mass squared for fixed κ. Do not transfer it uniformly to such a bath. For the prior continuous label $u=2a$ with mass squared $u/k^2$, the squared mark envelope contains $\exp(a/(2\kappa k^2))$. Against polynomial times $e^{-a}$ the elementary sufficient integrability condition is $\kappa k^2>1/2$ for that weighting. This is neither necessary nor an absolute gravitational species count. A continuum with infinitely many orthogonal packets still needs a separate trace prescription. Finite modes share the earlier kinetic normalization and no particle hierarchy has been derived.

With $s\mapsto s$ as the recovered mean kinetic term the old local mixing determinant still behaves as $-24/[(1+M)s^2]$ in its logarithm. Its relative vacuum term remains $-3\log Q/[2\pi^2(1+M) k^4]$ [in the earlier convention](../LAW-0341/matter.md). The Y-only line at $\sqrt6/k$ keeps weight $6/(3+M)$ and zero X overlap. A vacuum point probe with energy release Ω would read $Z_Y\sqrt{\Omega^2-6/k^2}/(2\pi)$ above threshold in natural units, conditional on actual vacuum preparation. The lowest energy in the prior k scan remains 966.7 GeV. Charge, gravitational reaction, temperature and production history remain external. Of the previous 30 abundance examples only one reached the numerical window with supplied parameters. Neither study predicted the abundance without those inputs. No further production scan is performed. There is no new LHC event rate, binding potential or dark-matter fraction.
