# What the neutron tells us

## Temporal order and a parity-odd measurement

A time-oriented order of scalar events admits a spatially reflected embedding. Future cones and all interval counts agree. A spin is axial and momentum polar. Their scalar product changes sign. Even a fully known time ordering therefore cannot choose the sign of the beta correlation. This is an identifiability result, not a requirement that weak interactions respect parity. A prepared volume form, chiral representation, relational handed instrument or spontaneously oriented domain is additional structure. [Lean](Work.lean) checks the reflected cone, spin readout and sign contradiction.

[PERKEO III](https://arxiv.org/abs/1812.04666) reports $A_0=-.11985$ with statistical and systematic errors .00017 and .00012. A hand independently reset with equal probabilities **conditional on detection** and otherwise mirrored rates predicts zero. One fixed domain with uniform sign and uniform magnitude from zero to one gives a nearly constant predictive density 1/2. Against a Gaussian of combined width .00020809 at zero the formal log₁₀ ratio exceeds 72,000. Gaussian extrapolation over 575 standard errors is not a calibrated claim. Even inflating the error a hundredfold leaves the null about 5.76 errors away. A two-sided 5% test has effectively unit power at this magnitude. For known magnitude the 90% power requirement for a reverse component is about .00281 using a 3.242-error displacement. With unknown magnitude the asymmetry identifies only the product of intrinsic magnitude and domain imbalance. Correlated domains and a spin apparatus transforming with the source are important rivals. Neither time nor space emerges uniquely.

## Conditional neutron EDM audit

Use the [PSI Ramsey measurement](https://arxiv.org/abs/2001.11966) $0.0\pm1.1_{\rm stat}\pm.2_{\rm sys}$ in $10^{-26}$ e cm. Propagate the following **separate** conversion distributions for $d_n/\bar\theta$ in e fm.

* [Chiral lattice fermions, 2301.04331](https://arxiv.org/abs/2301.04331) give −.00148 ± .00014 ± .00031.
* [Background field, 2607.10606](https://arxiv.org/abs/2607.10606) gives −.0050 ± .0004 ± .0008 after extrapolation from heavier pions at one lattice spacing. Treat this preprint as a sensitivity check. The difference is material.

Assume independent Gaussian errors in each line. For conversion mean k, combined error w and $\sigma=\sqrt{1.1^2+.2^2}$, let $a=10^{13}\bar\theta/\sigma$. The normalized likelihood at the null measurement relative to zero angle is
$$
(1+a^2w^2)^{-1/2}\exp[-(ak)^2/(2+2a^2w^2)] .
$$
This uses 1 fm = $10^{-13}$ cm. The sign is immaterial to this datum. No axion, independent bare angle, other operators, destructive interference or unknown heavy determinant phase may contribute. The [analysis](score.py) integrates over a normalized signed uniform admixture including both tails, using the exact determinant polynomial.

|Central charged inputs|2301.04331|2607.10606|
|---|---:|---:|
|BF zero / fixed +10⁻⁶|1.005 × 10⁸|1.250 × 10¹¹|
|BF zero / free, half-width 10⁻⁸|253|881|
|BF zero / free, half-width 10⁻⁶|25,316|88,127|
|BF zero / free, half-width 10⁻⁴|2.53 million|8.81 million|
|90% posterior upper absolute admixture, primary|5.74 × 10⁻¹¹|1.57 × 10⁻¹¹|
|Positive admixture for 90% rejection power, size .05 two-sided|1.07 × 10⁻¹⁰|3.03 × 10⁻¹¹|
|BF zero / free, primary with charged uncertainty|25,289|88,031|
|Same comparison for intensity rival|4.18|14.49|

The bound is on the **admixture under the positive reverse filter**. Marginalizing the lattice scale includes support near zero, so the tails of the prior matter. The 32,768 charged draws use independent normal inputs truncated at five errors with seed 414. Slope central 95% range [2.408,2.712]. [Results and sign controls](score.log). Zero versus free is a sparsity comparison, not evidence for the transfer theory over ordinary QCD with zero strong angle. No known correction has been shown to force the benchmark admixture. At fixed leakage width, the intensity rival is actually less constrained.

**Identifiability.** Away from zero masses, degeneracy and the Jarlskog singularities, the smooth positive Schur inverse gives local rank ten for six quark masses and four mixing coordinates. There are three diagonal survival values and six real off-diagonal components less two contact phases, plus three down gains. Fixing the loop leaves nine parameters on each regular branch. The three current-phase constraints are independent on the hierarchical branch. One EDM determines only one signed total phase combination. At ε=0 the signed Gaussian expected Fisher information for ε at fixed k and calibrated quarks is $(10^{13}k C/\sigma)^2$, C the phase slope. If k, a bare angle and a contact term are free the linear mean response has rank at most one. The two-phase rival has no sensitivity to ε through the determinant. No Bayes factor on unspecified phase measures is inferred.

## Measurements and control costs

* [Right-handed weak current](design.log). For ideal matched efficiencies, condition on observing 16 right-current quark decays in ub or td channels. At least 12 ub rejects equal moduli at size .03841, power .90683 for the reciprocal rule. With light phase space this needs roughly 467,157 inclusive quark decays **on average**. A zero-off-diagonal rival predicts no such sample. At $M_I$ the nominal weak-scale suppression $(246/M_I)^2$ is about $2.3\times10^{-13}$. There is no proposed source of on-shell events there. Neutron beta observables would require a matched W mixing and hadronic calculation.
* P2 and MOLLER probe parity-violating electron currents. The law supplies no lepton couplings beyond the inherited weak representations. No target weak-charge shift, electron EDM, LEGEND-1000 mass or MEG II, Mu3e, Mu2e rate follows. The 90% design for any specified Gaussian shift Δ is total error ≤|Δ|/3.242 at two-sided .05. At zero background an event test needs 2.303 expected accepted events. No spurious reach is assigned to an absent prediction.
* **State-dependent ruler experiment.** Tilt the 0394 logical pair probabilities from uniform to $(2/3,1/6,1/6)$. A same-branch conditional information becomes $\ln3+H(p)$ by the entropy formula. Distance rises from 2 to 2.105155. Cross-branch distance stays 3. Under the stated one-parameter preparation a two-copy SWAP on one whole triple has positive probability $(1+\sum p_i^2)/2$, changing from 2/3 to 3/4. At least 185 positives in 258 independent pairs gives size .04795 and power .90091. Assumes ideal readout, hence 516 successful six-port preparations. Outside this family purity alone does not determine entropy. This tests state dependence of an estimator. A metric carrying the same quantum records predicts the same SWAP counts.
* No map from that tilt to the quark transfer, electron mass or QCD confinement scale is fixed. With constant couplings the extra clock drift is zero on both descriptions. Optical-clock likelihood ratio one. A scalar background driving real drift would need an independent evolution and clock coupling.
