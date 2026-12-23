# Measured coherence against the fixed prediction

The [protocol](gate.md) preceded the literature scoring. Older lifetime scales and the likely direction of failure were known. [Inputs](observations.csv) · [Likelihood code](fit.py) · [Numerical results](fit.log).

## Input map

Use NIST neutral isotope masses for [strontium](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Sr) and [aluminum](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Al). Subtract one electron mass for the ion and neglect its few-eV ionization correction. The free-electron count is reduced by one as well. Use [CODATA 2022](https://physics.nist.gov/cuu/Constants/) through SciPy, the [Sr clock frequency](https://arxiv.org/abs/physics/0611067) and the rounded Al⁺ transition frequency in [Clements et al.](https://arxiv.org/abs/2007.02193). Sub-percent rounding has no bearing on the disparity. The published times below are distinct summary fits, with no raw shot reconstruction.

|System|E, GeV|B, MeV|Gap frequency, THz|Single-atom rate, per second|Predicted longest observed decay time|Published fit|
|---|---:|---:|---:|---:|---:|---:|
|⁸⁷Sr|80.9551|757.356|429.228|276.620|3.615 ms|13 ± 1 s|
|²⁷Al⁺|25.1326|224.952|1120|5804.24|86.14 µs for parity|19 ± 11 s for parity|

For [Sr, Fig. 4a](https://arxiv.org/pdf/2505.06437#page=6), use standard readout at 75 recoil energies. The inferred ellipse contrast is the amplitude of each ensemble, one factor of $\exp(-\Gamma T)$. The standard coherence fit is in the accompanying text. Hyperfine-resolved readout gives 19 ± 3 s and uses extra information. The roughly 150 s echo involved different trap depth and erasure conversion. Neither is an independent additional score. At about 12 s the standard Ramsey contrast is still about .39 by inspection. Its individual error is obscured by markers, so use the fitted time. Under independent phase mixing and the same measurement operation for each atom, the maximum contrast at 12 s is below $10^{-1400}$.

For [Al⁺, Fig. 3a](https://arxiv.org/pdf/2007.02193#page=5) the parity observable has two independent legs with common laser phase canceled. The reported exponential fit is for the less magnetically sensitive transition. The longest point at 8 s is graphical. Reading the ordinate against the 0–.8 ticks gives about .275 ± .075. Its estimated contrast uses bootstrap errors. We give a direct point sensitivity calculation and retain the exact numerical lifetime summary as a separate comparison. No multiplication of the two.

## Likelihood and bound

Take the quoted 1/e times as Gaussian measurements $y\pm s$ of $1/(b+m a\Gamma)$, with $m=1,2$ legs respectively and $b\ge0$ the total conventional contrast-loss rate. $a=1$ is the frozen hypothesis, $a=0$ the null. For the bound only, change the return rate to $ar$ and reset drift to $1-ar\tau$. No estimate of $a$ was used to score the hypothesis. An exponential prior on $b$ with mean $\beta$ gives evidence proportional to

$$
Z(a)=\int_0^\infty \exp[-(y-1/(b+ma\Gamma))^2/(2s^2)]\, e^{-b/\beta}\,db/\beta .
$$

Two quadratures in log rate and prior probability agree to relative $10^{-7}$. Equal prior model odds. The zero-background ceiling also applies to any independently multiplying visibility bounded by one for a normalized 1/e crossing. These summary likelihoods approximate a constant background rate. The Sr study used detailed dynamics and common laser rejection. A Gaussian continuation far below measured lifetime should not be interpreted as calibrated tails of a raw experiment.

|Observation|Best log likelihood H12 relative to null|Null/H12 Bayes factor with $\beta=.1,1,10$ per second|One-sided 95% upper $a$|
|---|---:|---|---:|
|Sr time|−84.45|3.29 × 10³⁵, 6.65 × 10³⁴, 7.14 × 10³³|.0003184|
|Al⁺ pair time|−1.49|2.30, 1.50, 1.09|.0000950|

The one-sided limit uses $a\le1/[m\Gamma(y-1.645s)]$ only for positive denominator. Al⁺ barely meets that condition, so its fitted-time limit is sensitive to the error model. The small time likelihood ratio and the sharp one-sided inversion are compatible for a very uncertain time. The Sr result alone rejects independent binding returns conditional on the reported coherence interpretation. Even the broader bounded-mark lower rate of 112.1 per second gives a Sr ceiling of 8.92 ms.

**Direct Al⁺ amplitude check.** Uniform unknown zero-delay parity amplitude in $[0,.5]$ including technical attenuation, predicted amplitude $A e^{-2a\Gamma T}$. Integrate a Gaussian contrast likelihood at the approximate 8 s point. The null/H12 ratio is 312. A positive fitted magnitude can be biased near zero. With equal Gaussian noise on the two quadratures, the Rice amplitude sensitivity calculation instead gives 35.6. Using .26 ± .09 gives 29.1 and 4.39 respectively. These are graph-based approximations with model dependence, not supplied likelihoods. Gaussian one-sided inversion at .275 ± .075 gives $a<1.29\times10^{-5}$. Fits to raw parity shots with all flags would supersede these estimates.

**What is constrained?** In a pair with common Poisson rate $c$ plus independent rates $r-c$, the relative rate is $2(r-c)(1-\cos x)$. Thus the Al⁺ fitted-time comparison requires $c/r\ge .999905$ for unit marginal strength under that reinterpretation. In Sr, suppressing independent noise within the ensemble by making it common to all atoms would change the experiment's response. Its standard readout bounds independent noise, without implying an absolute single-atom bound on arbitrary correlated noise. The corresponding fixed-rate, small-phase effective step bound from Sr is $c_{\rm light}\tau_{\rm eff}<4.35\times10^{-20}$ m using $\tau_{\rm eff}=\sqrt{a}\,\hbar/E$. This is a conditional timing conversion. No bound on the independent gravitational grain follows.

## Tests with identical predictions

For the following restricted observables the specified likelihood functions are identical point by point, giving log likelihood ratio 0 and Bayes factor 1 with matched nuisance priors. This is analytic cancellation. It is not a refit of the original events.

|Observation|What is held fixed and where equality ends|
|---|---|
|[Reactor and accelerator oscillations](https://arxiv.org/abs/2306.14699), [IceCube 2026](https://arxiv.org/abs/2610.14144)|Elementary neutrino mass eigenstates have $B=0$. There is no new damping of the usual oscillation phases. Fix source and detector responses. Published limits on energy-dependent propagation cannot be recast as limits on a bound atom's clock.|
|[Macromolecules and 2026 sodium clusters](https://arndt.univie.ac.at/research/quantum-classical/record-quantum-macroscopicity/), [Bragg atom interferometry](https://arxiv.org/abs/2605.26860)|For factorized equal internal evolution the new map acts only on internal states and disappears under partial trace over them. Momentum splitting alone supplies no internal gap. Path-dependent clock channels and Raman internal-state interferometers require a different map.|
|[Copper](https://arxiv.org/abs/2109.14980), [germanium](https://arxiv.org/abs/2111.13490), [0437](../LAW-0437/README.md)|No extra transitions for a closed sample with the full energy generator and a stationary dressed state. The old 84 pW/kg heat floor arose from spatial kicks. There is no coupled detector theory here and no universal bound for a local extension.|
|[MICROSCOPE](https://arxiv.org/abs/2209.15487), [0445](../LAW-0445/README.md)|Assume ordinary metric coupling, no extra scalar charge and a fixed classical trajectory. Extra Ti–Pt differential acceleration vanishes. The measured −1.5 ± 2.3 statistical ± 1.5 systematic in units of $10^{-15}$ differs from zero by .546 standard deviations in quadrature. The earlier coupling bound near $2\times10^{-9}$ concerns a different parameter.|

The direct clock comparison fails in the model's own domain. There is no reason to count undisturbed sectors as positive evidence. See [energy limits](energy.md) for the interaction caveat.
