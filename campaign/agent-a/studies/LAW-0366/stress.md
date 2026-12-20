# Which stress does a fixed pilot total imply?

[Independent design](stressplan.md) · [Computation](stress.py) · [Results](stress.log)

I received the gate, pilot total, proposed fixed-total susceptibility and the request to challenge it. I derived the following witnesses without primary code or scores. I use positive compression e, unit reference material cell volume, Boltzmann constant and limiting speed set to one. K includes every instantaneous stiffness. This is a local **isothermal**, small-strain test about a stated equilibrium. Translating to an isolated star or a cosmological fluid requires additional work.

## Two fixed-total systems with the same uniform history

At zero compression the pilot law on M cells is proportional to $\prod_i1/k_i!$ subject to $\sum_i k_i=M\lambda$. In the large-system limit one cell has the Poisson law. Define

$$
 A=E p,\qquad b=\operatorname{Cov}(p,k)/\lambda,\qquad
 V=\operatorname{Var}(p)-\lambda b^2,\qquad
 p(k)=\min(1,m/(1+k)).
$$

The centered variables $k-\lambda$ and $p-A-b(k-\lambda)$ are orthogonal. Infinitesimal changes in their means, called η and y, cost $T(\eta^2/\lambda+y^2/V)/2$ per cell. Indeed the cumulant generating function has diagonal Hessian $(\lambda,V)$ at zero, so the Legendre cost has the inverse Hessian. The fixed total removes the spatial average of η alone. Local fields here describe expectations or block averages, with the quadratic cost applying to those averages.

Allow an energy term $a e_i(k_i-\lambda)$ in addition to $g e_i p_i$ and the bare elastic action. **The new term is identically zero at uniform compression on the constrained sector, even for a time-varying uniform drive.** With the same kinetic prefactors and heat bath, transition energies and all uniform mechanical work are unchanged. Local stress measurements are additional data. Subtract the common initial prestress. Put $D=T/\lambda,\ C=gb+a,\ \Delta=g^2V/T$. The quadratic free energy becomes

$$
 F=\tfrac12 K e^2+C e\eta+g e y+\tfrac12D\eta^2+\tfrac{T}{2V}y^2 .
$$

A closed uniform assay sees $K_\text{uniform}=K-\Delta$. A zero-average static compression with pilot transport sees $K_\text{mobile}=K-\Delta-C^2/D$. At a=0 the latter is $K-g^2\operatorname{Var}(p)/T$. This distinction is familiar from [Larché–Cahn open and closed elasticity](https://pmc.ncbi.nlm.nih.gov/articles/PMC6205470/). It survives fixed **global** particle number. Finite sites, shear and Coulomb constraints can change the susceptibility.

**Physical meaning of a.** If the pilot has continuum translational states in a volume $1-e_i$, its configurational factor contains $(1-e_i)^{k_i}$. The resulting free energy adds $-T k_i\log(1-e_i)$, giving a=T and an extra frozen stiffness $\lambda T$ after subtracting prestress. A count on fixed lattice slots lacks this term. To align the two uniform laws one must compensate the entire volume-only contribution $-\lambda T\log(1-e)$ by changing the host. At matched K the mobile stiffness changes by $-[(gb+T)^2-(gb)^2]/D$, about −7.10 for the benchmark below. At K=.05 this matched volume model would require a negative host stiffness. This illustrates how the volume convention can affect stability.

## A causal alternative with finite pilot inertia

Choose a rest frame and one longitudinal direction x. The velocity of the reference material is v. The pilot current relative to that material is j. For positive w, h, γ and ζ consider

$$
 \partial_t e+\partial_x v=0,\qquad
 w\partial_t v+\partial_x\sigma=0,\qquad \sigma=K e+C\eta+g y ,
$$
$$
 \partial_t\eta+\partial_x j=0,\quad
 h\partial_t j+\partial_x\mu=-\zeta j,\quad \mu=C e+D\eta,\qquad
 \partial_t y=-\gamma(y+gV e/T).
$$

This is one phenomenological completion. Many microscopic transition rates with the same equilibrium have different relaxation spectra. In laboratory coordinates the pilot density perturbation is $\eta+\lambda e$ and its current is $j+\lambda v$, conserving the total. A passive pilot charge would multiply both by the same fixed charge. Dynamical electromagnetic fields require additional energy and momentum. The reference material conserves its own number to linear order. The current j is an interdiffusion mode, and wv is the chosen **total** momentum perturbation. Diagonal inertia in these variables is supplied. A different entrainment law changes the test.

For unit transverse area,

$$
 \partial_t\!\left(F+w v^2/2+h j^2/2\right)+\partial_x(\sigma v+\mu j)
 =-\zeta j^2-\gamma T(y+gV e/T)^2/V .
$$

This follows by multiplication and integration by parts locally. In an isothermal realization the dissipation divided by T gives the total entropy production. The bath may also exchange reversible heat. Omitting the bath would spoil the energy accounting. Fluctuating equilibrium trajectories also require bath noise. The deterministic equations describe response of the means. No fluctuation amplitudes at finite frequency follow from those equations alone.

Positive quadratic energy requires $K>\Delta+C^2/D$. The two nonzero characteristic speed squares are the eigenvalues of the symmetric matrix with diagonal $K/w,D/h$ and off-diagonal $C/\sqrt{wh}$. Thus the principal propagation cone lies inside the light cone exactly when $w\ge K,\ h\ge D,\ (w-K)(h-D)\ge C^2$. For nonzero C there exists a feasible K precisely when

$$
 h>D,\qquad C^2 < D(1-D/h)(w-\Delta).
$$

This follows by intersecting $\Delta+C^2/D<K$ with $K\le w-C^2/(h-D)$. Low-frequency softness and relativistic signal speed therefore jointly constrain a measurable inertia. A spatial diffusion approximation dropping h does not establish this cone. Compare [Gavassino on multifluid stability](https://arxiv.org/abs/2202.06760) and [symmetric-hyperbolic relaxation](https://arxiv.org/abs/2207.14778).

A possible linear stress embedding at zero pilot chemical potential, negligible thermal expansion and zero net energy flow from relative diffusion in the chosen frame sets $\delta T^{00}=w e,\ \delta T^{0x}=\delta T^{x0}=wv,\ \delta T^{xx}=\sigma$ with w the background enthalpy density. Its divergence vanishes by the first pair of equations. A physical finite-temperature realization needs a compatible equation of state and heat sector. The quadratic balance above constrains availability. The gravitational rest density remains unspecified. In particular, temperature variations in an isolated compression can shift an isothermal modulus upward by $T(\partial_T\sigma)^2/c_e$ with $c_e$ heat capacity at fixed strain and the other constraints specified. Neither a complete nonlinear covariant action nor the gravitational mass of the bath follows from the pulse law.

## Held-out waves

For $\exp(st+iqx)$ with nonzero q, the forced compression response is

$$
 \frac{\eta}{e}=\frac{-C q^2}{h s^2+\zeta s+D q^2},\qquad
 \frac{\sigma}{e}=K-\Delta\frac{\gamma}{s+\gamma}
      -\frac{C^2 q^2}{h s^2+\zeta s+D q^2},\qquad
 \frac{\delta E p}{e}=b\,\frac{\eta}{e}-\frac{gV}{T}\frac{\gamma}{s+\gamma}.
$$

The limits $s\to0$ then $q\to0$ give the mobile modulus. The reverse order gives the uniform one. For a free wave the dispersion condition is $w s^2+q^2 \sigma/e=0$. When the mobile modulus is negative the expression starts negative on the real s axis and tends to positive infinity, so a real growing mode persists for every q within this effective model. Positive friction cannot cure it.

**Adversarial symmetry.** Choose $a=-2gb$ to send C to −C at unchanged reference thermodynamics. Every linear mechanical transfer, including dispersion and loss, stays identical. The mixed pilot loading reverses sign. Thus even a second mechanical drive cannot select the physical coupling. Measure the phase of the pilot density **relative to the material cell** or the gate quadrature during nonuniform loading. Uniform readout alone cannot give the sign. This assumes that phase and cell displacements are independently calibrated.

For λ=8, m=4, $g=T=1$, K=.05, $w=h=.5$, $\zeta=.2,\gamma=.8$, the computed $b=-.056272975$, $V=.004294855$. All four rows have uniform static stiffness .045705145. Use $q=.25,\ s=-.37i$ for the drive.

|Coupling|Mobile modulus|Squared speeds|Imaginary pilot loading|Imaginary gate loading|
|---|---:|---:|---:|---:|
|a=0|.020372|.03975, .31025|+.028435|−.003236|
|a=.11254595|.020372|.03975, .31025|−.028435|−.000036|
|C=0|.045705|.10000, .25000|0|−.001636|
|$C^2=D(K-\Delta/2)$|−.002147|.00310, .34690|−.039081|+.000563|

The last row has a growing mode at $s=.00179560$ for this q despite healthy principal speeds. Changing only h to .1 in the first row preserves both static moduli but violates the cone with a squared speed of 1.30266. Changing h instead to .8 is stable and causal. It changes the complex modulus by .00067549 at the drive. My first numerical check asserted separation above .001 without registering that threshold. It failed, and the failed exploratory diagnostic is printed in the log. The predeclared symmetry check passed. The script also checks harmonic power balance. All computations here are floating-point checks, with time, length, energy and phase units supplied.

For a neutral dark component, access to its relative current would require a separate observable. A measured mechanical spectrum alone leaves this sign ambiguity even before adding gravitational mixing. For nuclear matter, chemical conversion, local charge neutrality and thermal relaxation must be specified before transferring either modulus. No relic, binding energy or emergent standard is inferred. A metric model with the same records remains allowed.
