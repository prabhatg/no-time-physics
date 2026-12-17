# Can the crossing emit a gauge quantum?

This is a test of the bare crossing at total momentum zero under the first derivative of the hopping with respect to charge. Subtract the common static minimum. In a box, emitted momenta are discrete. A continuum energy match is a statement about the infinite lattice dispersion. No lifetime, interacting pole or finite-charge perturbative error is assumed.

## The projected orbital approaches resonance

Use the [six-dimensional reduction](../LAW-0179/dynamics.md), $D=\mathrm{diag}(2,2,2,4,4,4)$, $q_i=2\sin(k_i/2)$, $Y=D^{-1}X/2$. Direct multiplication gives
$$
 K_6=D(I-YY^\dagger)D,\qquad
 Y^\dagger Y=I-(|q|^2 I-qq^\dagger)/16 .
$$
The nonzero spectrum is that of $(I-YY^\dagger)^{1/2}D^2(I-YY^\dagger)^{1/2}$ on its range. Since $D^2\ge4I$, the minimum positive frequency at nonzero k is at least $|q|/2$. This also holds for omitted dark modes at 2. Thus
$$
 \omega\ge |q|/2 > h=\|\sin k\|/2
$$
away from zero in the first zone. No finite-momentum single photon can balance the recoiling projected lower band. The zero harmonic is fixed.

Normalize a mode λ by a unit eigenvector of K and let $A_{\lambda i}=(U^\dagger X)_{\lambda i}/\sqrt8$ in midpoint coordinates. Two orientations of the first-order hop give the vertex $-\sum_i\sigma_i\cos(k_i/2) A_{\lambda i}/(2\sqrt{2\omega_\lambda L^3})$. In this real basis the Pauli square is scalar. Averaging over the initial spin gives equal weight for each final helicity. Put
$$
 B_\lambda=\sum_i A_{\lambda i}^2\cos^2(k_i/2)/(8\omega_\lambda L^3).
$$
The magnitudes of the negative virtual energy term and the squared norm of the first-order one-photon component are respectively
$$
 C_p=\frac12\sum_{k,\lambda}B_\lambda[(\omega_\lambda-h)^{-p}+(\omega_\lambda+h)^{-p}],
 \quad p=1,2 .
$$
The quadratic hopping term averaged over the vacuum at zero initial momentum cancels between opposite orientations. The static self energy is a separate finite additive term. These are perturbative **coefficients**, without powers of e. They concern the crossing, which is an excited band energy.

| L | Minimum detuning | $C_1$ | $C_2$ | $C_1/L$ | $C_2/L^4$ |
|---:|---:|---:|---:|---:|---:|
|8|.03455|.785|12.33|.0981|.003011|
|16|.004450|1.697|196.07|.1061|.002992|
|32|.0005604|3.525|3,138|.1102|.002993|
|64|.00007018|7.183|50,217|.1122|.002993|
|128|.000008777|14.500|803,527|.1133|.002993|

[Mode sums](modes.log) use independent sign reflections in the first octant for these invariant contractions. A single axial mode proves divergence. For $a=\sin^2(k/2)$ the low transverse root $x=\omega^2$ solves $x^2-(16-2a)x+16a=0$, hence $x=a+3a^2/16+O(a^3)$. Since $h^2=a(1-a)$, the detuning is $19|k|^3/256+O(|k|^5)$. The transverse A norm squared tends to 2 by the block at zero. At $k=2\pi/L$ this gives $B_\lambda$ of order $L^{-2}$. Positive terms alone force growth at least proportional to L and $L^4$ respectively. The table does not establish exact asymptotic constants. At L=64 even e=.01 gives $e^2 C_2>5$. This is a small-denominator obstruction to uniform ordinary perturbation theory. It does not demonstrate zero exact residue. The ground-cloud overlap instead involves an integrable inverse frequency with no recoil denominator.

## The full orbital reaches resonance

The negative curvature in the [bare lower band](band/README.md) changes the small-k sign of $E_-(-k)+\omega(k)$. On the positive first axis put $w=\omega$, $x=-2-w$. A zero requires
$$
 u=\frac{x^3-4x}{x^2-2}=-2\sin k,\qquad
 a=\frac{w^2(16-w^2)}{16+2w^2},\qquad
 u^2=16a(1-a).
$$
[Exact isolation](shell.log) gives the unique positive solution in $0<w<1.1$ bracketed by 1768739/2073335 and 434752/509621. The induced bracket in a is narrower than $10^{-9}$. Here $.63<a<.65$, $x<-2$, $u<0$ and $w^2<1$ select the correct band, sign and photon. Above π/2 the derivative of −2 sin k is positive. The orbital derivative is the strictly positive contact probability. Also $da/d(w^2)>0$ since its numerator is $256-32w^2-2w^4$. Both energies increase at this crossing.

Direct diagonalization using twelve corners gives $k=1.84779419486$, $w=.85308886408$, slope .72639707. The full vertex replaces the factor 1/4 from the two uniform corners by the product of the initial 1/2 and the final contact amplitude. Its spin-averaged squared weight per transverse mode, with the volume factor removed, is .35877742. This is nonzero even analytically. At this k the transverse mode below frequency 2 cannot be orthogonal to the link coupling, since that would leave only bare frequencies 2 or 4. The transverse cosines equal one and both corner overlaps are nonzero. A ray proportional to (1,.031,.013) gives roots at first components 1.85075737 and 1.85041359, weights .35762 and .35814. The axial degeneracy can split. Spin averages use the summed polarization weight in a degenerate subspace or the real midpoint frame. These kinematics give a weak-coupling decay channel. They do not settle the dressed dispersion at e=1.
