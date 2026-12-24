# Independent exact challenge

Use two scalar internal strains b and d in a longitudinal channel with e = div u. Only θ is the additional spin phase. Take positive kinetic and strain energies

$$
2T=\rho|\dot u|^2+I[(\dot\theta+\beta\dot b)^2+\dot b^2+\dot d^2],
\qquad
2U=\rho s^2[e^2+(b-e)^2+(d-e)^2]+I[v^2|\nabla\theta|^2+w^2|\nabla b|^2+z^2|\nabla d|^2].
$$

Linear coupling to prescribed spins remains the 0476 one. The background is homogeneous. In a finite slab use displacement zero at both ends, Neumann internal fields and q = nπ/(slab length), n positive. Longitudinal displacement has the sine profile and all remaining amplitudes have cosine profiles. The amplitude of e is q times the displacement amplitude. Work by the clamping actuator must be counted. For dynamic spin coordinates include a positive local spin cost large enough to dominate the negative static correction. Local spin response and the pole tensor must be distinguished.

Set $Y=(\omega/qs)^2$, $V=(v/s)^2$, $W=(w/s)^2=1+\beta^2 V/(V-1)$, $Z=(z/s)^2$, $\varepsilon=Iq^2/\rho$. The three internal equations at prescribed e give

$$
 \theta/b=\beta Y/(V-Y),\quad
 B=b/e=\left[1+\varepsilon\left(W-Y-\beta^2 VY/(V-Y)\right)\right]^{-1},\qquad
 D=d/e=[1+\varepsilon(Z-Y)]^{-1}.
$$

All choices of Z have the same θ/e at imposed motion and the same static phase-mediated G. They agree **exactly** with the original driven transfer at Y = 1 because B = 1 there. Away from Y = 1, B differs from unity but remains common to both completions. Free pulses instead test

$$
 f(Y)=1-Y+(1-B)+(1-D)=0 .
$$

The observed speed approaches s as q tends to zero. For $0<Z\le1$ and $\varepsilon(1-Z)<1$ at the measurement q, both B and D are finite, positive and increasing on [0,1]. Thus f decreases strictly, and the first longitudinal eigenvalue lies in [Z,1], with no internal pole in the interval. At Z=1 this gives Y=1, hence zero observable residual. At Z=31/32 and ε=.001 the residual is strictly positive and the product is only 0.499002 times the conjectured minimum. At Z=1/2 the factor is 7.99151. [Rational bisection](auxiliary.py) brackets the slow root at both this ε and ε=10⁻⁷, without subtracting nearly equal floating-point quantities. The bare high-frequency front speeds squared in units of s² are 3, Z and two positive values with sum $V(1+\beta^2)+W$ and product VW. For the chosen speeds even the sum is below $c^2/s^2=4V$. The gradient and kinetic terms involve first derivatives only. Hyperbolicity and the energy estimate apply without a high-q cutoff to this linear model.

The retarded inverse at fixed mode is $[K-(\omega+i0)^2 H]^{-1}$ with H the kinetic matrix. For nonzero q, H and K are positive definite, so mass normalization gives independent positive quantum oscillators. For any observations paired with conjugate forces, the spectral matrix at positive frequencies is a sum of positive outer products. The transfer θ/e under feedback is instead a ratio. A common weak damping from a local bath coupled to b preserves equality of these transfers between completions, with the original amplitude recovered as damping vanishes. Sealed or permeable boundaries other than the selected slab require their own model. The example makes no claim that liquid water realizes the constitutive parameters. Force-to-displacement response distinguishes the completions. This is precisely the missing observable.
