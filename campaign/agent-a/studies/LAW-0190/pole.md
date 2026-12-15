# A moving composite and the light response

## From a common determinant

Use the [bounded model](stability.md). At its symmetric vacuum saddle, expand in the rescaled field $\sqrt N\,\sigma$. The relative flavor symmetry forbids quadratic mixing with the gauge field. The local potential contributes $1/g$ with zero gradient. The j=1 trace contributes minus the two-line loop. With $G=H_0^{-1}$,

$$
 B(P)=\int_{\rm BZ}G(k)G(k+P)\frac{d^4k}{(2\pi)^4},\qquad
 \Gamma(P)=1/g-B(P),\qquad
 \frac1N\langle O^\dagger O\rangle_c(P)=\frac{B(P)}{1-gB(P)}.
$$

The last expression follows by shifting the off-diagonal source and completing the Gaussian square. Equivalently it is $(\Gamma^{-1}-g)/g^2$. Hence the auxiliary pole, if present, has a nonzero projection on the neutral matter operator. Removing attraction leaves only the continuum in infinite volume. The elementary scalar pole is the saddle constituent in flat gauge. No unscreened net charge on a compact torus or finite-N charged LSZ pole is inferred.

For $\mathbf k$ define $b=\prod_{j=1}^3(2+\cos k_j)/3$, $s=[m^2+1.5(1-b)+4\eta\sum_j\sin^2(k_j/2)]/b$, $E=2\,{\rm asinh}\sqrt{s}$ and $R=2/(b\sinh E)$. The primary spatial tilt η is zero. The line in integer Euclidean time is $R\,e^{-E|t|}$. With subscripts ± evaluated at $\mathbf k\pm\mathbf P/2$, put $S=E_++E_-$. Summing both time directions and continuing to real energy ω below the first two-body cut gives

$$
 B(i\omega,\mathbf P)=\int \frac{d^3k}{(2\pi)^3}
 \frac{R_+ R_-\sinh S}{\cosh S-\cosh\omega}.
$$

This uses all relative momenta. It is strictly increasing in $\omega^2$ below the cut. A sign change against $1/g$ gives a unique pole there with positive spectral coefficient $Z_\sigma=1/(\partial B/\partial\omega^2)$. The physical normalized flavor residue is $Z_\sigma/g^2$. At rest a bound state requires

$$
 0<\kappa=1/g-B_0 < B(i2E_0,0)-B_0,\qquad E_0=2\,{\rm asinh}(m).
$$

The right-hand side is finite in three spatial dimensions. [Quadrature](bubble.log) gives .19886 to .20259. A weaker attraction with inverse contact above threshold by .1 fails. A fixed bare g at its m=.1 value gives a **negative** static inverse at the next three masses, reaching −.38840. The successful trajectory runs the bare contact. It does not eliminate the coupling.

## A subthreshold check independent of the momentum mesh

For primary momenta $|\mathbf P|\le 2E_0$ and m≤.1, the sum of constituent energies exceeds

$$
 .955\sqrt{16m^2+(1+3.5\eta)|\mathbf P|^2},\qquad \eta=0,.125 .
$$

Use shortest representatives of the constituent momenta. If one component exceeds one radian, that line alone exceeds the displayed bound by monotonicity of the dispersion up to π. Otherwise, the cosine Taylor bound gives $(2+\cos k)(1+k^2/6)\le3$ for each component, hence $1/b\ge1+|\mathbf k|^2/6$. Also $4\sin^2(k/2)\ge7k^2/8$. Thus $E\ge 2\,{\rm asinh}(z/2)$ with $z^2=4m^2+(1+3.5\eta)|\mathbf k|^2$. If z>1, $2\,{\rm asinh}(1/2)$ is already sufficient. Otherwise $E\ge z(1-z^2/24)>.955z$. Apply the Euclidean triangle inequality to the two vectors with positive first component 2m. The wrapped total momentum cannot have a longer shortest representative than their spatial sum. All accepted roots lie below this conservative bound. The weaker-contact test uses the actual rest threshold. Numerical sign evaluations are not certified interval enclosures.

## Scaling prediction

Choose $\kappa=1/(2\pi^2)$ once. Near the origin $H_0=m^2+k^2/4+O(k^4)$. At fixed $\mathbf P/E_0$ and below threshold, the subtracted integral tends to

$$
 B(i\omega,\mathbf P)-B_0\ \longrightarrow\
 \frac{1}{\pi^2}\int_0^1-\log[1-t(1-t)r^2]\,dt,\qquad
 r^2=\frac{\omega^2-|\mathbf P|^2}{E_0^2}.
$$

For Euclidean momentum first, split at a small fixed radius. The outer difference tends to zero by smoothness. Rescale the inner integral by 2m. Symmetric shifts cancel odd terms and second derivatives bound the outer rescaled tail by a constant times the inverse squared rescaled radius. On bounded rescaled sets the lattice denominators converge to the massive continuum ones. Combine denominators with a Feynman parameter and integrate radially. The factor 16 from two lines multiplies $1/(16\pi^2)$. Continuation on compact sets strictly below the two-line cut also follows from the time-summed representation, whose denominators stay separated from zero in scaled units. At r=2 the limiting integral is $2/\pi^2$. At the chosen κ the root is **1.495584875**. It predicts unit leading speed and $Z_\sigma/E_0^2\to31.473094$. This is a shared scaling limit under equal axes. No claim of a shared strict front at finite spacing follows.

The primary test holds $|\mathbf P|/E_0$ at .5,1,2 on axial and equal-component diagonal rays. Compute $v=\sqrt{E(\mathbf P)^2-E(0)^2}/|\mathbf P|$ independently for pair and charge. The bare fine Wilson reference uses $E_\gamma=4\,{\rm asinh}[\sqrt d\sin(|\mathbf P|/(4\sqrt d))]$ for d active axes. [All readings](dispersion.csv) report max/min minus one. The 30 and 48 node rules use a cubic map on each positive octant coordinate, reflecting the second active sign separately. The exact rest threshold difference is $8(s-m^2)(1+s+m^2)$ in the time-summed denominator. The [first attempt](first-attempt.txt) lost this difference near zero, producing invalid margins. Replacing both small differences by sums of squared sines removed this failure. The largest primary speed change on refinement is .0000163. See [independent response](geometry/README.md) and [finite-period test](axis/README.md).

## How agreement can break

* Add η=.125 only to the constituent spatial inverse. The leading squared speed becomes 1.5. Rescale κ by the inverse spatial Jacobian $1/1.5^{3/2}$ as a matched binding control. All 24 common-speed tests fail. At **unchanged κ** the smallest-mass axial pair gives 1.22486 at $P/E_0=1$. At unchanged bare g relative to the untilted model there is no isolated rest root in the tested bracket. The altered action changes the bubble.
* With the same rest calibration, add $.01\widehat P^2$ to the auxiliary inverse, $\widehat P^2=4\sum\sin^2(P_j/2)$. The speed perturbation fades. A coefficient $.01/E_0^2$ instead leaves a speed near 1.144 at the smallest axial momentum. This rival adds an independent, diverging anisotropic input. The direct mass calibration M=1.5E₀ alone fixes neither gradient.
* The [photon calculation](induced/README.md) includes the contact term, charged loop and hidden fine modes. It yields a positive transverse stiffness $Z_\gamma$ **even at β₀=0**, with leading speed one. At β₀=2 the induced correction to the axial quartic term gives an estimated speed shift from unity of −.000824 to −.0000128 at $P=E_0$. This is a small-momentum expansion. We did not substitute it for a measured finite-momentum photon across the entire table. A 10% change to the bare magnetic coefficient shifts the leading speed by about 4.8%.

## A joint running test

For this normalization of one flavor-exchange channel and two complex unit-charge fields per replica, $B_0$ grows by $2\log2/\pi^2$ per halving. The photon loop grows by $\log2/(12\pi^2)$ from the transverse scalar loop with its contact term. Thus the **ratio of increments is 24**. This depends on normalization and matter content. The [computed ratios](running.log) are 26.337, 24.678 and 24.192. The remainder $B_0-24Z_\gamma$ approaches about .63 over these scales. A proposal $1/g=24Z_\gamma$ alone would put the vacuum on the wrong side of the stability test. With **one** offset .665207 fixed at m=.1 the same relation yields M/E₀=1.33328,1.27190,1.25350 at the three smaller masses, distinguishable from fixed κ. This follow-up is a model prediction conditional on that matching rule, not a derivation of the offset or the physical fine structure constant.
