# A laboratory test with a matched alternative

No experiment has been performed. Costs below are incremental planning ranges in USD assuming facilities and data access. The critical comparison is a prediction from one drive pattern to a different one. A common resonance by itself is insufficient.

## 1. A 32-channel reversible spring network

**$8k–25k** with an existing multichannel controller, signal analyzer and independent voltage or displacement probes. Start with a calibrated real-time wave emulator. An independent passive realization can use capacitors for channel inertia and inductive links for reciprocal restoring forces. The latter requires component and loss characterization and separate costing. Recording a calculation of the specified matrix on one computer would only demonstrate implementation.

Use one shear component first. Let $s_i=(i+1/2)/N$, $w_i=s_i/\sqrt N$ for i from 0 to 31. Calibrate the independent oscillators at frequencies $f_*\sqrt{s_i}$ with $f_*=1$ kHz and unit inertia. Replace the ground springs with links $K_{ij}=2s_i s_j/N$ for distinct pairs. The Laplacian is $H=\operatorname{diag}(s_i)-2ww^T$. Add identical, independently calibrated grounding $x=0.25$ for the static scan. It represents a known spatial stiffness, not a measurement of physical distance. The readout for drive y is the work susceptibility $y^T(H+x\,1)^{-1}y$ in calibrated units, twice reversible loading work at unit final force amplitude. Collect forward and reverse ramps and exclude dissipated work by independent hysteresis measurement.

**Adversary.** Without revealing the wiring, a second team can install positive links $K_{ij}(1+0.8q_iq_j)$. Let $h_i=w_i q_i$ with gains selected so that

$$
\sum_i s_i q_i=0,\qquad \sum_i s_i^2q_i/(s_i+x)=0.
$$

The two conditions keep the uniform zero mode and make the new drive orthogonal to the first in the static response. The second kernel is $H'=H-1.6hh^T$. Both have the same entire bare spectrum, same common-mode residue, and identical static w reading. Individually clamping all other sites in the coupled array would provide additional calibration and could reveal the difference. Do not use that information to tune predictions.

For N=32 reverse channels 12 through 24 inclusive, use $q_{11}=0.1257802143$ and $q_{25}=0.1785697073$, all others +1, zero-based. Two gain changes are required for exact discrete matching. Use identical h on both networks. With $B=\sum h_i^2/(s_i+x)$ the second h response is $B/(1-1.6 B)$ by direct inversion.

|Drive|Minimal links|Alternative links|
|---|---:|---:|
|w, calibration|1.172811|1.172811|
|h, held out|0.325682|0.680048|
|h divided by minimal h|1|2.08808|

[Computed gains, additional sizes and spectra](spectrum.log). Randomize hidden wiring and sign codes. Measure individual response channels, net force, drive work, stored energy and heat. Check a disconnected channel, uniform impulse, injected 10% gain error, reversed drive order, and independent probe swapping. With grounding removed, balanced drives avoid secular drift. With grounding present the common mode should be at 500 Hz. Unknown global feedback or active gain invalidates the passive interpretation.

**Decision rule.** Use the first 64 valid independent blocks of 80 attempts. Let Y be the held-out h reading divided by 0.3256815238 minus one. Require Gaussian per-block SD at most 0.08 and bounded systematic bias 0.01 including all calibration errors. Qualify independently. Reject the minimal law if $|\bar Y|>0.01+2.576(0.08/8)=0.03576$. Two-sided size ≤0.01. The worst-case power at a 10% departure is at least 0.99999997 conditional on enough valid readings. With independent, response-blind validity at least 0.95, the probability of too few blocks is below 3.74e−7. Unconditional power exceeds 0.9999995. Keep all misfires, silent, clipped, late, failed and repeated preparations in the denominator. Differential missingness, correlated drift beyond this model, response-dependent selection, or inadequate power calibration makes the trial inconclusive. [Calculation](matter.log).

## 2. Does the pole travel?

**$20k–60k** for a larger programmable lattice, using independently clocked collection and an existing platform. Build a ring of locations with variable same-channel neighbor stiffness. For a nearest-neighbor chain address its calibrated $k^2=4\sin^2(p/2)$ using phase ramps, or twisted boundary conditions. Compare squared speeds $1$ and $1\pm0.4(s-1/2)$ with hidden signs. Match the complete zero-momentum response. At k=0.5 use negative, zero and positive slopes as the below-band, threshold and continuum controls. The predicted positive-slope pole half-width is 0.005171 in squared frequency, about **5.2 Hz** in cyclic frequency for a 1 kHz unit. At k=0.25 it is about 0.83 Hz. These are pole conversions, not exact half-maxima of asymmetric spectra.

At k=0.5 use at least 4096 simulated channels for a characteristic band spacing of $1.1/4096$, then double resolution. At k=0.25 target 32768 or more. The code checks finite matrices through 512 and solves the infinite continuum separately. Test for recurrences as the size grows. Require independent linewidth and frequency resolution below a tenth of the nominal width, with total observation long enough to resolve it. Check intrinsic losses by isolating the channels, reversing propagation, varying launch spacing and inspecting echoes. Unresolved splitting or an imposed finite lifetime cannot establish a continuum. The measured signature is loss of a size-independent spectral line at fixed k, with small-k width tending to the fourth power in squared frequency. Repeating on a physical material would require access to its channel spectrum. No material realization is assumed.

With five equal copies inject plus, cross, xz, yz and longitudinal traceless drives with equal calibrated overlap. The minimal medium predicts the same residue for all five. A tensor-only projection would remove the last three. Test the [speed relation](gravity.md) independently. The [0459 emission ratio](../LAW-0459/lab.md) remains a useful massless linearity control. All three bench checks admit conventional fixed-spacetime wave mechanics.

## 3. Cheapest direct matter test

**$2k–10k** for analysis if new correlated lattice replicas and momenta are available, excluding generation of new ensembles. Freeze the physical prescription at 0.99810 GeV and the external single-pole prescription at 1.80369 GeV for the total A slope. Mask the slope results until scale setting, current renormalization, joint quark and gluon correlations and form-factor parameterizations are fixed. Require independent physical-mass ensembles, several volumes and lattice spacings, and an uncertainty envelope that includes shape variation. An independent calculation of $A'(0)$ would be especially useful.

For one declared Gaussian estimate with standard error ≤0.06 GeV and bounded bias ≤0.03 GeV reject the physical prescription for distance above 0.18455 GeV from its center. Size ≤0.01 and power >0.99 against the other point under those assumptions. Predictions can both fail. Current dipole and z reconstructions disagree by 0.321 GeV, so their spread fails the proposed bias control. A missing ensemble or uncertified bias means inconclusive. A new J/ψ campaign would first need a derived mapping to the gluon component. This plan is a prospective criterion, with no claim of booked beam time or access to unpublished configurations.
