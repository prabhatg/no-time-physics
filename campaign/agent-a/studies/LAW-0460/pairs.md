# H23a · Can two internal rotations bind at zero mass?

## What comes from the rotation

Use [0459's normalized action](../LAW-0459/model.md). With $U^\dagger\partial_i U=i\tau_a L_i^a$, the Lie bracket of two gradients is antisymmetric, proportional to $L_i\times L_j$. It cannot itself be a symmetric spin-two particle. Write $G_{ij}=L_i\cdot L_j$, $T={\rm tr}\,G$, $Q=G-T\,1/3$. Q is a spatial symmetric traceless tensor with five components. The spatial Skyrme energy contains the positive invariant

$$
\sum_{i<j}|L_i\times L_j|^2
=\tfrac12(T^2-{\rm tr}\,G^2)
=T^2/3-\tfrac12 Q_{ij}Q_{ij}.
$$

At fixed T the cost falls as the quadrupole grows. Positivity of G bounds $Q^2\le 2T^2/3$. The minimum at fixed positive T permits rank one with commuting gradients. It would be incorrect to infer a bound state or the magnitude of an attraction from the sign of the shear term alone. The [separate pion calculation](matter.md) tests the literal four-point vertex.

There is also a geometric obstruction. For one smooth orientation, G is the pullback of the round metric on SU(2). Where the spatial map is invertible, varying it is locally a coordinate displacement on that target, $\delta G=\mathcal L_\xi G$. The principal part $k_i\xi_j+k_j\xi_i$ has zero transverse traceless projection, even after trace removal. Constant noncommuting gradients violate the Maurer–Cartan identity. In four dimensions this Gram matrix has rank at most three and is positive semidefinite. Around the uniform vacuum G starts at second order. To get a genuinely independent tensor try a collective pair fluctuation. See [Skyrme strain](https://arxiv.org/abs/hep-th/0103026).

## The strong extra hypothesis

At zero pion mass [0459](../LAW-0459/gravity.md) obtained a positive shear weight $W(u)=u^2/(160\pi)$ in invariant mass squared u. Introduce a **chosen** cutoff $\Lambda$, define $s=u/\Lambda^2\in[0,1]$ and absorb overall factors in the probe. Retaining this scalar spectral shape for each of five spatial components at finite momentum is an extension. The old calculation in the timelike rest frame did not imply this continuation.

At each location give the pair channels real amplitudes $f_A(s)$ and conjugate momenta $p_A(s)$ in $L^2(ds)$. All frequencies and wave numbers below are in cutoff units with reference speed one. For one component let $w(s)=s$, read $B=\langle w,f\rangle$, and use

$$
\mathcal H=\frac12\int_0^1[p_s^2+v_s^2|\nabla f_s|^2]ds+
\frac12\int_0^1\!\int_0^1 st(f_s-f_t)^2\,ds\,dt .
$$

Sum over A. The last term postulates reciprocal exchange **between pair channels**. Each pair of forces is opposite. With closed boundaries $\int d^3x\,ds\,p_s$ is conserved, so a uniform displacement has zero cost. Energy is conserved with flux $-\int v_s^2 p_s\nabla f_s\,ds$. For a drive $JB$ added to the Lagrangian the supplied power density is $J\dot B$. The Hamiltonian is local in the supplied spatial coordinates. Locality of this exchange in the original elementary rotations has not been established. The label s is an invariant-mass label of the uncoupled spectrum, not an extra physical distance.

**Where the derivation stops.** An internal rotation of the original field preserves its Gram matrix. It cannot generate $Q\mapsto Q+C$ for arbitrary constant traceless C. At zero T only Q=0 is allowed. Even in an effective theory a quadratic cost and generally $\operatorname{tr}(Q^3)$ are symmetry allowed. With the quadratic term tuned away a negative cubic along some ray dominates a positive quartic near the origin. The new difference symmetry is a further postulate. It is testable and cannot be credited to the old torque conservation.

## Exact spectrum in the extended model

With common speed one the mass operator is $H_g=M_s-g|w\rangle\langle w|$, where $M_s$ multiplies by s. Expanding the difference energy gives exactly $g=2$ in this normalization. For $m=\int sf_s ds$,

$$
\langle f,H_g f\rangle=\int s(f_s-2m)^2ds+(2-g)m^2 .
$$

Thus $g<2$ has no zero eigenvector, $g>2$ is unstable on a constant trial vector, and at 2 the normalized eigenfunction is exactly 1. Zero is also the bottom of the continuous spectrum. The constant is square integrable because the free weight vanishes sufficiently fast. More generally a separable channel needs $g^{-1}=\int w^2/s$ and $\int w^2/s^2<\infty$ for a normalizable zero at the edge. For a power $w^2\sim s^\nu$ the latter requires $\nu>1$. This distinguishes a genuine delta weight from a divergent susceptibility alone.

For Euclidean $x>0$ solve $(H_g+x)f=w$ by taking its overlap with w. This is the [rank-one resolvent formula](https://arxiv.org/abs/0810.2750). At criticality

$$
\Pi(x)=\int_0^1\frac{s^2 ds}{s+x}=\tfrac12-x+x^2\log[(1+x)/x],
\qquad \chi(x)=\frac{\Pi(x)}{1-2\Pi(x)}
=\frac{1}{4x}+\frac14\log(1/x)-\frac12+o(1).
$$

The point weight is $Z=|\int s\,ds|^2=1/4$. The total is $\int s^2 ds=1/3$, so **75%** of this probe's weight enters a threshold pole. This fraction depends on the spectral normalization, probe and ultraviolet shape. Even another exact difference kernel with pair-space kinetic weight changed can move it. For example replacing the kinetic norm by $\int (1+s)f^2ds$ keeps the static kernel and gives constant-mode residue $1/6$ with the same linear drive.

Analytic continuation to $x=-u-i0$ gives the remaining density

$$
\rho(u)=\frac{1}{4[(1+u\log((1-u)/u))^2+\pi^2u^2]},\qquad 0<u<1 .
$$

Its integral is 1/12. The first moment is $1/4-2/9=1/36$. [Quadrature and direct diagonalization](spectrum.py) check both moments, reconstruct the resolvent at five x values, and resolve the approach to the edge with 8 through 512 channels. At $g=1.8$ the uniform static response is 5. At 2.02 there is already a negative eigenvalue −0.0050873 in cutoff squared units. Ordinary oscillator spectra remain bounded below at exactly 2. The zero coordinate in a finite box is a free coordinate requiring preparation, not a unique oscillator ground state.

## A stronger attack than detuning

Keep the entire zero-momentum spectrum, drive, inertia, shift and mean squared speed. Change only $v_s^2=1+a(s-1/2)$ with $a=\pm0.4$. Write $E=\omega^2$, $h=ak^2$, $b=1+h>0$, $t=(E-(1-a/2)k^2)/b$. The response is $\Pi(-t)/(b-2\Pi(-t))$. A pole must solve

$$
h=2t+2t^2\log[(1-t)/(-t)].
$$

For $a<0$ there is a unique pole below the shifted band at small nonzero k. For $a>0$ the effective attraction $2/b$ is subcritical at every $k\ne0$. Below the edge $\Pi\le1/2$ and inside the band the numerator of the eigenfunction fails to vanish at its singularity. Above the band an attractive rank-one term cannot give an eigenvalue. Thus the zero-momentum delta has **no traveling eigenstate** in this rival.

Continue the retarded logarithm through the cut with imaginary part $+\pi$ on its upper lip. The lower-half-plane root has, for positive a,

$$
{\rm Re}\,E=k^2+h^2[1/2-\tfrac14\log(2/h)]+o(h^2),\qquad
-{\rm Im}\,E\sim\pi a^2 k^4/4 .
$$

The last quantity is the pole half-width parameter in squared frequency. The decay rate in frequency scales as $k^3$, since $\omega\simeq k$. It describes redistribution into a continuum in a closed system. No irreversible microscopic dissipation is required.

|k|Re E, positive a|−Im E|Ratio to leading width|E, negative a|Point weight, negative a|
|---:|---:|---:|---:|---:|---:|
|0.5|0.247323|0.005171|0.658|0.245572|0.2850|
|0.25|0.062146|0.0004132|0.842|0.062069|0.2646|
|0.125|0.015589|0.00002885|0.941|0.015587|0.2554|
|0.0625|0.0039031|0.000001880|0.980|0.0039031|0.2519|

[Computed values](spectrum.log). At k=0.5 the largest positive-a line falls from 0.04935 at 256 channels to 0.02744 at 512. Negative a retains 0.28497. A finite emulator always has discrete real eigenfrequencies. Its apparent narrow line must be tested for convergence before assigning it to a particle.
