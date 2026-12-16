# Can one decaying pair serve as both clock and ruler?

**Only with separate calibrations.** At momentum five, our sufficient budgets for a shallow pair are 16,384 preparations per clock setting and 2,048 for a particular phase ruler. The ruler already carries spatial information at preparation. A resting two-daughter decay by itself gives no translation phase. A second problem affects the clock. A positive aging law fits the two rest calibration windows and all their endpoint slopes yet admits durations about one-third shorter for identical long-window survival.

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Phase.lean) · [Algebra](formal.py) · [Budgets](model.log) · [Pole transfer](bridge.log) · [All records](trials.csv) · [Scores](roll.log) · [Thermal](heat.log) · [Replay](replay.sh)

## Conditional instrument model

Use c=ℏ=1 and the rounded leading rest pairs (mass, width) (1.99,.00011638) and (1.50,.00007639). The laboratory closure is T₀=log(2)/.00011638≈5955.896. Assume one independent prepared excitation per trial with exponential survival exp(−ΓdT), d=m/√(m²+P²). Compare the ratio of log empirical survivals in moving and stationary settings against d at 10% relative tolerance. Empty preparations and survival fractions of zero or one count against the gate. The apparatus supplies velocity, initial state and gate closure. Ideal endpoint tagging requires no elapsed-time display to the reader. The exponential law is a hypothesis, especially at short times.

**Independent spatial comparison.** An ancilla controls translations ±L/2 of the same source, with L=.24. For a total momentum eigencomponent P the relative phase is PL. A coherent input of opposite momenta, or their equal mixture with intact ancilla coherence within each component, gives X-positive probability (1+cos PL)/2. The translations are conditional on the ancilla, independent of the random sign of P. Require the decay tag by closure and retain every untagged cost. The event probability is independent of sign, hence the conditioned contrast is unchanged. For two daughters the combined translation phase is (p₁+p₂)L. [Lean](lean.log) verifies the addition and zero-total-momentum limit. Substituting the individual daughter momentum for P would create spurious sensitivity.

Use the principal cosine branch, 0≤PL≤π. Require the inverse within ±10% and count no tags as failure. This test uses no clock estimate. It requires known momentum magnitude, an axis, coherent translations, phase reference, complete momentum collection and no which-path information. A common translation-invariant decay leaves the ancilla marginal unchanged. The information is available even before the decay, so success would not establish that decay dynamically created a ruler. For P=5 a half arm with visibility .439043 mimics the ideal arm. At P=8 the required visibility is negative, excluding loss alone. An unknown interferometer phase linear in P can restore the degeneracy at every tested momentum by adding P times the missing length. A separately calibrated offset is essential.

**Certified with Arb under these assumptions.** [Code](model.py). For probability p and one side of an interval at q, use exp[−N D(q‖p)] with binary relative entropy D. For time require each log magnitude within 1/21 relative error. [Z3](formal.log) checks the ratio implication. Sum the four tails. For length take the two probability edges corresponding to .9L and 1.1L. With tag probability a, averaging each tail over the random tag count gives (1−a+a exp[−D])ᴺ including zero tags. The first dyadic N with summed bound below .1 gives the following sufficient budgets, separately per gate. Earlier dyadics were inconclusive.

| P | Shallow clock per setting | Shallow spatial | Deep clock per setting | Deep spatial |
|---|---:|---:|---:|---:|
| m | 8,192 | 8,192 | 16,384 | 32,768 |
| 5 | 16,384 | 2,048 | 32,768 | 4,096 |
| 6 | 16,384 | 2,048 | 32,768 | 4,096 |
| 8 | 32,768 | 2,048 | 65,536 | 4,096 |

At P=5 the total preparation energies, rounded upward, are 131,796 shallow and 241,588 deep, counting rest plus moving plus independent arm ensembles. A surviving packet remains stored or must be discharged. The emitted daughters share the energy of a decayed parent. Supports, ancilla work, momentum resolution, recoil of the reference and resets require additional resources. No autonomous detector density follows.

**Exploratory transfer.** [Bridge](bridge.py) takes widened intervals for the mass shift and width from the μ=.5, U=20, pole-sub-0 entries of the [parent calculation](../pole.log). Replacing the exponent rate by −2 Im √(s+P²) while retaining the old N passes all eight time and eight length bounds, with a slightly tighter .0475 individual logarithm tolerance. This uses only the pole exponential. Spectral tails and preparation residues could change the survival law.

## Why calibration matters

**Switching control.** Integrate a power envelope rising and falling linearly over r on a gate of length t. The effective length is t−r for t≥2r and t²/(4r) for overlapping ramps. In lab time an identical envelope cancels in the clock ratio. With r=T₀/10 fixed in proper units, the P=5 apparent ratio divided by d is .811 shallow or .724 deep. With r=.24 on a .96 gate at P=m it is .862. Even infinite counting would miss these gates if switching were ignored.

**Exploratory counterexample**, [attack](attack.md) · [Z3 and Arb](challenge.log). Replace τ in the exponential by

    H(τ) = τ + 4(T₀−.96) u²(1−u)²,   u=(τ−.96)/(T₀−.96)

inside the interval and leave τ unchanged outside. The derivative is positive and matches unity at both ends. For a target τ=dT₀, solving H(τ′)=τ yields τ′/τ between .644 and .716 across all eight settings. The 10% bands are disjoint. This is a competing response of an aging device when the duration is unknown. It assumes an internal age scale and is not derived from the vacuum pole. At an independently known T₀/2, a midpoint threshold on the empirical survival fraction and a two-tail Hoeffding bound need 584 shallow or 1,007 deep attempts for total error below 5%.

## Same masks and finite records

**Numerical binomial draws with certified score checks.** Use every [old ID](original.csv) and [ladder ID](ladder.csv) as preparation budgets. Each stationary S, moving M and echo E hit triggers one independent copy. The ladder arm uses the union of both tag masks. M has P=m, spatial P=5. No clock and arm trials are shared. The 2D control supplies trigger counts only. This adds instruments to existing masks without treating those points as already measured decays. [Seeds and status codes](trials.py) use −1 for blank, 0 miss and 1 hit. Prepared and emitted energies use downward ticks of 10⁻⁹.

At .96 all panels have zero successful estimates for both gates and depths. At T₀ the following entries give time / spatial / joint hits.

| Original preparations | Shallow | Deep |
|---|---:|---:|
| Fixed 8 | 0 / 0 / 0 | 0 / 0 / 0 |
| Poisson 8 | 0 / 1 / 0 | 0 / 0 / 0 |
| Fixed 256 | 8 / 7 / 1 | 10 / 0 / 0 |
| Poisson 256 | 19 / 9 / 1 | 7 / 2 / 0 |
| b=1, 32 | 9 / 19 / 7 | 10 / 14 / 3 |
| b=4, 32 | 14 / 28 / 13 | 17 / 30 / 15 |
| b=16, 32 | 30 / 32 / 30 | 23 / 32 / 23 |
| b=64, 32 | 32 / 32 / 32 | 31 / 32 / 31 |

The long b=64 tests consume 1,047,657 excitations per depth. The [conditional audit](transfer.py) sums the stationary binomial probabilities allowed by each moving survivor count and multiplies by the independent arm lower bound. At b=64 the mean success bounds are .999348612 and .996339244. In the .96 inherited 256-case panels requiring just one decay per channel bounds joint success below 3.13×10⁻¹⁰.

## Accelerated thermal control

**Certified given numerical sites and a separate bath assumption.** Use [the inherited Rindler radii](../../LAW-0206/unruh/README.md), all sites and two gaps m. At radius R posit a two-level Markov bath with upward rate Γn and downward rate Γ(1+n), n=1/(exp(2πRm)−1). Opposite initial states give probabilities proportional to those rates times [1−exp(−Wt)]/W, W=Γ(1+2n). Use t=2R atanh(1/4), half that integrated strength for smooth switching, and the stationary limit. Local detailed balance survives common switching but pooling weights radii differently. This is an imposed long-time response shape extended to finite gates. It omits quantum transients, acceleration work and the microscopic two-vector bath.

[All thermal records](heat.csv) compare far and near log-rate ratios divided by each gap. At half strength on 256 Poisson preparations, 205 are nonempty, 71 agree within 1%, and 51 of those miss the 10% lapse test. Of 154 prior false agreements, 57 agree and 40 remain wrong. With 32,768 independent resets per gap, direction and site, the probability of even one transition in each aperture, direction and gap averages at most 1.87×10⁻¹⁰. This multiplies one minus the product of silence probabilities for each required combination. At the far center, gap 1.99, just one upward event with 90% probability requires 20,860,148,115 preparations. Inverse temperature, time and distance remain compatible with a supplied metric.

Run `bash replay.sh` with the parent dependencies. The archived scores retain all blanks, the numerical controls and the follow-up certificates.
