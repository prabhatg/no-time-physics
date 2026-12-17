# Does measuring the fields fix the clock density?

**Additional investigation after [review #445](https://github.com/prabhatg/no-time-physics/pull/445).** [Forecast](bridge-plan.md) · [Matched spectra](ident.py) · [Weights](ident.log) · [Instrument costs](copies.log) · [Order experiment](order/README.md)

## A link and a way to break it

Propose a Poisson production law per proper four-volume with intensity ρ=κ∫t dν₂. The density has units of mass to the fourth power. κ is a free dimensionless efficiency, set to one in comparisons. No action here derives stochastic detector clicks. With B∞=0 in [the transverse action](action.md), monotone convergence gives

    lim Q→∞ B Q X(Q) = ∫t dν₂ = ρ/κ.

Thus the limiting local contact of the **propagator** 1/(BQX) is κ/ρ for finite first moment. In principle this measures the proposed density under a common normalization and an independently fixed contact. A contact is invisible to strictly separated-point measurements. A remaining bare term must first be subtracted. Adding an independent contact to the readout changes the inference. This equation links a rate to the ultraviolet response under the model assumptions and supplies a concrete missing measurement.

**Certified finite counterexample.** For each cutoff u let b(u)=∫₂ᵘ T dt. Form common filters by mixing (B/b(u))·1_{t≤u} with nonnegative weights summing to one. This automatically saturates the stress budget. Require the total filter ≤1. Its maximum is at the lowest t. The initial equal-share choice at 3,4.25,5,6,9,12 failed with maximum 7.488734. The planned repair moves enough share to u=20 to give maximum .9. All cutoffs are in squared mass units.

Build a six-component column of the stress fraction, induced z, and both normalized inverse drops at each of Q=.25,1. Call the matrix of first six columns M. A seventh fixed column represents 20. Give an eighth cutoff at 10⁸ the share η. Add −η M⁻¹ column₈ to the first six weights. Arb certifies invertibility. Choose half the largest η preserving positivity and the cap. The linear system gives exact equality in the first six readings, with enclosures verifying feasibility. The new maximum filter is .901311 rounded up. Both filters are monotone nonincreasing, with steps and flat intervals. A literal strict decrease on every interval in the forecast is not attained.

| Reading | Base | Modified |
|---|---:|---:|
| ∫dν₂/B | 1 | 1 |
| ∫dν₁ | 4.64832719 | 4.64832719 |
| X(.25) | .975811008 | .975811008 |
| X(1) | .911764449 | .911764449 |
| z(.25)/z₀ | .999388619 | .999388619 |
| z(1)/z₀ | .997892816 | .997892816 |
| ρ for κ=1 | 23.345675 | 47214.399715 |

The predicted event rates differ by **2022.404524 times**, and the spacings by **6.706053 times**. The minimal finite-wave stress coefficients C,H between these two distinct Q values also coincide by uniqueness. At Q=4 the X and normalized z mismatches are only .000013146 and .000000149. At Q=10⁸ the relative change of QX exceeds 1000. This rival spends a high spectral tail. It matches the two-wave calibrations, not a known common sharp cutoff, all momenta or an independently measured Poisson rate. No new state was added. Allowing a free κ or local mass scale makes identifiability weaker still.

## Comparing scales without declaring them equal

**Certified conditional calculations.** Set the coordinate unit equal to the inverse tower mass unit. The old unattenuated paired limit k*=.2853004143=.526011501 M_P corresponds to a length 1/k*≈3.50508 in that convention. The volume-probe profile exp(−t/16) gives ∫fT=80.283193, **43.43406 B**. It therefore cannot be the common positive kinetic filter of the minimal action. Its rate 2073.730154 gives spacing .148188. At the positive sharp-cut saturation the rate is 8.55574768, spacing .58470325 and mean 17.919116 events per full reference diamond. The independent row optimum gives spacing .560728. These spacings are ρ^(−1/4), not fitted smearing lengths. If smearing is set equal to the sharp-cut spacing, the previous BD 1% wave criterion gives .20560 M_P, conditional on that extra identification. [Fixed-cutoff analysis](cone/README.md) finds no limiting speed split, so there is no third observed splitting momentum to equate to k*.

The same normalized kinetic response can coexist with a preferred fundamental metric, a time-parameterized Hamiltonian with relational lengths, or a Poisson record description. Under g→Ω²g with local masses and all proper momentum cutoffs scaling inversely, the intensity transforms as Ω⁻⁴. The marked process retains its law. The [Lean group calculation](order/Scale.lean) and two explicit rivals treat times and lengths separately. A fixed extra probe can break that equivalence only under an additional transport law.

## Resource prediction at the smallest allowed rate for a saturated budget

The cutoff filling the lowest thresholds minimizes the event rate by the rearrangement in [the action](action.md). This gives the most expensive duration and ruler test among the saturated unit-efficiency filters in this class. Use the same ideal independent Poisson channels as the [density ladder](order/README.md) with h=(2π/3)ρ per copy, known dimension, masks, exposure and alignment. The volume clock needs 95 copies to pass 90% within 10%. The spatial ruler needs **348 copies**. Simultaneous success first reaches 90% at **351 copies**. Copy counts refer to one unit of exposure per S and M and two per E. The bath uses two more per copy. With all six exposure units the expected event count at 351 is about 37,738. That joint geometry probability excludes the bath and chain control.

[Arb](copies.py) uses an exact third-order rational primitive for the rate, then the [Poisson sums](order/bounds.py). Before 328 copies even seeing the outer tag has probability below .9, so the spatial gate is impossible there. At 347,348 the ruler probabilities are .89977947,.90025172. At 351 volume time and spatial hit jointly with probability .90052338. Including the sufficient thermal region only guarantees .55776547 there. At 4096 copies the combined volume-time, length and thermal probability exceeds .99702. No proof of minimal thermal cost is claimed. These probabilities are model calculations per independent preparation with all blanks counted. Apparatus, calibration, flux, backreaction and sample independence matter.
