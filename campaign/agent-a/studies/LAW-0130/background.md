# Why a common vacuum cone leaves open other propagation laws

## Matter on a moving background

Work in units C=1 with a fixed-phase real slice of the second charged species, first species zero and no electromagnetic field. Use the mixed quartic in the [main derivation](inertia.md), which vanishes here. Replace the kinetic Lagrangian by $P(X)$ with $X=(|v|^2-\sum_i|W_i|^2)/2$. Local Legendre inversion gives $\pi=P'v$, $h_\pi=v$ and $h_{W_i}=P'W_i$. Thus $h_\pi^Th_{W_i}=\pi^TW_i$ identically. Both the local bracket and centroid inertia survive on the regular branch. On a homogeneous rolling solution with X positive, the radial perturbation has time coefficient $P'+2XP''$ and spatial coefficient $P'$. Its squared speed is their ratio in spatial over temporal order,

$$r^2=\frac{P'}{P'+2XP''}.$$

This is the familiar scalar sound-speed mechanism, see [Garriga and Mukhanov](https://arxiv.org/abs/hep-th/9904176). A background selects a rest frame in a Lorentz-invariant theory. This differs physically from prescribing unequal vacuum kinetic coefficients. A finite patch can be initialized with φ zero and real velocity one over a ball, tapered outside. Use the homogeneous solution inside its domain of dependence. The photon reference travels in an independent empty guide. On a charged background even a transverse mode with unchanged principal speed could have mass-dependent group delay.

A family supplied in review is

$$P_\delta=X+\frac{3[X-1/2+\delta]_+^4}{4\delta^2(16-3\delta)},\qquad 0<\delta\le1/4.$$

At δ=1/4 this gives the frozen coefficient 48/61. At X=1/2 it has $P'=16/(16-3\delta)$ and $P''=9/(16-3\delta)$, so **r=4/5 for every δ**. The energy excess over the canonical model is $3\delta(1-\delta/4)/(16-3\delta)$. At δ of one billionth this is about $1.875\times10^{-10}$. Shrinking δ defeats finite-precision static measurements at a cost in higher derivatives and bias control.

An exploratory rival $P=X+72[X-1/4]_+^4(X-1/2)^2$ even matches the exact energy, pressure and first derivative at X=1/2. The second derivative is 9/16 and the speed is still 4/5. It allows faster-than-vacuum disturbances on intermediate biases and is a local counterexample. No globally viable high-energy completion is claimed. [Symbolic evaluations](rolling.csv)

**One way to restore a bound.** Suppose independently $P'(0)=1$, $P''\ge0$, $|P'''|\le L$ and $P'(1/2)-1\le e$. Integrating $P''$ over the final interval of width w gives $P''(1/2)\le e/w+Lw/2$. With $L=10^5$, $e=10^{-9}$ and $w=1.4\times10^{-7}$ this is below .015 and the speed exceeds .9925. A bound on smoothness is new information. It cannot be inferred from agreement at a few points.

## Electromagnetism, work and mechanical response

Set $a=b=1$ in the chosen field and distance units. Unit displacement flux $\sqrt2$ through a unit-area, unit-length uniform cell gives J=1 from the calibrated quadratic energy. Calibration of one electric work scale fixes a in this convention, and the photon speed fixes ab. No numerical value of a coupling is derived independently. The quadratic prediction is unit transverse inverse magnetic permeability and two unit propagation speeds. At the calibrated purely electric field the longitudinal pressure is −1 and transverse pressure +1. The opposite stresses on supports must be included to apply centroid inertia to a real cell.

Test the [LAW-0129](../LAW-0129/relativity.md) mixed-invariant loophole with

$$\mathcal L=(E^2-B^2)/2+(E\cdot B)^4/100.$$

The correction vanishes on pure electric backgrounds through second derivative in the mixed invariant. All electric work and weak magnetic curvature tests there agree. For constant parallel fields e,b write $p=eb,\ \theta=4p^3/100,\ k=12p^2/100$. The constitutive relations are $D=E+\theta B,\ H=B-\theta E$. Their cross product $E\times H=D\times B$ preserves the required current. For propagation across the bias the wave residual for transverse polarization z is

$$(v^2-1)z+k\,u(u\cdot z)=0,\qquad u=vB-\hat n\times E,$$

where $\hat n$ is the propagation direction. This follows from Faraday and the linearized source-free curl equations, with the constant θ terms cancelling. Since $|u|^2=v^2b^2+e^2$, the squared speeds are 1 and $(1-ke^2)/(1+kb^2)$. At e=b=1 the latter is **11/14**. At e=1, b=1/2 it is 388/403. The energy $eD-\mathcal L$ at unit parallel fields is 1.03. Parallel pressure is −1.03 and transverse pressure $bH+\mathcal L$ is .97. [Response and pressure table](bias.csv)

The same cell normalization predicts a 6J field shift for the balanced charged-loop insertion of LAW-0129 **if** identical, independent links and common magnetic translations are supplied. Its derivation is the difference between $(n+2)^2+2(1-n)^2$ and $3n^2$. Adjacent-link mixing $2g(E_1E_2+E_2E_3)$ preserves the neutral sector and changes the shift to $6+6g(1-n)$ in units J. At g=1/4 and n=0 it is 7.5J. [Signed circulation checks](loop.csv) cover −10 through 10. A local continuum vacuum proof does not remove boundary interactions, contact terms, overlap of actual mode profiles or material stress. These link checks reuse the parent result. They are not new evidence for a lattice-to-continuum identification.
