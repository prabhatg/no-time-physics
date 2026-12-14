# Can a distance ratio measure four-volume fluctuations?

**VERIFIED conditional mathematical result, exploratory.** In the specific Brownian Friedmann closure below, an ideal continuous Alcock–Paczyński ratio identifies the absolute value of the dimensionless noise coefficient even without an absolute length scale, a matter-density calibration or a known early history. The proof requires more information than six BAO bins supply. It also provides an explicit degeneracy in the meaning of time and distance. [Exploratory design](response-design.md) · [algebra](variation.py) · [Lean](Count.lean).

## Assumptions and the forward map

**CONDITIONAL.** Use a compact interval of an expanding spatially flat, simply connected FLRW history with $E=H/H_*>0$, $a=1/(1+z)$ and unwrapped light cones from a common initial surface. Distances use light speed one. Assume $E^2=M+D$, M continuous of finite variation, $D=A B(x)/(3x)$, positive finite $x=H_*^4 V_{\rm past}$, B standard Brownian action, $A\ne0$. The cone **must belong to this same path**. The fixed-background comparison in the scores is a different model. Redshift is the FLRW redshift. There is no stochastic ruler drift, lensing correction, curvature, coarse graining or measurement error. All brackets below are quadratic variation, the fine-partition limit of sums of squared increments, rather than variance over an ensemble.

**VERIFIED geometry.** Write $X=H_*D_M=\int_0^z du/E(u)$, and $F=H D_M=EX$. On a redshift interval away from zero,
$$
\frac{d\ln X}{dz}=\frac{1}{F},\qquad E=F/X.
$$
Choose one arbitrary positive X normalization. The cone in comoving lookback coordinate is
$$
x(X)=\frac{4\pi}{3}\int_X^{X_{\rm in}} a(Y)^4(Y-X)^3\,dY,\qquad
x^{(4)}=8\pi a^4,\qquad x^{(5)}=-32\pi a^5 E .
$$
Here derivatives are with respect to X. Since $dz/dX=E$ is continuous, x is at least five times continuously differentiable, although E is rough. The entire older part beyond the observed interval contributes just a cubic polynomial in X, encoding four radial moments. The initial surface must be older than the whole interval. Wrapping, non-flat spatial sections or a moving cutoff change the polynomial.

## Two levels of variation

**VERIFIED analytical derivation.** Put $c=A^2/9$ and measure $Q=[E^2]$ from the low-redshift endpoint $X_0$. Smooth division by x and Brownian quadratic variation give
$$
dQ=c\,|dx|/x^2,\qquad Q=b+c/x,\quad b=-c/x(X_0).
$$
Q increases as the cone shrinks. Differentiate five times. Every term except $-c\,x^{(5)}/x^2$ in $Q^{(5)}$ uses at most four derivatives of x, hence is continuously differentiable and of finite variation. Its increments contribute no quadratic variation or cross term. Measure the bracket of each fifth derivative. The denominator is nondegenerate since
$$
d[x^{(5)}]=(32\pi a^5)^2 dQ/(4E^2)>0.
$$
Consequently the entirely reconstructed statistic
$$
\boxed{R=\left(\frac{d[Q^{(5)}]}{d[x^{(5)}]}\right)^{1/4}
=\frac{\sqrt c}{x},\qquad Q=b+\sqrt c\,R}
$$
must lie on one line. The derivative ratio is the density ratio of the two variation measures. Only the *known* expression $-32\pi a^5 E$ is needed for the denominator. Two epochs with distinct R give $|A|=3\,\Delta Q/\Delta R$ and $x=|A|/(3R)$. Hold out the other epochs, then check $x^{(4)}$ and the signs of the reconstructed cone moments. A zero amplitude has no such inverse. A nonzero constant vacuum or a smooth additional contribution to M drops out of the first bracket.

**VERIFIED scale check.** Under $X\to kX$, E scales as $k^{-1}$ and x as $k^4$. Both Q and R scale as $k^{-4}$. The line slope is invariant. The inferred x has only the chosen volume units. One cannot infer physical metres or seconds, the complete prehistory, the action sign, or a full probability law. An additional finite-variation action drift has the same bracket. The stochastic clock might equally be accompanied by smooth matter responses. Its identification as microscopic discreteness remains **UNRESOLVED**.

### Why feedback does not automatically invalidate the bracket

**VERIFIED qualification.** Arbitrary random partitions of Brownian paths can change their quadratic variation. Here the map from X into x is monotone and $C^2$ on compact subintervals. A simultaneous bound justifies using uniform X meshes even with this feedback. Localize x, its first two derivatives and the X interval in bounded sets and rescale the parameter to [0,1]. Approximate all such monotone maps by a deterministic net of polygonal maps with $O(n^{3/4})$ segments and ordinates quantized at $n^{-3/2}$. Linear interpolation has uniform error $O(n^{-3/2})$. Rounding preserves monotonicity and there are at most $\exp[O(n^{3/4}\log n)]$ net elements. For each deterministic map, on n equal parameter cells the Brownian square sum is a sum of independent weighted squared standard normals. Weights are bounded by $C/n$ and sum to the elapsed absolute volume. The Gaussian moment generating function $(1-2t)^{-1/2}$ gives for any fixed positive tolerance a tail bounded by $2\exp(-c_{\rm tol} n)$, using a Chernoff parameter proportional to n. Sum over the net and n. Almost surely these errors vanish by Borel–Cantelli for countably many tolerances. Brownian Hölder regularity with exponent 2/5 bounds the sum of squares of the increment approximation errors by $O(n\,n^{-6/5})$. Cauchy–Schwarz controls cross terms. Extend from rational subintervals by continuity of the limiting measure and exhaust the bounds. Smooth multiplication and ordinary local changes of variable now use Taylor expansion against the same meshes. This argument avoids assigning independent increments to a redshift grid built from the same noise.

## A version avoiding high derivatives

**VERIFIED necessary test.** On any interval ending at L, set $J(X)=(4\pi/3)\int_X^L a(Y)^4(Y-X)^3dY$. For a trial common b below all Q, $c/(Q-b)-J$ must be cubic. Its fourth divided differences vanish on every five points. A common pair b,c must work on disjoint windows. [Exact example](variation.log) checks the residual at the true and an incorrect offset. This test still requires a resolved first quadratic variation. It neither guarantees uniqueness from a finite sample nor removes the need to model the observation process.

**REFUTED inference from coarse data.** With finitely many positive expansion samples one can insert smooth changes to $1/E$ with zero integral between samples, as in [LAW-0166](../LAW-0166/survey/README.md). One can also insert a continuous rough perturbation with endpoints and integral removed by smooth functions. For example, on a gap add a Brownian bridge minus its area times a fixed smooth unit-integral bump vanishing at the endpoints. For a sufficiently small nonzero multiplier the inverse expansion stays positive. This preserves all endpoint radial and transverse distances while changing quadratic variation. The rival demonstrates nonidentifiability on coarse data, without assuming it solves the stochastic field equations. Independent measurement noise makes uncorrected square sums diverge, while finite windows can smooth them to zero. Optical propagation, source motions and the use of a reconstruction prior may dominate. Neither actual F data nor the finite lattice gives access to arbitrarily small Brownian intervals. A physical test needs a demonstrable intermediate scaling range and separate noise controls.

**CONDITIONAL cross-check.** The [angular/radial overlap construction](local/README.md) infers F by an independent mechanism if a local source map exists on a prescribed reference geometry. Applying it on a noise-selected geometry requires a joint proof. Combining the two as simultaneous measurements on one self-gravitating sky without that proof would assume the coupling that needs testing.
