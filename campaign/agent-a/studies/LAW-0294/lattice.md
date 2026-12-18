# Agent B's lattice alternative

[B #626](https://github.com/prabhatg/no-time-physics/pull/626) suggested using spacetime permutation symmetry. Three different claims must be separated. A common lattice dispersion closes certain decay channels. A Euclidean symmetry protects the leading kinetic terms. A local real-time update can enforce finite support. The following models do not yet achieve all three with interacting chiral matter and gravity.

## Decay closure and a real-time proof

Use unit spatial spacing initially, $w^2=\sum_i4\sin^2(k_i/2)$. Each component is the chord $|e^{ik_i}-1|$. Multiplication of phases gives its triangle inequality including reciprocal lattice wraps. Combining the three by the Euclidean norm preserves the bound. For two nonzero lattice momenta it is strict. If the sine supports overlap, the half-angle addition inequality is strict in that component. For disjoint supports the vectors are orthogonal.

For $E=f(\sqrt{m^2+w^2})$, take f strictly increasing on nonnegative arguments, with f(0)=0, satisfying the chord inequality $x f(y)\le y f(x)$ for $0\le x\le y$. This includes identity and $2\operatorname{asinh}(x/2)$ by concavity. Summing the two chord bounds gives subadditivity. Apply the norm inequality again on (mass,w). [Lean](Lattice.lean) proves these reductions, including strict conversion and Cherenkov inequalities, with phase periodicity and sine addition as premises. Iterate the mass triangle for more daughters. A radial w increasing with w(p)/p nonincreasing also suffices, except that strict photon splitting needs a strict step. A linear collinear equality survives ordinary concavity.

A single normalized massless polynomial $w^2=s+a_2s^2+\cdots+a_n s^n$, $s=p^2,n\ge2$, positive to infinity, has positive leading coefficient. [Doublet.polynomialRatio](Doublet.lean) proves by Horner induction that $w^2/s$ eventually increases. Equal sharing then beats the parent energy. This does not rule out local coupled fields whose eigenvalues are nonpolynomial. The [doublet](local.md) gives a counterexample with multiple fronts.

**Analytical leapfrog proof.** Advance the scalar equation by
$\phi_{n+1}=2\phi_n-\phi_{n-1}+\tau^2(\Delta_{\rm lat}-m^2)\phi_n$.
An initially compact two-slice disturbance expands by at most one neighbor layer per step. The standard conserved mode energy is proportional to $(u_{n+1}-u_n)^2+\tau^2(m^2+w^2)u_{n+1}u_n$ for real amplitudes. It is positive definite for $0<\tau^2(m^2+w^2)<4$. Treat the zero mode separately and avoid the double root at the upper endpoint. The positive phase is $\theta=2\arcsin(\tau\sqrt{m^2+w^2}/2)$.

At τ=1/2 and $0\le m<2$, append a fourth phase $\eta=2\arcsin(m/2)$ and map four phases to the unit vector
$X(k,\eta)=\tfrac12(e^{ik_1},e^{ik_2},e^{ik_3},e^{i\eta})$ in eight real dimensions. Angular distance from the origin vector X(0,0) equals θ. More generally for $4\tau^2\le1$ multiply each phase by τ and append a constant component $\sqrt{1-4\tau^2}$. Distances depend only on differences of phases. The spherical triangle inequality handles the convex arcsine automatically.

* For photon splitting add two steps with zero fourth phase. For conversion add steps with fourth increments η and −η. For Cherenkov radiation add η and zero. Reciprocal wraps change nothing.
* Equality would require the intermediate vector on the shorter great-circle arc. Each case has two identical fourth coordinates among the three vectors. A coordinate of fixed magnitude cannot stay at that same complex value at two distinct points on a shorter great-circle segment while maintaining that magnitude at a third interior or endpoint point. Explicitly the intermediate vector is a positive linear combination of the two endpoints with coefficients A,B satisfying A+B>1 and $|A-B|<1$. If endpoints agree in a nonzero coordinate its magnitude would grow. If the intermediate agrees with one endpoint, equality would require $|1-A|=B$ or $|1-B|=A$, also impossible. The antipodal case is excluded by the stated stability range.
* The three one-to-two processes therefore have strict closure for nonzero emitted modes. The sum of two outgoing positive phases is less than 2π, leaving no extra temporal alias. This proof does not settle arbitrary high-multiplicity Floquet processes or construct an interacting unitary gauge automaton.

The real-time update has no Euclidean time–space permutation symmetry. Its causal support is a count of neighboring updates. Conversely a positive Euclidean transfer matrix does not imply strict support for continuous real-time evolution.

## Wilson lattice loop calculation

Take compact U(1) with Wilson plaquettes, one Wilson Dirac fermion with r=1 and critical mass subtraction, physical spacings $b=(1/\xi,1,1,1)$ and tree-matched physical speeds. The gauge action uses plaquette weights $\prod b/(e^2 b_i^2 b_j^2)$ multiplying $1-\cos\theta_{ij}$. Fermion differences carry $1/b_i$. At ξ=1, reflections and permutations of all four Euclidean axes force equal coefficients for each fermion kinetic component and for every plaquette orientation. Field normalizations can differ. In a symmetric phase with the standard field representations, gauge symmetry, locality and no other background spurions, the resulting **relative dimension-four speed shift is exactly zero**, including at one loop. This does not exclude all possible operators for new representations or an asymmetric state.

**Analytical reduction.** Use Feynman gauge and dimensionless loop angles q. Write $s_i=\sin q_i/b_i$, $c_i=\cos q_i$, $W=\sum(1-c_i)/b_i$, $P=s^2+W^2$, $H=2\sum(1-c_i)/b_i^2$, $L_i=s_i c_i+W\sin q_i$. Integrate over the Brillouin zone with measure $d^4q/[(2\pi)^4\prod b_i]$. The electron inverse correction per e² is the integral of

$$Z_j=\frac1H\left[-\frac{b_j^2}2-\frac{N'_j}{P}+\frac{2N_j L_j}{P^2}\right],$$

$$N_j=(c_j-3)s_j+W\sin q_j,\quad N'_j=(c_j-3)c_j-\sin^2 q_j+2 b_j W c_j.$$

The link vertex is $\sin(q_i/2+b_i p_i)+i\gamma_i\cos(q_i/2+b_i p_i)$. For $i\ne j$, $V_i\gamma_j V_i=\gamma_j$. Differentiating vertex and propagator gives the two N terms. The two-photon contact gives the first term. For the Dirac polarization in the ij plane, differentiate twice in direction j and integrate by parts with a common infrared regulator. For $X=(W,s)$, $\partial_j(X/P)$ is the reflected $\partial_j X$ divided by P. The trace reduces to

$$Z^D_{ij}=\frac{2-4(\sin q_i\sin q_j-2L_i L_j/P)^2}{P^2}.$$

The seagull is external-momentum independent here. The compact plaquette quartic contributes $Z^g_{ij}=-[b_j^2(1-c_i)+b_i^2(1-c_j)]/H$. This term is absent in the noncompact Gaussian control. Compare $Z_2-Z_0$ with half the 12 minus 10 polarization difference. In the common physical central momentum cube the leading infrared terms proportional to $(k_2^2-k_0^2)/k^6$ and $k_1^2(k_2^2-k_0^2)/k^8$ cancel by exchange. The remaining singularity is integrable. Use identical physical midpoint pitch, with ξN temporal and N spatial points on each axis. These are integration grids, not finite-box physical spectra.

![Wilson loop grid convergence](wilson.svg)

[Arb sums and numerical refinement](wilson.log) for $(v_e-v_\gamma)/e^2$ give the following.

| ξ | N | Value |
|---:|---:|---:|
| 1 | all symmetric | 0 exactly |
| 2 | 8 | 0.0070618757417 ± 9.5 × 10⁻¹⁵ |
| 2 | 16 | 0.0068083320866 ± 5.0 × 10⁻¹⁴ |
| 2 | 64 | 0.0067715882 numerical |
| 2 | 96 | 0.0067705196 numerical |

The finest grid changes by $1.07\times10^{-6}$ from N=64. Interval radii enclose finite sums only. At N=96 the electron, Dirac photon and compact photon contributions are −0.07619656, 0.00237497 and −0.08534204. Omitting the plaquette term changes even the sign. The inferred compact difference is about 0.000621 for $e^2=4\pi/137$. It requires anisotropy matching. This finite lattice correction, the parent power sensitivity and the new continuum logarithm are distinct quantities.

## Higher momentum, sky directions and data

Restore spacing a. For massless gauge quanta $\cosh(aE)=1+w^2/2$ with $k_i=a p_i$. The free Wilson pole instead has

$$\cosh(aE)=1+\frac{\sum\sin^2 k_i+W^2}{2(1+W)},\qquad W=am+\sum(1-\cos k_i).$$

Set $C=\sum\hat p_i^4$. Expanding in the threshold scaling $am=O((a|\mathbf p|)^2)$ gives $E^2=m^2+p^2-A a^2 p^4+\cdots$ with $A_\gamma=(1+C)/12$ and $A_f=(1+C)/3$. The leading collinear conversion inequality for $u=x(1-x)$ is
$m^2\le(1+C)a^2 K^4 u(1/4-u)$. Deviating by an angle costs a positive quadratic leading momentum excess, so changes to the optimal angle affect higher orders. The optimum is $u=1/8$, smaller fraction 0.146447, and $K^4=64m^2/[(1+C)a^2]$. [Arb trials](sky.log) check both sides at 0.999 and 1.001 of the leading cut at am=$10^{-8}$. These checks do not establish an exact global lattice threshold. Leading collinear Cherenkov emission stays closed since the charged softening is stronger. Dimension-four mistuning changes both conclusions.

Replacing every derivative sine by $\sin k+\sin^3 k/8$ in the free Dirac symbol matches the gauge quartic [exact expansion](sky.py). Covariant multi-link paths can implement this stencil. Extra temporal hops require a fresh positivity check, and interaction corrections require separate improvement coefficients. This modification does not inherit a proof for the original action.

* **Survival.** Require closure at [1.42 PeV](https://arxiv.org/abs/2210.14817) with electron mass 0.511 MeV. The inverse-spacing proxies are $6.98\times10^{14}$ GeV on an axis and $5.70\times10^{14}$ GeV on a body diagonal. Neither is a likelihood exclusion. They assume physical lattice axes, tree coefficients, and appreciable attenuation if open.
* **Timing.** Group delay per propagation time is $(1+C)a^2 E^2/8$, giving $a^2 E^2/4$ on an axis and $a^2 E^2/6$ on a body diagonal. For an expanding background use $(E_h^2-E_l^2)\int_0^z(1+z')^2 dz'/H(z')$ as the energy-distance factor D, assuming fixed proper a. Mapping the [LHAASO GRB 221009A quadratic scale](https://arxiv.org/abs/2402.06009) of $6\times10^{-8} E_{\rm Pl}$ gives illustrative inverse spacings $2.99\times10^{11}$ and $2.44\times10^{11}$ GeV. Source lags, orientation and expansion are inputs.
* **Information.** For two independent Gaussian delays with equal D and standard error σ, Fisher information on $a^2$ is $(D/\sigma)^2(1/16+1/36)$, 13/9 times one axis. Profile one unknown common lag and the information is $(D/\sigma)^2/288$, 1/18 of the known-lag single-axis value. Multiply by $4a^2$ for information on a. Independent unconstrained lags erase the test.
* **Gravity.** [GW170817](https://arxiv.org/abs/1710.05834) constrains the relative velocity to roughly $[-3,0.7]\times10^{-15}$ under its emission assumptions. With a soft unit-speed gravitational wave and 100 keV photon proxy, even the tighter side gives only an order $10^3$ GeV directional inverse-spacing test from $a^{-1}\gtrsim E\sqrt{(1+C)/(8|\delta v|)}$. The actual side depends on sign. With independent gravitational kinetic coefficients this primarily tests speeds, with no unique a bound. Regge or causal triangulations have no automatic global four-axis permutation symmetry. The continuum tensor example is separate. No quantum gravity match is inferred from Wilson QED.

## Positivity, matter and strong interactions

For standard reflection-positive Wilson gauge and fermion actions in the transfer-matrix domain, reflection reconstructs a positive Hilbert space and a transfer operator giving nonnegative energies after vacuum subtraction. See [Osterwalder and Seiler](https://doi.org/10.1016/0003-4916(78)90039-8). For the isotropic nearest-neighbor Wilson fermion the standard spatial hopping bound $6\kappa<1$ covers the free massless $\kappa=1/8$. This argument does not establish real-time finite support or positivity of arbitrary improvements.

Wilson terms lift unwanted corners to masses of order 1/a but break naive chiral symmetry. [Ginsparg–Wilson constructions](https://arxiv.org/abs/hep-lat/9811032) permit anomaly-free chiral Abelian theories under additional locality and measure assumptions. See also [perturbative non-Abelian work](https://arxiv.org/abs/hep-lat/0006014). There is no derived chiral spectrum here. Corner momentum can be exchanged with hard modes modulo reciprocal lattice vectors. No new conserved doubler charge or cosmological production history has been established.

In pure compact U(1), the leading strong-coupling character expansion tiles a loop with plaquettes of weight $I_1(\beta)/I_0(\beta)\sim\beta/2$ each. The resulting area cost is $-\ln(\beta/2)$ per plaquette to leading order. Both this construction and the [older fixed-parity string](../LAW-0291/string.md) give linear static energy, but neither the coefficient in $J(2R+1)$ nor the −0.00261633 correction transfers without a Hamiltonian matching calculation. Dynamical screening and color confinement remain separate.
