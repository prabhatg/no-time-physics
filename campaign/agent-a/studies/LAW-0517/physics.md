# What the records would have to do

## A specific exchange rule

Use energy densities, with c=1 in the fluid equations. A cell of side ℏc/E* admits two real positive record amplitudes in ratio √x to 1. Here x is cold rest energy per cell divided by E*. The visibility of their coherent sum is

$$
f(x)=2\sqrt{x}/(1+x).
$$

This is also the expectation of the exchange operator σₓ in the normalized state. Assign a mean energy E*f per cell in addition to the cold mass. The postulate is a choice of interaction energy and relative phase. It does not follow from counting distinguishable records. There is no derivation of why the two amplitudes add coherently or why this same energy fixes the clock variance. Phase randomization would remove the proposed term.

Write ρ*=E*⁴/(ℏc)³ and x=mn/ρ*, with conserved particle number nV. Then ρ=ρ*[x+f(x)]. At fixed number, differentiating total energy Vρ with respect to volume gives

$$
p/ρ_* = x f'-f= -\frac{\sqrt{x}(1+3x)}{(1+x)^2},\qquad
w_X=\frac{p}{ρ_* f}=-\frac{1+3x}{2(1+x)}.
$$

Consequently dρ/d ln a=−3(ρ+p), and d(Vρ)/d ln a=−3Vp is positive. Expansion does work on the negative-pressure sector. The comoving cold rest energy is unchanged. No net transfer into a clock or photon beam is allowed. The energy per tick is a phase scale, never a continual expenditure of an additional E*. A microscopic Hamiltonian that builds the assumed medium is missing.

At fixed a and the same material densities, the excess over zero interaction in H² is +8πGρ*f/(3c²) in SI. The change in relative acceleration of neighboring comoving probes at separation r is −4πGρ*f(1+3w_X)r/(3c²), outward since 1+3w_X=−(1+7x)/[2(1+x)]. The inward probe reverses sign. These signs refer to the zero-interaction control. At fixed acoustic angle the difference from Λ changes sign with redshift. A coordinate change alone leaves all these readings invariant.

## General restriction on an upward crossing

Take a twice differentiable X(n)>0, m>0, n>0, dn/d ln a=−3n. Assume isotropic volume work, one adiabatic variable and no independent stress. For ρ=mn+X and p=nX′−X the excess has w_X=−1+nX′/X. At a crossing X′=0. Thus

$$
\left.\frac{d w_X}{d\ln a}\right|_\times=-\frac{3n^2 X''}{X},
\qquad
\left.\frac{c_s^2}{c^2}\right|_\times=\frac{nX''}{m}
=-\frac{X}{3mn}\left.\frac{d w_X}{d\ln a}\right|_\times.
$$

Positive slope gives negative sound speed squared. The derivative is finite for the coupled fluid. There is no division by the vanishing enthalpy of the excess alone. [Lean](Work.lean) proves the derivative and sign implication in L517.transverse, pressure_deriv, slope and crossing. A tangential contact, a downward passage or a component with its own independent fluctuations is outside this implication. This is related to known [adiabatic instabilities](https://arxiv.org/abs/0709.1128) and [barotropic restrictions](https://arxiv.org/abs/0811.2797). The distinction from [a separately crossing fluid](https://arxiv.org/abs/astro-ph/0609040) is that the **excess** crosses while the total inertial density stays positive.

For the frozen rule,

$$
f'=\frac{1-x}{\sqrt{x}(1+x)^2},\quad
f''=\frac{3x^2-6x-1}{2x^{3/2}(1+x)^3},\quad
\frac{c_s^2}{c^2}=\frac{x f''}{1+f'}.
$$

The denominator is positive. For x≥1, √x(1+x)² exceeds x−1, and at smaller x the derivative is positive. The speed squared is negative for 0<x<1+2/√3. At x=1 the slope is 3/4 and the speed squared is −c²/4. For a physical wavenumber with kc/H=100 the local short-wave growth rate is approximately 50 H, ignoring expansion terms of order H. This diagnoses the principal part, without predicting an integrated matter spectrum. Such wavelengths are far larger than the assumed cell. A high-frequency cutoff at the cell scale alone cannot do the job.

An [independent differentiation of volume work](physical_check.py) confirms both p and the bulk response. Acceleration alone is insufficient for this conclusion. With no baryons or radiation, x=2.2 accelerates and has positive squared speed. At the supplied baryon/cold ratio .18535, acceleration needs (1+7x)/[√x(1+x)²] > 1+.18535 even before radiation. The left side decreases with x (its derivative has the sign of −1+2x−21x²) and is only 1.101 at the stability boundary. In this calibration acceleration lies entirely inside the unstable region.

## Microscopic tests

**Particle resolution.** Localize all rest energy in integer occupations N of identical particles with κ=m/ E* in energy units. Then x=κN. The function f(x)/x=2/[√x(1+x)] decreases strictly. Summing over cells including empty ones gives ⟨f⟩/⟨x⟩ ≤ f(κ)/κ. Reproducing the homogeneous result at the mean requires κ≤⟨x⟩, giving m≤.790 meV today. This necessary condition is insufficient. At a mean below one, the tangent to f dominates f up through one by strict concavity, and above one by its nonnegative slope and f≤1. Any real variation reduces the mean energy. Concentrating the mass into 1/L of the volume leaves fraction (1+x)/[√L(1+Lx)] of the initial excess. The limit is zero. This is an energetic test, without a collapse-time calculation. An averaged field interpretation abandons the literal localized count.

**Measurement.** For a fixed positive effect on k copies of the state, zero click probability on the vacuum forces the effect to annihilate that vector. With operator norm at most one, the probability on the input is then at most 1−(1+x)^(−k). At x=1 the postulate asks for one. Every finite k fails. Hence the visibility can be used as an ensemble expectation or constitutive energy. It cannot be implemented as the proposed perfect single-shot occupancy rule. The quantum part of this argument is analytical. Lean checks the strict scalar bound.

**Emergence.** Consecutive local counts have an order once events and a site are supplied. The count reading τ*N has mean T and variance τ*T. These moments require a reference T and rate. Likewise −Δ ln x/3 measures relative expansion only given number conservation, comoving volumes and a dimension of three. The sound speed of the photon-baryon plasma, spacetime metric, geodesics, local rest frame, angle and dimension were supplied throughout all sectors. An ordinary timed stress law reproduces every distance, giving zero discriminating power beyond test size. Energy gaps, rest mass, inertia and the cold abundance are external. There is no derived universal clock, spatial metric or initial fluctuation spectrum.
