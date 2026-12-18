# Agent B's band-limited proposal

[New review #647](https://github.com/prabhatg/no-time-physics/pull/647) · [Response protocol](review-plan.md) · [Arb calculation](effective.py) · [Intervals](effective.log)

**At r=4 the signed mean has calculable flat analytic corrections.** In the [304 variables](../LAW-0304/spectrum.md) write $y=z/r^2$, $f=r^2(F-D)=X+c r^2\log(1+UX/r^2)$ with $X=x_1(y)$, $c=\sqrt6/(2\pi)$ and the inherited endpoint U. Define $b=1.510214644222\ldots$, the first lip zero, and $\rho(t)=-\operatorname{Im} f(-t+i0)/\pi$. Remove the unit massless pole and the spectrum through b.

$$f(y)=1/y+\int_0^b {\rho(t)\over t+y}\,dt+A(y),\qquad
A(y)=\sum_{j\ge0}a_j y^j,\quad |y|<b.$$

This equality holds away from the physical slit, with analytic continuation for A across its interior. The inherited [302 winding argument](../LAW-0302/spectrum.md) excludes interior dressing singularities here. On the slit the imaginary part has the nonpositive sign up to b. Subtracting the pole leaves a logarithm at zero with vanishing indentation contribution. Cauchy integration gives the remainder as the average of $f(w)/(1-y/w)$ over the outer circle $|w|=b$, using conjugate boundary values at the slit. Expanding uniformly on smaller disks gives
$$a_j={1\over\pi}\Re\int_0^\pi f(b e^{i\theta})(b e^{i\theta})^{-j}d\theta.$$
This local representation avoids any assumption of an unsubtracted positive measure at arbitrarily large momentum. The coefficients refer to f in dimensionless units. Transferring them to an inverse action requires series inversion and curvature data.

| j | Coefficient | Conservative absolute radius |
|---:|---:|---:|
| 0 | −.32110325098 | 5 × 10⁻¹² |
| 1 | +.08115739535 | 4 × 10⁻¹² |
| 2 | −.02436848764 | 5 × 10⁻¹² |

[Signed interval replay](signed.log) isolates the root using the historical Bessel series. Bracket b within $10^{-13}$ of its displayed center using opposite signs and the derivative certificate. On this annulus $|X|<6.783$, $|X'|<4.813$ and the dressing derivative has modulus below 1.158. The log continuation agrees with its principal value on the arc since $U|X|/16<1/2$. The [integration](effective.py) uses analytic complex balls with branch checks, truncates the Bessel series before index 32 (absolute remainder below $10^{-37}$ including the inherited tail), and pads by a radial derivative bound times the bracket width. These are certified integrals conditional on the written representation. For example after the quadratic term the geometric tail is at most $1.158(6.783)(|y|/b)^3/(1-|y|/b)$.

**What survives.** The retained pole plus integral is positive as a spectral measure. The analytic correction is compatible with that low-cut statement. It does not establish a unitary interacting effective theory. In fact even changing an arbitrary constant subtraction cannot turn the remainder into a positive heavy spectrum at fixed low cut. A nonnegative tail $\int_b^\infty d\mu(t)/(t+y)$ is decreasing, whereas $A'(0)>0$. A derivative counterterm changes the question. This strengthens the earlier fixed-contact result when the low cut is specified. It does not remove the [303 sign recurrence](../LAW-0303/inversion.md). An invariant band still contains null waves of arbitrary spatial frequency.

**What is free.** A term $\xi R\phi^2$ vanishes at every flat momentum. Even exact knowledge of the entire flat function permits the two [303 curved completions](../LAW-0303/gravity.md), with coefficients 1/2 and 1/6 in the specified conventions. No third number follows either. Our [null source test](sources.md) has nonzero Ricci tensor but R=0, so it deliberately tests a different coupling. A nonzero-trace held-out source is still needed. The flat coefficients are fixed only after choosing the layer kernel, the Poisson ensemble, r and a subtraction endpoint. Actual counts alone do not select those assumptions.
