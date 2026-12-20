# A unique linear response correction for the four-dimensional target

This is an analytical follow-up to [the obstruction](family.md) with a [separate forecast](port-plan.md). It separates the equation from what couples to a probe. For the smooth Gaussian target only, write $A=1+M$, $z=s/2$, $q(a)=a^3 e^{-a}$,
$$
H=\int_0^\infty\frac{q'(a)}{z+a}\,da,\quad R=\frac1{A-H}-\frac1A,\quad R_\lambda=(1+\lambda s)R .
$$
The contact has been removed before reading the response. The direct inverse has signed spectral weight. **Can one universal local derivative at one port make the entire response positive at all masses?**

Yes, for this target within unit-intercept linear readouts. On the upper cut $s=-t+i0$, the density is
$$
-\frac{\mathrm{Im}\,R_\lambda}{\pi}=
\frac{(1-\lambda t)q'(t/2)}{|A-H|^2}.
$$
Since $q'(a)=a^2(3-a)e^{-a}$, the only possible choice is $\lambda=1/6$. Any other linear factor leaves an open interval with negative density. The nonnegative mass shift never changes that crossing. [Lean](Inverse.lean) proves the universal polynomial implication by constructing a point between the two zeros.

For sufficiency there is a direct positivity proof without relying on a numerical branch cut. With $P=1+s/6$, use $\int q'=0$ to obtain
$$
J=PH=\int_0^\infty \frac{a^2(3-a)^2 e^{-a}}{3(z+a)}\,da,\qquad
\frac1{R_{1/6}}=\frac{A^2}{J}-\frac{A}{P}.
$$
J is a positive Stieltjes integral. Both terms of the final expression have positive imaginary part in the upper half-plane. The sum is positive on the positive real axis since $0<H<1$. By reflection and the Stieltjes characterization, its reciprocal is Stieltjes. As $s\to+\infty$, $H\sim24/s^2$, hence $sR_{1/6}\to4/A^2$. The origin has unit residue only at M=0. The massless continuous weight is therefore three. The original direct response has total signed weight zero. The [numerical contrast](port.log) integrates the smooth density to 150 and compares to the defining integral at four positive arguments, including both wrong slopes. The maximum error is below $10^{-13}$ in this test. These truncation checks are numerical.

The derivative is dimensionless. If s denotes physical squared Euclidean momentum times $k^2$, its coefficient with respect to squared momentum is $k^2/6$. An independent source coupling or instrument must supply this operation. A symmetric real derivative at both ports would square the sign-changing factor and fail. A positive two-point function for this modified response can be specified by a generalized free field with these spectral weights. That construction does not implement the microscopic event circuit. The Gaussian profile is the target of an approximation in [family.md](family.md), outside the finite-layer class. Approximation of the mean symbol does not control relative signs far along the cut. This correction is a candidate for a new dynamics or detector test. It does not resolve the noise theorem in [four.md](four.md), derive a photon or select gravity.
