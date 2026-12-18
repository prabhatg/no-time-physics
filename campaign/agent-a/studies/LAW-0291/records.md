# Clocks, rods and resolved spectra

## What would actually measure the redshift?

**Analytical and [Arb](poles.log).** The initial slice in [LAW-0289](../LAW-0289/gravity.md) does not supply a stationary lapse. Keep the [LAW-0290 surrogate](../LAW-0290/observations.md) with two weak, static balls at ±4, $M_0=512\pi/3465$ and G=0.01. At x=0 and x=2 the Newtonian potentials are $-GM_0/2$ and $-2GM_0/3$. Their difference $GM_0/6=0.00077368707967$ is the line integral of minus the static acceleration from 2 to 0. In the minimal Einstein probe limit the lapse is $1+\Phi$ to first order. The ratio of short local boost-clock readings minus one over a shared static interval is exactly this potential difference to the same order. This uses the stress of a closed local apparatus, nonzero total momentum and intervals short enough for tidal and support corrections to be negligible. It does not follow from differentiating a family of changing proper source masses on the initial slice.

**New failure in the material clock.** Take the weak isotropic metric with $g_{00}=-(1+2\Phi),\ g_{ij}=(1-2\Phi)\delta_{ij}$. Let the reference fields equilibrate freely with harmonic boundary labels Y=t and X=x. These solve the scalar equations in the empty probe patch through first order since $\sqrt{-g}g^{ij}=\delta^{ij}+O(\Phi^2)$ and the background is static. Proper spatial gradients change by $1+\Phi$ and the time gradient by $1-\Phi$. Ignore the uniform reference stress in this local weak-field test, or subtract its separately modeled background. Holding the proper strain fixed would be a different experiment.

The central effective squared mass changes by $2\Phi\sum_i(A_i^\dagger A_i)_{00}=3g^2\Phi/2$. Off-diagonal strain perturbations affect this nondegenerate eigenvalue at second order. Multiplication by the lapse cancels the first-order redshift of the qμ term. In benchmark units the coordinate Hamiltonian of the soft packet becomes

$$H_q=1+q\mu_0+(1+3g^2/4)\Phi+\alpha_q p^2/2+O(\Phi^2,\Phi p^2,p^4,\nabla\Phi\ \mathrm{corrections}).$$

Thus a **neutral pair rest-energy standard** with an independent readout responds to $10\Delta\Phi/9=0.00085965231075$ at first order. This is a proposed energy comparison, without an assumed atomic oscillator. The passive mass $10/9$ predicts the same potential coefficient, but the inertial mass is $1/\alpha_q$. Relative to geodesic acceleration, packets give 5/6 and 130/129 in A, 5/6 and 1 in B. A co-moving free B pair gives 10/11 for its center in the inertial-mass convention. A single common strain response cannot make both accelerations universal for unequal slopes, as checked in Lean and Z3.

There is a rival which agrees with every flat dispersion measurement here. Add $\kappa|\phi|^2\sum_i dX_i^2$ to the target norm and retune the central bare mass. A stabilizing positive term of order $|\phi|^4$ in the reference metric can keep it positive for negative κ. The rest potential coefficient changes by $3\kappa$. Taking κ=−1/27 restores the ordinary neutral redshift while retaining unequal free fall. This refutes a unique clock prediction from the dispersion alone. These are scalar probe calculations, with no composition matching or solution for the fully backreacting apparatus.

One meter in an imposed uniform 9.81 m/s² field would give a minimal fractional shift near $1.09\times10^{-16}$ and an extra $1.21\times10^{-17}$ for the minimal connection pair standard. [Optical clock comparisons](https://arxiv.org/abs/2109.12238) motivate comparing two standards at two heights with sensor exchange. This study predicts no particular atomic transition anomaly. Formal redshift identities are in [Stable.lean](Stable.lean).

## Separate emergence tests

* A reader could store differences of Y and X without reading the simulation coordinate. Their initial gradients, boundary data, field dynamics and metric are still supplied. In particular Y=t already selects a rate. The medium has a preferred frame which is observable through field records. Its preparation does not derive a clock.
* The substitution $(f,T)\mapsto(2f,T/2)$ preserves phase counts. A retained parity bit **per internal update**, compared against the independently recorded public ticks, could distinguish one update from two per tick if toggles and losses are audited. More generally record a counter of internal events at each emitted pulse. This would fix a refresh ratio. A shared rescaling of all rates still requires an outside standard for seconds.
* At fixed duration, doubling length and halving wave number preserves spatial phase. Spatial X labels give coordinates on nonsingular patches. The conversion of label differences to proper lengths uses the metric and strain. A measured speed can link two chosen calibrations. No absolute scale, thermodynamic arrow or unique microscopic order has been recovered.

## Sharp line versus threshold

The [positive continuum comparator](../LAW-0290/edge.md) has no atom for a smooth positive label weight. Its energy shifts single out a frame even though all principal cones agree. The exponent 5/4 concerns a face momentum. It is not a universal property of Lorentz-invariant vacua. An experimental line narrower than the apparatus response is insufficient evidence for a mathematical pole. Charged infrared dressing also matters.

**Specified experiment.** Condition on a detected event, with known resolution, no background, and a true excess-energy window [0,W] chosen in advance. Retain all reconstructed energies, including values scattered outside the window. Put W=1 in the integration. P is a unit Gaussian response of standard deviation σ centered at zero and Q is that response convolved with density $(5/4)x^{1/4}$ on the window. The latter is a finite-window model extending a local asymptote. Use $R=(1-\eta)P+\eta Q$ and a common fitted translation c. For a forecast at η=1/2 the per-event Fisher matrix is $I_{ij}=\int\partial_iR\,\partial_jR/R$. Profile the centroid by subtracting $I_{\eta c}^2/I_{cc}$ from $I_{\eta\eta}$. The discrete endpoint hypotheses have no ordinary derivative with respect to model identity, hence the mixture parameter. The last column is an alternative comparison using the best freely translated line of the same width.

| σ/W | Fixed information | Profiled information | Local error on η, N=1000 | KL(Q‖best line), nats |
|---:|---:|---:|---:|---:|
| 0.05 | 3.4845 | 3.3849 | 0.0172 | 13.5602 |
| 0.2 | 2.2355 | 1.3981 | 0.0267 | 0.42686 |
| 1 | 0.27931 | 0.003558 | 0.530 | 0.001376 |
| 4 | 0.01916 | 0.00001144 | 9.35 | 0.00000562 |

**Numerical** [quadrature](readout.py) compares 500 and 800 nodes and truncates at twelve Gaussian widths beyond each endpoint. Local errors exceeding the whole parameter range indicate little information. They are not confidence intervals. Unknown line widths, energy-dependent loss, response tails, unknown threshold weights or unconstrained backgrounds can erase this distinction.

Retain the earlier [four-line control](../LAW-0284/gates.log) of 0.369502 ± 0.004827 versus independent 0.018641 ± 0.001353 over 10,000 synthetic trials. A shared binary gate reproduces the larger rate. Randomize channel losses separately, audit rejected and silent preparations and retain start counts before using a conditional spectrum. No actual detector likelihood was fitted.

## Can this describe an electron?

The [Borexino limit](https://arxiv.org/abs/1509.01223) of $6.6\times10^{28}$ years at 90% confidence is for electron decay into a neutrino and a monoenergetic photon. The channel violates the charge symmetry here. It cannot be used to bound the parent's charge-preserving transition to a lighter charged field and a reference wave.

As a deliberately adverse calibration, equate half the neutral pair rest energy with 0.511 MeV, assume a homogeneous medium extending to the detector, e=0.30 and use the model up to six mass units. B then admits photon conversion from about 2.835 MeV on the axis. For the tested transverse polarization at 3.066 MeV the [tree patch bound](stability.md) would give a mean path below 716 m. [COMPTEL](https://arxiv.org/abs/astro-ph/9710211) observed a Crab continuum across the MeV band. A short absorption length is a serious conflict for a corresponding line of sight. The angular attenuation and actual beam have not been modeled. There is no all-sky exclusion from one ray, nor does this spin-zero multiplet describe electron spin. The scalar benchmark already fails universal inertia at small momentum. A new ultraviolet scale, other medium, or changed coupling would cost new assumptions. The continuum model also lacks an isolated charged state by construction. Neither model is identified with ordinary matter.
