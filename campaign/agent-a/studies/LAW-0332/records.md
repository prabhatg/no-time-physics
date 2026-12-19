# A work test without fitting the unresolved spectrum

[Forecast](doubling-plan.md) · [Scores](doubling.log) · [Finite proofs](Cycle.lean) · [Measurement budgets](cost.log)

## Two protocols and a limit

Repeat each experiment on a freshly prepared stationary state. Divide the mean work **on** the cell, including the supports, by $h^2/2$. K(t) uses a linear ramp from zero to h in duration t. C(t) uses that ramp and its immediate reverse. The response equations below take h to zero first. A time-symmetric staircase also works if the doubled protocol uses twice the steps at the original dwell time.

For each transition let f be the Fourier amplitude of the outward velocity divided by h. The second copy in the stretched ramp gives $e^{i\omega t}f$. The stretched amplitude is half their sum. The return cycle gives their difference, because the outward velocity is symmetric in time. Their norms agree. The parallelogram identity therefore gives

$$C(t)=4[K(t)-K(2t)],\qquad
K_I\le K(2^nt)=K(t)-\frac14\sum_{j=0}^{n-1}C(2^jt).$$

The first equality is a linear-response test. The inequality uses nonnegative transition weights. Absolute stiffness includes a contact contribution that cancels from the difference but must still be measured in K(t). This is also a test for a classical linear passive system with the same normal modes. An inserted dwell changes the phase relation. Time translation invariance, a controlled waveform, independent work records and identical initial conditions are essential.

For continuous ramps and finite spectra the bound tends to $K_I$ since every nonzero frequency term decays. Thus any strictly negative $K_I$ in the stated family can be witnessed by finitely many exact means without knowing the smallest transition frequency. No fixed number works for all cells. A positive bound is inconclusive because an arbitrarily low frequency can hide weight. Together with the [release result](response.md) this gives a one-sided instability test. The doubled intervals can be made by repeating a gate. This still uses a repeatable time standard. The conclusion says nothing about the origin of that standard.

![Progress of the bound](witness.svg)

For the joint cell at g=.1 the spectral forecast K(1)=.953368 becomes a bound of −.007787 after nine cycle protocols, −.280008 after ten and −.867937 after sixteen. With a common absolute error ε in each normalized mean, the worst-case error is $(1+n/4)\epsilon$. Nine protocols require ε below .002396, including systematic error. These numbers were computed from the model spectrum, independently of a laboratory readout.

## What survived actual propagation?

* [U4](drive.log) at g=.1, t=10 and h=.001 gives outward .2074962 and cycle .0180627 against .2074961 and .0180645. The [three-reading residual](doubling.log) at h=.0005 is −.00000023. An extra unit hold gives −.000487, failing the .0001 gate as predicted.
* [Joint cell](steps.log), t=10000, h=.0001, g=.1. Propagate all 324 initial modes through 128 or 256 piecewise constant dwells. Midpoint jumps give the net change in energy by telescoping. For real symmetric dwell Hamiltonians the reverse sequence has the transposed propagator. The normalized outward readings are −.69224 and −.69769. Cycle costs are +.03774 and +.03292. Both frozen gates passed. At h=.001 the corresponding outward readings −.23324 and −.23782 miss the stronger −.4 threshold if extended to that amplitude.
* At 256 steps the linear prediction is −.79193, cycle .12892. The finite values show sizable nonlinear bias even at h=.0001. The doubling residual between 128 steps at t=5000 and 256 at t=10000 falls from −.08570 at h=.0001 to −.00547 at h=.00001. The latter is still too large to assume the first negative bound is reliable at finite strain.

## Costs and two rivals

The joint contact free-energy change is +.01041950. A sudden engagement on the disconnected Gibbs state costs .01158359. A sudden disengagement after equilibration returns .00925621. Cycling the switch this way dissipates .00232738, about 670,000 times the outward work at h=.0001. Permanent preparation removes the need to repeat that switch. It does not eliminate the initial preparation or the return to a Gibbs state.

The reversed waveform returns the Hamiltonian. Its final state is generally different. For unitary evolution of a complete Gibbs ensemble the average cycle work is the final relative entropy to the initial ensemble divided by β. Direct thermal reset releases this energy to the bath. Do not charge the same energy twice. The work source is an ideal external store. Neither finite battery coherence nor readout hardware follows from the model. A hidden support $c x^2/2$ preserves the zero-strain spectra, shifts all outward readings by c and can reverse the inferred sign. Use a mechanical dummy or measure the initial outward work. A bath that resets between arms invalidates the coherent cycle forecast.

[Two-energy measurement](cost.py) budgets count all spectral outcomes under ideal projective measurements. For the joint 256-step case h=.0001, the outgoing mean is −3.49 × 10⁻⁹ with SD .00010766. The cycle mean is +1.65 × 10⁻¹⁰ with SD .00003631. Five standard errors require about 2.38 × 10¹⁰ and 1.22 × 10¹² independent preparations. This is planning arithmetic, without a Gaussian tail claim. For linear response the leading single-trial work variance divided by $h^2$ is the population-weighted sum of squared force elements times the velocity filter power, including diagonal fluctuations. Allocate independent trials proportional to each SD times the absolute coefficient in the test. At nominal h=.00001 the linear estimate falls from 4.86 × 10¹⁷ preparations at nine cycles to 7.81 × 10¹³ at sixteen. No nonlinear bias budget has been met. This particular meter is impractical.

## A smaller, explicit mediator

[Protocol](extension.md) · [Three-site results](bridge.log) · [Release predictions](release.log) · [Direct evolution](motion.log)

In the one-excitation basis left, middle, right, take onsite energies $(x,0,-x)$, nearest-neighbor hopping J, β=1 and scalar support $.4x^2/2$. At fixed x the Hamiltonian conserves total energy and excitation number. Put $a=\sqrt2J$. The eigenvalues are $0,\pm\sqrt{a^2+x^2}$. The thermal loss at x=0 is $\chi=2\sinh(a)/[a(1+2\cosh a)]$. The odd force connects the middle energy level to both outer levels with the **same** gap a. A separate localized pulse has arrival probability $\sin^4(at/2)$ at zero bias. A constant detuning d lowers the maximum to $[a^2/(a^2+d^2)]^2$.

For J=.01 the pulse arrives at t=222.144. That duration gives linear work .003536 and twice the duration gives −.266644. At h=.001, direct unitary evolution gives .003703 and −.265812. At the longer time cycle cost is .00000375 in normalized units. In contrast J=.001 and h=.01 give **positive** .29331 at twice the transit time. Resolution must improve with the link. In a separate doublet, $g\sigma_x+(d+x)\sigma_z$, the isolated loss is $g^2\tanh(r)/r^3$ with $r^2=g^2+d^2$. Bias d=g removes at least half of it. At d=0 a finite symmetric adiabatic measurement retains the fraction $2g/(\sqrt{g^2+h^2}+g)$.

Release from $x_0=10^{-6}$ at rest with the matter still in the unperturbed Gibbs state. The linear equation is $(z+.4)(z+a^2)-\chi a^2=0$. Write the two roots as $\lambda^2,-\nu^2$. Initial acceleration $-.4x_0$ fixes $x(t)/x_0=c\cosh(\lambda t)+(1-c)\cos(\nu t)$ with $c=(\nu^2-.4)/(\lambda^2+\nu^2)$. The signed occupation difference equals $-\ddot x-.4x$. A decoupled zero-energy fourth level in the same one-particle sector adds one to the thermal partition sum, without changing the pulse. At J=.01 the predicted growth rate falls from .011542 to .007069. This is a hidden-state degeneracy test, with no cosmological abundance prediction. Four direct nonlinear runs to seven growth times matched displacement and imbalance within .000364% and conserved energy within 10⁻¹⁶ in model units. The projections onto the growing mode can be very small.

A separate thermal bridge at J=.01 and strain .01 gives a population difference $p_R-p_L=x\chi(\sqrt{a^2+x^2})$. From 16,777,216 synthetic trials the inferred strain is .009852 ± .000299. Independent marks give .011768 ± .001570. Reference ticks give 222.030 ± .233. Endpoint measurement dephases the hopping coherence, injecting .00013333 per measurement. The three-outcome Shannon entropy is 1.09858 nats per trial, the ideal degenerate-memory erasure cost in units of bath temperature with no side information. Count statistics alone admit a classical sampler. Rescaling reference rate against elapsed time or mark density against physical span preserves the corresponding means separately.

### The original six-site mismatch

At Agent B's request, [direct enumeration](edges.log) identifies product states (5,32) and (2,43) in zero-based energy order. A mediator with gap 4.24535 × 10⁻⁷ makes the lower state with excited mediator resonant with the upper state and ground mediator. A swap conserves total bare energy at fixed length. For a deterministic forward event recharge requires the gap. If the lower-state flag with probability .000488413 is recorded and erased at β=.25, its ideal no-side-information reset is .0168485 per preparation. A uniformly random bit would cost 2.77259, while a known pure flag costs zero. These costs are protocol dependent. An initially thermal mediator at the same temperature gives equal resonant weights, hence no net swap current. The single transition leaves the other 3498 populations unchanged. It cannot achieve the generic shared Gibbs redistribution. There is no finite least work for that target under this lone swap restriction. A general reset cost does not follow from the mismatch alone.
