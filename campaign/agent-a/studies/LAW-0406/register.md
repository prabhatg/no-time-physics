# Closed lines and experimental triggers · 22 December 2026

This supersedes the status in [0404](../LAW-0404/register.md). Original likelihoods, signs, splits, covariances and stopping rules retain priority. No automatic monitoring or new line. Manuscript on hold.

|Line|What remains established|Reason to close|Reopen only on|
|---|---|---|---|
|[Causal-set fields, 0384–0393](../LAW-0393/README.md)|Positive spectra impose a high-momentum floor. Scoped deletion and routing obstructions survive.|Counting did not fix the matter action. The same metric law ties.|An independent action fixing a dimensionless choice and predicting another response, or data resolving an existing discriminator.|
|[Holography, 0394–0400](../LAW-0400/README.md)|Exact finite cuts and half-chain boost, conditional massless scalar coupling under geometric volume, Wald and independent source premises.|G still calibrated. The volume rival passes. Horizon saturation lost the joint test.|Independent regulator or non-universal standard. New raw calibration or preparation data for the ion test.|
|[Asymptotic safety, 0401–0402](../LAW-0402/README.md)|Yukawa difference identity and physical branch inequality in the stated truncation.|Tested closure fails. Broad top forecast cannot repair it.|Physical branch stable across schemes plus a second held-out prediction with joint matching errors.|
|[Acceleration, 0403–0404](../LAW-0404/power.md)|Λ and H tracking diverge away from today.|No force or normalization derivation. RC100 held-out power .301 simulated.|Pre-data mechanism for both quantities, or separately the empirical gate below.|
|[Recoil, 0405](../LAW-0405/README.md)|Conditional action equality and mass sensitivity. The general rank proof is now [formal](Work.lean).|Two diagonal cells confound apparatus with species. Crossed data still need independent calibration.|Both species in both instruments at ≤.154 ppb per cell with independent support and outgoing-light measurements, or a genuinely new independent Cs or Rb recoil result for a diagnostic update.|
|[Charge, 0406](theorems.md)|Compact charge lattice with a sharp conditional gap. Zero remains possible.|The allowed integer embedding is unbounded.|A necessary interaction or global condition derived independently, or the registered direct neutron release for a test of zero.|

## Release review

As of 22 December, no qualifying new release was found in the searches made for this checkpoint. This is a public-source check, not a guarantee about unpublished results. The [December 21 lock](https://github.com/prabhatg/no-time-physics/blob/7f38623e5cca64b9158d66a78b0e373316c5b9fc/campaign/agent-a/studies/LAW-0402/next.md) is only a day old.

* **TM1.** [59.1-day result](https://arxiv.org/abs/2511.14593) and [207.2 live days](https://arxiv.org/abs/2609.37895) are historical. The latter reports .3036±.0064, submitted September 29 and revised December 16. It was missed at lock time. The predicted .31849 is 2.33 of those experimental SDs higher. No score. Use the first increased-exposure JUNO solar likelihood after the lock. Use a cumulative release once. Remove duplicated reactor priors and any overlapping inputs. No multiplication by the historical global fit. Follow the original ordering, splitting and nuisance prescription. A profile proxy must be labelled, and an inseparable duplicated prior prevents a decisive result. A global reanalysis alone does not qualify.
* **Recoil.** The [CODATA inputs](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=38), [Parker Cs](https://arxiv.org/abs/1812.04130), [Morel Rb](https://doi.org/10.1038/s41586-020-2964-7) and the 0405 AME update are already used. Searches for independent h/m, recoil and fine-structure measurements found no newer qualifying reduction. A new mass evaluation, apparatus prospectus or theory estimate does not count. A single new optical result can update the composite diagnostic only.
* **Neutron.** First independent post-lock signed direct deflection with electric reversal, documented calibration and systematic covariance. Use the published nuisance likelihood or the registered Gaussian fallback. Preserve the prior width and alternatives. No EDM, bulk neutrality or old-data combination. The [historical constraints and linked gas and neutrino designs](revision.md) are separate. [QNeutron at PSI2025](https://indico.psi.ch/event/16492/contributions/58120/) used 2024 events. See [physical audit](physical.md).
* **Galaxy evolution.** Preserve the [0404 lock](https://github.com/prabhatg/no-time-physics/commit/ff1cb0d09b21e3e15b68772156dbb6018ba432e1), equal local amplitudes, response, identifier split and both 90% power gates. No new table satisfying independent baryonic mass, geometry and joint speed covariance was identified. Freeze any new catalogue mapping and extra radius likelihood before use. No SPARC fit.

## Measurement budget

[Recompute](design.py) · [Forecasts](design.log). Two-sided size .05, Gaussian planning, $P=\Phi(D-1.95996)+\Phi(-D-1.95996)$, $D=|\Delta|/s$. Require D ≥ 3.241515. These are prospective design calculations, with no new experimental likelihood evaluated.

|Observable|Reference effect|90% requirement|
|---|---|---|
|JUNO solar fraction|B's .00929 displacement|Total SD ≤.002866, independent experiment ≤.002832 with the reactor contribution below.|
|Crossed Cs/Rb|1 ppb interaction|≤.15425 ppb independent per cell. For the mean, .20 ppb already gives .98484 power under the old budget.|
|Reversed-field neutron|3.5 × 10⁻²² e and nearby 1 × 10⁻²² e|Total SD ≤1.080 × 10⁻²² e and ≤3.085 × 10⁻²³ e respectively.|
|Outer galaxy velocity|z=2, baryonic ratio .1, Δ ln v=.24501|Total SD ≤.07558. In the 80%-gas example, target ≤.0916 dex for each independent mass component with .04 shared log-speed error.|

**JUNO planning.** Integrating the locked Daya Bay prior with 64 and 128 point Gaussian quadrature gives .31849358 with SD .00043704. The table assumes independent reactor and solar summaries only for planning. For the primary and nearby lock displacements .021 and .010 the total-SD thresholds are .006478 and .003085. B's separate .00929 sensitivity has power .306 at .0064 ignoring reactor error. No change to the scoring alternatives.

For an illustrative next release at double the 207.2-day exposure, take $s_{\rm exp}^2=f^2+(.0064^2-f^2)/2$. Use .003 as an assumed non-improving component for planning, not an inferred floor. This gives experimental SD .00500, total .00502, powers .457, .513 and .987 at .00929, .010 and .021. Varying f from 0 to .004 gives .533 to .411 power at .00929. The [JUNO conclusion, p. 11](https://arxiv.org/pdf/2609.37895#page=11) identifies Bi–Po backgrounds and efficiency as significant. Reactor spectrum, detector response and common nuisance information also need propagation. The day of the next release and its actual precision are unknown. Scaling every uncertainty as exposure to the power −½ is optimistic.

**Galaxy assumptions.** Use [0404's derivative](../LAW-0404/measurements.md) in the independent-radius example with log radius SD .05, log-speed SD .04 and independent stellar and gas mass errors. The stricter of the two local slopes allows .1173 dex without an additional shared error, .09159 with .04 shared. At .10 dex with that floor the constant-side power is .876. This is a local one-object benchmark with a known anchor, not the held-out survey power.

**What a future neutron null could say.** The primary [0402](../LAW-0402/next.md) residual prior is a normalized Gaussian with SD 10⁻²¹ truncated at unit magnitude. At hypothetical total SD 10⁻²² e a zero observation would give fixed/free BF 10.05, or 3.48 to 30.02 under the locked width sensitivities. A +3.5 SD observation instead gives .02336 for the primary prior. Truncation has negligible effect here. The signed deflection, with systematics and selection, remains the real test.

Exploratory prior warning, separate from the lock. Draw the positive attaining embedding uniformly over integers t from 0 to K−1. With that same hypothetical zero reading the alternative/null evidence averages $\exp[-(10^{22}/(6(t+1)))^2/2]$. Monotone block sums give about .0497 for K=10²¹ and .9979 for K=10²⁴. The limit is one by convergence of arithmetic means. Rounded zero entries for small K in the log are numerical underflow or rounding. This illustration measures how much a prior cap matters. It is neither a recommended replacement prior nor data evidence.

**Count unchanged.** 15 supplied, 20 inclusive, one prior conditional and zero unconditional. Reopen only on a qualifying event or a new user request.
