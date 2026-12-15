# When the charge and a neutral pair must have the same curvature

This is an analytical sufficient condition for the two **matter** channels. It is useful even if there is no isolated neutral pole. The assumptions about infinite volume and scattering are substantial. The finite periodic experiment does not establish them.

## Two opposite bounds

Use two equal flavors and a common link measure including both determinants. For a point source let $G(x,t)$ be the conditional charged propagator at fixed links. Take a dressing $z(x,t)$ of unit modulus. Set $D(x,t)=\langle zG\rangle$ and $P(x,t)=\langle|G|^2\rangle$. The second expression is the exact local neutral contraction because the two Gaussian flavors do not annihilate. Extra direct inter-flavor forces could destroy this identity. No Gaussian assumption about the links is needed.

Use a spatial window of V sites, a unit direction e, and a real tilt k. Define $D_k=\sum_x e^{k e\cdot x}D(x,t)$ and similarly for P. Then

$$
 |D_k|^2\le V\sum_x e^{2k e\cdot x}|D(x,t)|^2\le V P_{2k}.
$$

One can use a real part, symmetrize directions and average origins by the same convexity argument. At L=4 all projected x shells are available from 000, 100 and 200 with the same sign and axis averaging. Their zero, combined nearest, and antipodal weights are $(C_0+2C_1+C_2, 2C_0-2C_2,C_0-2C_1+C_2)/4$. Split the antipodal tie equally and multiply by $1,\cosh k,\cosh 2k$. [Finite data](tilt.log) obey the inequality for every saved field, every available forward lag and k=0,.25,.5,1. The largest individual squared ratio is .989628. This test uses a wrapped coordinate. It cannot establish a nonzero imaginary momentum limit on its own.

Consider windows growing with t, $\log V=o(t)$, with temporal extent growing fast enough to remove backward paths. Require the windows to capture the same exponential rates as the infinite-volume transforms in a neighborhood of zero. In particular require no exponential cancellation or dressing line tension that changes the charge energy. Assume the rates $-\lim t^{-1}\log|D_k|$ and $-\lim t^{-1}\log P_{2k}$ exist and coincide with real analytic continuations of the **same** even low edges observed at real momenta, denoted $E_D(ik)$ and $E_P(2ik)$. Taking logs then gives

$$
 E_P(2ik)\le 2E_D(ik).
$$

Independently, at real momentum p assume arbitrarily separated, approximately on-shell opposite charges each of momentum p can approach their summed energy in the neutral channel at 2p. They must have the correct flavor and the measured operator must see the relevant spectral bottom. Equivalently assume a sequence of normalized trial states supported there whose energy expectations tend to $2E_D(p)$. The variational principle gives

$$
 E_P(2p)\le 2E_D(p).
$$

This second bound is a physical input. A periodic Gauss projection with a compensating line is insufficient. A confining theory, soft radiation thresholds, nonanalytic level crossings and vanishing overlaps all require separate checks.

## Threshold equality forces matching derivatives

Write $u=p^2$, $F(u)=E_P(2p)-2E_D(p)$, and $g=2M_D-M_P$. Both signs of u are covered by the two inequalities. If $g=0$, the differentiable F has an interior maximum at zero. Expanding $E_X(p)^2=M_X^2+v_X^2p^2+O(p^4)$ at positive masses gives

$$
 F'(0)=2v_P^2/M_P-v_D^2/M_D=(v_P^2-v_D^2)/M_D=0.
$$

The result holds direction by direction. Equality of quadratic forms in all directions identifies the full Hessian by polarization. Higher orders can differ. For example $F=-u^2$ passes both bounds. With a strict gap, either sign of the slope is possible. More generally if the remainder is bounded by $R u^2$ and each inequality has error at most ε at ±u, then

$$
 |2v_P^2/M_P-v_D^2/M_D|\le (g+\epsilon)/u+Ru,\quad u>0.
$$

A tiny apparent binding error can therefore become a large curvature error. No remainder estimate was fitted here. The projected waves in [mobile](mobile/README.md) also have $\langle\mathrm{Re}(zX_0)\rangle^2\le\langle|X_0|^2\rangle$ at each lag. Their threshold indicators are diagnostics, not g in this theorem.

## The photon and the order of limits

A nondegenerate analytic inverse near **zero four-momentum** invariant under independent signed axis permutations has zero cross terms and equal diagonal Hessian entries. For the photon, local Abelian gauge invariance and parity allow one leading quadratic two-derivative term built from the field strength. Sign flips kill every product of distinct planes, and permutations equate the six squares. Provided this derivative expansion has a positive, nonzero coefficient, there are no other low fields mixing with it and continuation is physical, its massless speed is one in supplied equal units. An isolated light scalar branch with regular expansion $M_0^2+Z\sum p_\mu^2+O(p^4)$, $Z>0$, approaches that same speed **as its gap vanishes** if the higher coefficients and inverse Z stay bounded. Thus a possible common speed without independent speed fits requires a scaling family, the two matter inequalities and threshold saturation along it. None proves that this family exists at finite renormalized charge.

For a finite massive state the pole sits away from the origin. Even the positive nearest-neighbor inverse $m^2+2\sum(1-\cos p_\mu)$ has $v^2=M/\sinh M<1$ at positive M. The improved face value at .1 is 1.00000439 in speed. Equal axes alone do not force exact common speed. An unresolved permutation multiplet can fail even more strongly, as shown by the [tilted rival](pairs/README.md).

There is another obstruction even for unbound free particles. Hold a nonzero integer mode vector n fixed, $h_L=2\pi/L$ and a positive rest mass M fixed. With a unique free minimum at zero and regular positive curvature $c^2$, the minimal two-body energy at $h_L n$ is

$$
 2M+\frac{c^2h_L^2}{2M}\min_{j\in\mathbb Z^3}
 (|j|^2+|n-j|^2)+O(h_L^4).
$$

Indeed the trial partition 0,n costs $O(h_L^2)$, forcing each minimizing momentum into the quadratic neighborhood, hence bounded mode indices modulo L. For each component $2[j^2+(n-j)^2]=n^2+(2j-n)^2$. The latter square has minimum zero for even n and one for odd n. Consequently the naive squared-speed estimator at the exact threshold tends to

$$
 c^2\left(1+\frac{\#\{\text{odd components of }n\}}{|n|^2}\right).
$$

For 100 and 110 the apparent speed tends to $\sqrt{2}c$ even as the momentum goes to zero. For 200 and 220 it tends to c. Taking infinite volume at fixed physical momentum first removes this particular bias. This expansion is not uniform as M goes to zero. At L=4 even equal sharing need not minimize the full lattice dispersion. [Interval checks](pairs/certified.txt) settle the finite free boxes separately.

[Lean](Mobile.lean) proves the finite-list inequality for integer coordinates, the parity cost and polynomial reductions, which also apply after clearing rational denominators. [Z3](guards.py) checks real inequalities and countermodels. Limits, analyticity, variational accessibility and the field content remain analytical assumptions. The proof constrains a threshold under these assumptions. It neither constructs a charged asymptotic state nor excludes a different photon speed in the measurements.
