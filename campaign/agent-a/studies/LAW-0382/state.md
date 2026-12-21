# Can the same rule carry a quantum state?

[Fixed-order checks](fixed.log) · [Positive completion](state.py) · [Tests](state.log)

## A state obstruction and an alternative

Take a real retarded kernel G and $H=i(G-G^T)$. On counting space let $W=H_+$ be the Sorkin–Johnston (SJ) prescription. W is positive semidefinite and $W-W^T=H$. This tests a finite two-point function. It assumes canonical normalization, does not derive Planck's constant and makes no continuum Hadamard claim.

**Restriction fails already on a three-chain.** For massless 2D, the strictly lower entries of G are 1/2. The two nonzero eigenvalues of H are $\pm\sqrt3/2$. Therefore $W=(H+H^2/(\sqrt3/2))/2$ and its diagonal is $1/(2\sqrt3)=.288675$. On a retained pair the diagonal is .25, although G restricts exactly. For the 4D smeared inverse with density 32, base density 8 and endpoint retention, the three-chain endpoint diagonal is 1.17576. Averaging the rebuilt state over .5 survival of the middle point gives 1.95289. Nonlinear spectral projection need not commute even with conditional averaging.

**A stronger two-event obstruction.** At base density take the SJ state of a related pair with nonzero response g. Put $a=|g|/2$. Its diagonal and absolute off-diagonal both equal a. The singleton has zero variance. If each matrix element at higher density must equal the mean after thinning with only its own arguments pinned, the diagonal becomes ea and the off-diagonal retains magnitude a. For $e<1$ the smaller eigenvalue $(e-1)a$ is negative. This rules out **any** positive completion with this boundary state and that unweighted rule. Treating a variance as though it involved two distinct retained events would conceal the obstruction.

### Exploratory construction following this failure

Let $P_M$ restrict to a Bernoulli e subset M. Define
$$W_\rho(X)=e^{-2}\mathbb E_M[P_M^\dagger W_{\rho_0}(M)P_M].$$
Use zero for the empty set. Choose the SJ boundary at base density. Every summand is positive. For distinct endpoints the prefactor cancels their joint inclusion probability, hence the antisymmetric part is exactly the prescribed commutator by the [path theorem](thinning.md). At coincident arguments one factor $1/e$ remains relative to the pinned conditional mean. On the isolated two-event example it restores the diagonal to a. For sequential masks the inclusion probabilities multiply, the restriction maps compose and the prefactors multiply, so the same weighted averaging rule holds between any two densities in the family.

There is a measurement interpretation. For amplitudes smeared against a source vector f using volume per event, the quadratic form $f^\dagger W_\rho f/\rho^2$ equals the expected coarse quadratic form with volume per retained event $1/\rho_0$. A constant background covariance or independent extra real symmetric positive base noise also passes. This is a candidate covariance for a Gaussian field on the presymplectic algebra, not necessarily a pure state, unique vacuum, or state on a quotient where every null direction must vanish. It need not satisfy an independently imposed wave equation on both arguments. Point variances may grow as density rises in a fixed region. The product of two volume weights is justified for smeared records only.

On all 407 nonempty naturally labeled orders through five events, the [enumeration](state.log) checks positivity, the fine commutator and one versus two mask stages with absolute tolerance $10^{-9}$. On the two-event example the unweighted rule gives a negative eigenvalue −.649519. This construction is post-protocol. No claim of novelty or continuum regularity follows.

## Gravity, spectral moments and the normalization problem

For $B=c(-I+eA)$ define $J=B^\dagger B$, $T=A+A^\dagger$, $Q=A^\dagger A$. Finite coefficients of $\mathrm{tr}\exp(-sJ)$ are
$$N,\quad -c^2(N+e^2\mathrm{tr}Q),\quad
\frac{c^4}{2}\left[N+4e^2\mathrm{tr}Q-2e^3\mathrm{tr}(TQ)+e^4\mathrm{tr}(Q^2)\right].$$
Strict triangularity gives $\mathrm{tr}T=0$ and $\mathrm{tr}T^2=2\mathrm{tr}Q$. One unit-volume trial at ρ=96 including the pinned source gave 115, −2532.954, 30112.48. These are finite Taylor coefficients, not the volume, Einstein and gauge coefficients of a smooth elliptic Dirac operator.

Triangularity also gives $\det J=c^{2N}$ for scalar sites, insensitive to the links at fixed count. It cannot select a gravitational stiffness from varying links through this determinant. [Known curvature response](https://arxiv.org/abs/1001.2725) of a BD operator is a distinct observable from the coefficient multiplying a gravitational action. There is no automatic Einstein normalization, metric dynamics, or prediction of expansion.

[Recheck](sectors.log) of [0381](../LAW-0381/order.md) gives the positive capped Weyl-action floor $3/(16\pi^2 C N)=.0007710114$ in Planck units and the light exponential Einstein ratio $2\pi C N=154.818$ for C=.44 and N=56 at assumed Planck cutoff. Neither hypothesis is implied by B. Even the $e^{-s B^\dagger B}$ prescription requires a dimensionful s. Forcing the old identification retains the conflict. Changing the theory to the normalized Gaussian does not produce a replacement cosmological constant. Signed terms, measure factors and counterterms remain separate.

## A possible gravity discriminator

If one scalar random amplitude drives four pulsar timing channels at one Fourier frequency with otherwise independent noise, the off-diagonal covariances obey the [rank-one relation](experiment.md). For a tensor stochastic background use the distinct-pair Hellings–Downs expectation $\Gamma(x)=1/2+3x\ln(x)/2-x/4$ with $x=(1-\cos\theta)/2$. Place 1 and 2 oppositely, 3 and 4 oppositely on a perpendicular axis. Then $\Gamma_{12}\Gamma_{34}-\Gamma_{14}\Gamma_{32}=.04151547$ in squared normalized units, versus zero for a single shared mode. This is an illustrative geometry, with sky angles and timing supplied. [NANOGrav's 15-year study](https://arxiv.org/abs/2306.16213) reports evidence for the angular pattern. It does not provide a measurement of this ideal four-direction determinant. A real test needs channel-specific transfer, dispersion, ephemerides, red noise and covariance among pair estimates. Multiple scalar sources can also break rank one. No real data fit was performed.
