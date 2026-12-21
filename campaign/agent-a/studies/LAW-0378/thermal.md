# Heating, a driven bead and an atomic clock

[Extension](extension.md) · [Calculation](thermal.py) · [Arb log](thermal.log) · [Original bead protocol](../LAW-0377/bench.md) · [Mechanical conventions](mechanics.md)

**The extra heating leaves the bead response positive at positive drive.** Under the stated stationary dynamics even the enlarged mechanical allowances change the predicted force by less than .017 fN. The negative circulation rival remains distinct. The calculation tests the strength of the extra stochastic force, without deriving its source or the sign of a cosmological term.

## A bound that allows nonthermal impulses

The calculation reuses [LAW-0377's potential and finite tilt integral](../LAW-0377/bench.py) at 192 bits. The two 250 nm radius polystyrene spheres are assigned density 1050 kg/m³, water viscosity .001 Pa s, bath temperature 298 K and constant isolated drag $\gamma=6\pi\eta r$. Take $L=65$ nm, $F_*=k_BT/L=63.2974$ fN and dimensionless time in units $\gamma L^2/(k_BT)$. For signed displacements x,y in L units the passive energy in thermal units is $(x^2+y^2)/2+V(y-x)-ax$. Use hard reflection at $l=-550/65$ in $d=y-x$, and
$$
V(d)=3\cos(\pi r_{\rm nm}/400+2.8)/(r_{\rm nm}/500-.8),\qquad r_{\rm nm}=1050+65d .
$$
The shift in force balanced by trap 2 is $F_*\Delta\langle y\rangle$. At $a=+1.4$ the reference is +18.72699 fN and the transverse controller of 0377 gives −12.12513 fN. At $a=-1.4$ the values are −1.11583 and +39.28693 fN. These are recalculated stationary forecasts. The controller changes the tilt to $(a,-a/2)/1.25$. It is one active rival, not a unique explanation of a sign change.

Use per-axis momentum variance rate S, called D in [mechanics](mechanics.md), and $S_T=2\gamma k_BT$. For bead mass m and $n=m/{\rm u}$, the positive mass form factor obeys $|\tilde\rho(k)|\le m$, so safe bounds are
$$
S_{\rm CSL}\le n^2\lambda\hbar^2/(2r_C^2),\qquad
S_{\rm DP}\le G\hbar m^2/(6\sqrt\pi R^3),\qquad
S_{\rm ind}=n\lambda\hbar^2/(2r_C^2).
$$
The last rate uses the nucleon count proxy n. For a correlated forcing covariance, positivity bounds relative variance rate by $4S$, even with separation dependence, versus $2S$ under independence. Widen relative diffusivity by at most $\epsilon=2S/S_T$ fractionally, or $S/S_T$ when independent. This projects the white force onto the bead, with bath, pair potential, mobility and temperature held fixed. Spatial force correlation need not give a common effective temperature.

Here is a deliberately loose bound on the full stationary change. The unperturbed relative generator is $A f=2(f''-W'f')$ with $W=(d+a)^2/4+V(d)$ and Neumann boundary. Write $m_a=\langle d\rangle_0$ at that drive. The solution of $Af=d-m_a$ has
$$
f'(d)=\tfrac12 e^{W(d)}\int_l^d(z-m_a)e^{-W(z)}dz .
$$
For $u=d+a\ge0$ take instead the negative upper tail. In either direction integrate over w away from $u=0$ with $z=d\pm w$. The kernel is $\exp[-|u|w/2-w^2/4+V(d)-V(z)]$. For separations above 600 nm, $|V|\le7.5$. On [500,600] nm it is positive and decreasing and only the lower tail can enter this region. Thus the oriented difference is at most 15 everywhere. Also $|V'|<18$, $|m_a+a|<3$, $|l-m_a|<12$ for all three drives, checked by interval arithmetic and the potential formula.

With $K=\exp[-|u|w/2-w^2/4]$ on the positive half-line, $\int K\le\sqrt\pi$, $\int wK\le2$, $\int(|u|+w)K=2$ and $\int w(|u|+w)K=2\int K$. Differentiating the tail integral including the moving lower-wall endpoint gives
$$
\|f''\|_\infty\le \tfrac12 e^{15}[\sqrt\pi+(2\sqrt\pi+6)/2+36(2+3\sqrt\pi)+12]<200 e^{15}=B .
$$
An added zero-drift Itô diffusion changes the generator on f by at most $2\epsilon B$. The same bound holds for centered finite-variance kicks projected as $\Delta p/(\gamma L)$ onto dimensionless displacements, with specular reflection in d. Extend f evenly at l, Taylor expand and use zero mean before reflection. The Neumann condition preserves the derivative bound. This latter rule is an overdamped kick model, not a microscopic solution for collisions in water.

Assume stationary preparations with finite first moments. In the perturbed stationary state $\langle Af\rangle=-\langle\delta A f\rangle$, giving $|\langle d\rangle-m_a|\le2\epsilon B$. The center mean remains $a/2$ since the additional forces have zero drift and the wall conserves the center. The driven-minus-undriven force error is at most $2 F_*\epsilon B$.

|Noise hypothesis|Bound at frozen parameters, fN|Enlarged test setting|Bound there, fN|
|---|---:|---|---:|
|CSL|4.07 × 10⁻¹⁰|4 × 10⁻⁹ s⁻¹ at 100 nm|.01627|
|DP|1.34 × 10⁻⁸|49 fm, nuclear packing below|4.39 × 10⁻⁸|
|Independent kicks|4.92 × 10⁻²¹|.005 s⁻¹ per nucleon at 100 nm|2.46 × 10⁻⁷|

The enlarged test uses rounded outward endpoints of the conditional [LISA Pathfinder allowance](mechanics.md). At 49 fm use its dyadic packing inequality with 14 shells, center separation at least 50 pm, nuclear mass at most 16 u and diameter 500 nm. The single bead upper bound is $G\hbar m(16\,{\rm u})[1/(6\sqrt\pi R^3)+250(14)/(50\,{\rm pm})^3]$. This assumes fixed point nuclei in pure polymer and neglects electrons. The frozen DP column uses the looser coherent bound. The envelope is a stress test, not an additional exclusion. The original +drive design threshold of 13.03 fN can separate the two mean predictions under its calibration and sampling assumptions. It cannot resolve these noise corrections. Shared fluid or detector dynamics, driven optical changes, heating of the medium, multiplicative drift or an altered controller are outside the guarantee. No bead measurement is reported.

## What a clock can actually reject

For equal spatial mass distributions, these nonrelativistic models with state-independent masses give **zero direct dephasing of a co-located internal transition**. Tracing a common trace-preserving motion channel leaves the two-level reduced state unchanged. Different spatial potentials, recoil, environment and time dilation can still couple motion into the readout. [The optically trapped rubidium experiment, Fig. 2](https://arxiv.org/pdf/1103.2283) reported a Ramsey contrast 1/e time of 21 s, with rephasing and non-exponential behavior. It does not measure an isolated new exponential rate.

As an exploratory change of coupling, put the 6.835 GHz transition rest-energy difference $\Delta m=h\nu/c^2$ at the same point nucleus. Gaussian mass-noise exponents in 21 s become $21\lambda(\Delta m/{\rm u})^2/2\approx9.67\times10^{-43}$ and $21G\Delta m^2/(2\sqrt\pi\hbar R)\approx9.52\times10^{-47}$ for CSL and DP. They follow from the squared mass-profile **difference** in the double commutator. Independent kicks with unchanged nucleon count remain blind. No nuclear or electronic redistribution is modeled. This optional rest-energy coupling is not implied by the original models.

A separated wave packet is a different observable. [Zhu et al., 2026 preprint, Eqs. 2–5 and Table I](https://arxiv.org/pdf/2605.26860) report rubidium-87 Bragg fringe contrast 99.0% with quoted uncertainty 1.8 percentage points for pulse interval $T=60$ ms. Their corrected CSL analysis reports $1.27\times10^{-5}$ s⁻¹ at **10 µm**, a different radius from the frozen 100 nm. Use a single atom with mass $87\,{\rm u}$, ideal instantaneous pulses, a triangular separation profile of total duration 2T, and nominal relative velocity 11.8 mm/s. These are reference kinematics, not a refit of the experiment.

For CSL the path exponent is $2T\lambda\,87^2[1-\sqrt\pi\,\mathrm{erf}(b)/(2b)]$, $b=vT/(2r_C)$. Independent Poisson Gaussian kicks replace $87^2$ by 87 for the pointlike rigid projection. The exponent follows by integrating one minus the Gaussian momentum characteristic function over both legs. For [Gaussian DP](https://arxiv.org/abs/1408.6460), the position kernel is proportional to $\mathrm{erf}(s/2R)/s$. The exponent is $2TGm^2/(\sqrt\pi\hbar R)$ times the average of $1-\sqrt\pi\,\mathrm{erf}(w)/(2w)$ over $0<w<A=vT/(2R)$. The average is between $1-[1+(\sqrt\pi/2)\log A]/A$ and one, by splitting at $w=1$.

Frozen fractional losses are about **9.08 × 10⁻¹⁴** (CSL), **1.04 × 10⁻¹⁵** (independent) and **8.94 × 10⁻¹⁸** (DP). A single-bin CSL loss of .018 at 100 nm would require about $2.00\times10^{-5}$ s⁻¹. This is a sensitivity comparison, not a confidence limit. Phase jitter, pulse effects, atom losses and bound-state excitations would require a full instrument model. Atomic interrogation, trap relaxation, length scales and the quantum of action are supplied. An equal-record metric remains possible.
