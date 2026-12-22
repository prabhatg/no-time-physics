# Which measurement helps?

**Measure the top through a short-distance threshold scan, and reduce matching uncertainty first.** A better bottom mass will not make the present model decisive. [Forecast code](power.py) · [Joint forecast](power.log) · [One-input and precision controls](predict.log). These are designs. No data point for the held-out top test is supplied.

## Material response per input change

Calibrate once on the common trajectory. Vary the indicated input up and down, repeating the two calibrations. Half the change in predicted pole mass gives a local response. These do not add linearly as errors.

|Input change|Response GeV|What a new measurement could determine|
|---|---:|---|
|Running bottom ±.00426 GeV|.0000009|Mainly proximity to the critical edge. Tiny forecast response under this one-loop shooting law.|
|Hypercharge ±.0005 at 173|.0764|Electroweak boundary. A high-scale point also tests the assumed running.|
|Weak ±.001|.0580|An electroweak control|
|αs(MZ) ±.0009|.516|QCD calibration matters appreciably more than the bottom error|
|Crossover ×10 or ÷10|1.538|An independent physical cutoff rule would help|
|Electroweak top matching ±1% in log|1.637|Needs a weak-scale matching calculation|
|Running discrepancy ±2% in log|3.558|Dominant assumed theory spread|

The mass sensitivity to a bottom shift is small because common calibration moves $B_*$ near zero, while most of $T_*$ is set by $X_*/3$. Do not turn this response into a sub-keV accuracy claim. A genuine test of the bottom prediction needs independent gravity coefficients to better than their branch margin and a branch-selection argument.

**Top.** A lepton threshold scan constrains a short-distance mass. [FCC-ee projection](https://arxiv.org/abs/2503.18713) reports about 6.8 MeV experimental and 35 MeV missing-order sensitivity in a potential-subtracted scheme. A 50 MeV total experimental and matching proxy would be useful after a direct short-distance conversion. A pole mass is infrared sensitive. Do not attach that precision to it. In our proxy the conservative .30 GeV pole allowance remains in the ensemble. The prior-predictive logarithmic width .02290 already exceeds .02159 needed for 90% power at the preselected .070 log displacement, even with an exact mass measurement. With a 50 MeV proxy, the Gaussian budget permits at most .01850 independent running uncertainty if other errors remain fixed. With 1 GeV measurement error the target is .01763. Discarding the model error because the instrument improves would be unjustified.

**Hypercharge.** With the stated one-loop running the 10 TeV target is .366338. Propagating the inverse slope gives .000268, about .073%, as a direct high-scale error corresponding to half today's assumed ±.0005 input width, ignoring running and threshold errors. This must be a determination of the matched coupling from an electroweak observable with PDFs and radiative corrections, not a tree-level reading of one neutral-current asymmetry. Even eliminating the present gY error changes the idealized power from .86376 to .86388. A high-scale point is more interesting as a veto on extra charged thresholds or a wrong gauge law. The fully interacting PT extrapolation of hypercharge already misses the imposed anchor badly in the formal one-loop continuation.

## Likelihood and power under specified alternatives

Use log mass relative to the central calibrated forecast. Let qᵢ be a common draw and wᵢ the paired split draw, both in this log coordinate. For a prospective Gaussian measurement with log error e the predictive density is the sample mean of $N(x;q_i,e^2)$. Replace q by w for a split, and replace $e^2$ by $e^2+.10^2$ for the free response. This integrates the extra coefficient on the frozen prior. There is no BIC multiplier. Different split widths would change the odds.

|Design reading x at e=.01|Common/split|Common/free|
|---|---:|---:|
|Exactly central|1.140|4.131|
|+.070|.512|.0989|
|−.070|.411|.1036|

The common predictive CDF supplies both 2.5% cutoffs. Translate the full distribution by +.070 to evaluate power. At 1% instrument precision the rejection size is .050, power .801 and the 90% shift is .08093. At the optimistic 50 MeV proxy using the same prior and draws, power is .865 and the 90% shift .07389. These are prior-predictive powers conditional on **accepted mass estimates** with the assumed error law. A real scan must count failed runs, calibrate the energy axis and efficiencies, include beam spectrum, backgrounds and theory correlations, then report coverage under the actual scan likelihood. A disagreement could reject the selected transfer, never all UV completions.
