# Can one finite pulse convert with probability at least .75?

[Design](loadplan.md) · [Implementation](load.py) · [Raw results](load.log) · [Earlier charged model](../LAW-0359/bubble.md)

**Yes, conditionally.** The finite pulse gives .89503 conversion per released quantum in the nominal one-line calculation. A conservative lower bound per attempt is .849 with the specified preparation, clock, phase and loss budgets. An equally good elastic fit can give only .44752 visible conversion per released quantum if the loss budget is omitted. A calibrated linear classical resonator gives exactly the same normalized energy results in the carrier approximation.

This physical audit used the earlier absorption strengths and mass convention. The new main scores were withheld. A narrow Markov resonance is an independent effective calculation. The source and receiver are external. No inference of an actual particle from these synthetic rates follows.

## Finite emitter and receiver

Set the energy unit of the envelope to $\delta=2.7\times10^{-6}/4$ in the earlier mass unit. At energy 2, $s-4\simeq4(E-2)$, with unit inverse-propagator slope assumed. Use time $u=\delta t/\hbar$ and dimensionless amplitude decay rates p for the pump and q for all other channels. In the nominal simulation $q=(1.468803456+1.224817898)/2.7$ from the two prior absorptive terms. The estimator does not receive q or the split between the two outputs. Line shape, flat couplings, a single mode, vacuum environment and stationary scattering are inputs. Changes in the residue or response slope must be absorbed into measured rates. The exact charged propagator is not used off the resonance.

With $G=p+q$ and detuning d equal to carrier minus resonance in units of $\delta$, the one-excitation amplitude and outgoing pump obey
$$
 a'=-(G-id)a+\sqrt{2p}f,\quad a(0)=0,\quad b=f-\sqrt{2p}a,\qquad
 (|a|^2)'=|f|^2-|b|^2-2q|a|^2 .
$$
Take $f=\sqrt{2/T}\sin(\pi u/T)$ on $[0,T]$, zero elsewhere. This smooth-ended temporal mode has unit norm. A one-way emitter initially carrying one quantum can release it with probability $\eta=.99$ using amplitude leakage rate
$$
 \kappa(u)=\frac{\eta |f(u)|^2}{2(1-\eta\int_0^u|f(v)|^2dv)} .
$$
Indeed its survival probability is the denominator inside parentheses. The peak rate is about 1.65005. Perfect release in exactly finite time in this actuator would require an unbounded rate. An isolator, shape control, bypass reference and residual excitation or reset are supplied resources. A misdirected or reflected input can violate the one-way assumption.

## Load scan before looking at daughter records

Send two probes at offsets $w=\pm1$ from an approximate line center, one at a time. The apparatus is stationary at this stage. The integral of outgoing complex amplitude divided by incoming area, in each probe frame and integrated through ringdown, is
$$
 r_w=1-\frac{2p}{G-i(d+w)},\qquad Y_w=(1-r_w)^{-1}.
$$
This follows by integrating the equation of motion with equal zero boundary amplitudes. Elastic power alone is invariant under $p\leftrightarrow q$, even for an entire frequency sweep. The signed echo removes that degeneracy. Write $A-iB=(Y_-+Y_+)/2$ and $C=\mathrm{Im}(Y_--Y_+)/2$. Then $p=1/(2C)$, $q=(A-.5)/C$ and $d=B/C$. Each measured complex value $\hat r$ within e of truth gives a reciprocal disk radius $e/(|1-\hat r|(|1-\hat r|-e))$ by the triangle inequality. The mean of the two radii bounds errors on each of A, B and C without statistical independence.

The two synthetic readings use p=.6, d=.2, duration 4 and six extra wait units. The simulated systematic errors include a common +.1% gain and opposite imaginary offsets of .00075. For complex radius .0021 the inferred intervals are

|Quantity|Lower|Estimate|Upper|
|---|---:|---:|---:|
|Original p|.59581|.59957|.60338|
|Total loss q|.98604|.99859|1.01129|
|Original d|.19290|.20043|.20806|

**Price of phase calibration.** The missing amplitude tail after wait W has modulus at most $\sqrt{2p}e^{-GW}/(G\int f)$ from the unit excitation bound. An independently verified broad prior $G\ge1.45,p\le.8$ makes this below .000081 at W=6. This extra prior and the following resource calculation are exploratory. Without such a prior use a longer ringdown measurement or retain an unknown truncation error. At .001 relative gain error, .00075 additive norm and .00025 statistical radius the total is below .0021. A coherent reference can read either quadrature. For one possible single-excitation implementation, superpose a signal arm of release amplitude $\sqrt\eta$ and a lossless reference pulse constant over the ten-unit gate, using equal arm probabilities. The mean signed click difference, assigning all other records zero, gives the chosen quadrature times $\sqrt\eta\int f/\sqrt{10}$. With calibrated reference and independent bounded trials, Hoeffding and a union bound on four quadratures suffice at **1,332,817,643 attempts per quadrature** to make the joint statistical failure probability at most .01. This is a sufficient budget, not a minimum. The two displayed readings contain deterministic errors only.

## Prediction for a new emitted quantum

Set the pump to the estimated q with ±2% actuation error. Subtract the estimated detuning and allow another .05 of drift, giving $|d|\le .05763$. Compensate the change of the real part of the pump self-energy. In the earlier semicircle model the ratio of real to imaginary self-energy at 4 is $2/\sqrt{32}$. Increasing the load here without compensation induces about +.141 additional detuning, violating that budget even though the simulated conversion still exceeds .89.

The full-time conversion for spectral variable $\nu$ is the normalized average of $4pq/[G^2+(d+\nu)^2]$. The sine mode has mean frequency offset zero and second moment $(\pi/T)^2$ by Parseval. Convexity of the reciprocal gives
$$
 C_\infty\ge\frac{4pq}{(p+q)^2+d^2+(\pi/T)^2}.
$$
The minimum over a p,q box lies at a corner since each one-variable derivative changes from positive to negative once. At $T=4$ the bound is .8615578. Waiting another $W=2$ misses at most $e^{-2G_{\min} W}<.000387$ of the incident norm. Assume independent evidence that at most .003 of the nonpump width feeds invisible states. Thus $.99\,(1-.003)\,(.86155-.000387)>.849$ per initial attempt into visible channels before the gate, for perfect downstream collection. The hidden fraction concerns the loss rate, not additive incident probability. No line scan distinguishes loss to visible particles from equal loss to an unknown neutral bath. If q is divided equally, the nominal visible fraction halves while every pump reading is preserved.

|Case per release|Pump through gate|All other exits through gate|Still stored|
|---|---:|---:|---:|
|Matched|.104958|.895032|.000010|
|No wait|.090402|.880490|.029108|
|T=1, W=2|.479158|.520752|.000090|
|Detuning 2|.474918|.525078|.000003|
|Overloaded p=4|.374808|.625192|<.000001|
|Detuning 20|.990088|.009912|<.000001|

The driven envelope is evaluated by an analytic convolution and by a separate initial-value integration. The three columns sum to one within $10^{-9}$ before rounding. A gate that labels every missing return as conversion would count the stored excitation too. The complete duration here is $6/\delta=8.889\times10^6$ earlier time units for $\hbar=1$, excluding travel, source reset and scan trials.

## How short can the pulse be?

For any normalized pulse supported in $[0,T]$, full conversion is a quadratic form of the kernel $(2pq/G)\exp(-G|u-v|)$ up to conjugation by a phase. Applying $-\partial_u^2+G^2$ to the eigenvalue equation gives the ordinary second-order eigenproblem with Robin conditions $f'(0)=Gf(0)$ and $f'(T)=-Gf(T)$. The largest eigenvalue has a nodeless cosine centered at $T/2$, with
$$
 k\tan(kT/2)=G,\quad 0<kT/2<\pi/2,\qquad
 C_{\max}=\frac{4pq}{G^2+k^2}.
$$
The nodeless eigenfunction maximizes the quadratic form because the kernel is strictly positive and the largest eigenfunction can be taken nonnegative. At the nominal retuned rates, .75 requires $T\ge1.81723$, or about 2.69 million physical model time units, even with unlimited readout. The upper bound at T=4 is .90888. Requiring continuous endpoints or finite actuator power may reduce what can be attained. A numerical optimization over the pump at T=1 found only .62131.

## Energy and scope

Excitation probabilities give energy fractions at leading carrier order. For the stationary infinite-time scattering matrix each frequency conserves energy independently. The input mean energy per released quantum is 2 in the retuned carrier convention. The filtered spectral first moment at the nominal point gives 1.79007479 to the nonpump exits and the remainder to elastic return. A separate frequency integral cut at offsets 50 and 100 reproduces the time-domain asymptotic conversion within $10^{-8}$. The residual emitter has mean carrier energy .02 per attempt. The code also reports a gated carrier-energy estimate. Switching work and the energy of the receiver and support are outside this model. A strictly finite envelope has frequency tails. The nominal mass outside $|\nu|\le100$ is bounded by .00006169 via the second moment, and the formal negative-energy tail is below $7.1\times10^{-14}$. An actual positive-energy field cannot realize the exact temporal cutoff. These bounds alone do not bound departures of the actual propagator inside that band.

The scan supplies an operational way to tune a narrow line, conditional on coherent phase, stationary rates, weak probes, a time reference and the engineered spatial channel. Agreement tests the single-line approximation. It does not derive the channel labels, count clocks, distance, quantum law or stress source. A fundamental metric with the same records remains allowed.
