# What can the records distinguish?

[Score code](likelihood.py) · [Outputs](likelihood.log) · [Calibration and prior uncertainties](../LAW-0266/prior/README.md) · [Proton exposure](../LAW-0264/proton/README.md)

**Conditional scores.** We have no new torsion measurement, no primordial history singled out by these models and no event sample of reheating. These are sensitivity studies with explicit priors. Fitting a complete likelihood to raw experimental data would require the missing transfer, selection functions and correlations. The [cold ledger](vacuum.md) counts the shared offsets and extra matching choices.

Use equal prior odds for three point hypotheses after matching the central input masses. The paired row uses the D and L charged hybrid at fixed masses. The mixed row uses the parent tuned U angle. To isolate what the existing record can see, condition each row on a separately calibrated early amplitude 2.10255241×10⁻⁹, tilt .96526525 and a phase-blind exit. The mixed and hybrid rows do not have an independent calculation establishing this launch. They would need a refit. Do not count it as a successful prediction.

* Use independent Gaussian sensitivity scores centered at zero gauge gap with width .25, expansion residual zero with width .1, power 2.1×10⁻⁹ with width .021×10⁻⁹ and tilt .965 with width .001. These are inherited test tolerances. They are not an experimental covariance. Impose the nominal torsion screen at 54.0339 μm with fixed strength and require the positive block. The three point hypotheses pass. Tightening the gap to .01 as a hard gate leaves only the mixed example.
* The inherited Super-K null proxy uses a Poisson mean v times the squared matrix element relative to its center, with a Gaussian amplitude prior of fractional variance s=(.015²+.020²+.025²)/.159². Integrating gives exp[−v/(1+2vs)]/√(1+2vs). Detection exposure and vector-current assumptions are fixed. Unspecified flavor structure can change the ranking.
* Use J uniform on [−Jmax,Jmax] and a single-source EDM gate |θ|≤10⁻¹⁰. Its acceptance is min(1,J₀(1−ρ²)/Jmax) where J₀≈3.205×10⁻⁶ GeV⁴ and ρ is the cold mixing ratio. Other EDM sources are absent in this exercise. A [neutron slope uncertainty](../LAW-0266/prior/README.md) widens the absolute bound.

For a supplied instantaneous radiation closure, ΔN=−.0874414 relative to target and Jmax=10⁻⁵ GeV⁴, the relative evidences are

| Matched cold route | Gap | Range μm | τ in 10³⁵ yr | Score | BF vs linear |
|---|---:|---:|---:|---:|---:|
| Lighter linear | −.139524 | 52.9204 | 3.066 | .14495 | 1 |
| Paired hybrid | +.132993 | 52.3247 | 4.404 | .15924 | 1.099 |
| Mixed U | +.001333 | 52.3247 | 5.901 | .18969 | 1.309 |

For Jmax=10⁻⁶ the last two ratios become 1.074 and 1.279. These ratios condition on matching. They do not integrate the probability of the tuned mixed angle. With a uniform p prior and both slopes externally fixed, imposing the extra parent width costs about 3×10⁻¹⁷. Releasing those slopes removes this particular cost. For exact pairing compared to the sterile mirror at equal range and J, a uniform prior over 36 grouped charged assignments and a hard .25 gap screen gives BF .05761. Restricting the prior to the two survivors gives 1.037. These are different model spaces.

## Reheating comparisons

At fixed cold model use equal prior mass on the histories being compared. All non-expansion terms above cancel when the same primordial perturbations are assumed. Relative to zero expansion residual, the phase-blind radiation closure gives .6823, .7497, .8706 for ξ=0,.01,.03. The q=2 nonlinear orbit history has .9180, or about 1.35 times the ξ=0 prompt score, before the separate coherence test fails. These are conditional ratios, using exp[−(ΔN/.1)²/2]. For identical phase-blind closures, the likelihood ratio between production mechanisms is exactly one on this record.

The coupled histories fail different additional hard gates. At the fixed six slow-decay fractions the free fermion, monotone angular gauge and common-width 42-copy impulse routes fail the specified visible prompt test. The coherent slow orbit fails persistence under the stated band conditions. The rapid independent bath meets the expansion screen if its outgoing energy becomes radiation. If it stays freely hidden, the entropy test fails. Resonant charged partners have no computed nonlinear visibility distribution. Assigning a Bayes factor to missing distributions, or dividing two zero acceptances, would fabricate evidence. The fraction deposited, widths, contact subtraction, plasma interactions, delayed angular conversion and dark abundance are not independently identifiable here.

## Range precision

A .59576 μm difference requires combined uncertainty below .19859 μm for nominal 3σ or .11915 μm for 5σ at fixed susceptibility. For a hypothetical Gaussian range reading of 52.92042±.10 μm and uniform χ^(1/4) from 75 to 76 MeV, integrating over this one nuisance yields BF only 1.154 for linear over canceled mixing. Better knowledge of χ matters. A force fit uses a scanned separation and a common torque template. The precision numbers are not stage resolutions.
