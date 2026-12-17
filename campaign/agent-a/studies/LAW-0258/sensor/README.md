# Quantum imprecision, recoil and a buried isotope pair

[Plan](plan.md) · [Detector](sensor.py) · [Intervals](sensor.log) · [Lean](Sensor.lean) · [Proof log](Sensor.log)

At a fixed 5 meV, the [photon-tuned rival](../threshold/README.md) hides in Ti/Pt but has a central calcium log product of −.00614. An optimistic coherent sensor resolves this in roughly a day at 25% efficiency. **The specified thermal design fails the one-year target by a factor of about 272 in integration time.** This test concerns the 5 meV control. The [new pole forecast](../force/README.md) needs different ranges.

## Isoelectronic comparison

Hold a stationary screen with a common gold facing on each side of a suspended 20 μm tungsten witness. Translate 100 μm thick isotopically enriched ⁴⁰Ca and ⁴⁸Ca sources or matching blanks behind it, one side at a time. A design example is a 1 μm gold layer facing the witness, with the support and clearance included in the buried gaps 55,85,115 μm. The two isotopes have the same electron count. The design also keeps the facing itself unchanged. This adapts the common-layer idea of [Decca et al.](https://arxiv.org/abs/hep-ph/0502025) and [Chen et al.](https://arxiv.org/abs/1410.7267) to a different separation range. Common Casimir and patch forces cancel in a perfect on-minus-blank difference. Actual pressure on the screen, finite conductivity, thermal expansion, calcium encapsulation, correlated support motion, optical leakage and patch variability need independent monitoring.

Use the planar model in [force](../force/README.md), λ=39.465 μm. The blank removes the common screen and substrate contribution. Compare uniform calcium slabs of specified densities 1550 and 1860 kg/m³, to be measured separately. Reverse the sign convention on the opposite side so attractive responses are both positive. Each second difference dᵢ on one side equals the 55 μm extra acceleration times (1−exp(−30/λ))². Newtonian constant and linear components vanish. The density-normalized log product is

    J = ln[(d₄₀₊ d₄₀₋)/(d₄₈₊ d₄₈₋)] − 2 ln(ρ₄₀/ρ₄₈).

For a single pole, matched thicknesses and unchanged total spacing, J=2 ln(q₄₀/q₄₈). Rigid shifts of the witness between isotope runs cancel if constant across each scan. Additional poles and unmatched backgrounds spoil cancellation. The charges in the code enclose the printed measured-mass central values from [threshold](../threshold/charges.log) for the one-photon-coefficient fit, divided by qW. With W–W calibrated to 1/3 and zero shifts, d₄₀≈4.334×10⁻¹³ and d₄₈≈5.217×10⁻¹³ m/s². The metric case gives J=0 and so does the rival with both photon and electron coefficients adjusted. Testing Ti/Pt and Ca alone cannot identify the general charge law.

## Conditional noise floor

Consider a linear 100 mg oscillator with natural angular frequency Ω=2π rad/s and static gain x/a=Ω⁻². Use an ideal coherent phase measurement at 1064 nm with wave number k and detected fraction η after reflection. Over dwell τ the incident mean count is N=Φτ. With an external local oscillator the phase rms is 1/(2√(ηN)) and the reflected phase is 2kx. Independent photon-number fluctuations give force impulse rms 2ℏk√N. This is the conventional uncorrelated imprecision and backaction model, see [Clerk et al.](https://arxiv.org/abs/0810.4729). It assumes perfect reflection, collection loss after recoil, no technical noise, no squeezing and no correlations. Treat only the low-frequency band with unity DC gain, rejecting resonant motion. Subtract the mean optical pressure with a noiseless static bias. At 50 mW this requires cancelling about 3.3×10⁻¹⁰ N, much larger than the target. Its fluctuations and drifts outside the assumed noise model would demand a separate control.

    Var(a) τ = Ω⁴/(16k²ηΦ) + (2ℏk/M)² Φ + 2 k_B T Ω/(M Q).
    Φ_opt = M Ω²/(8 k² ℏ √η).
    C = min Var(a) τ = ℏΩ²/(M√η) + 2 k_B T Ω/(M Q).

The last term uses classical viscous fluctuation-dissipation noise with a two-sided white force correlation. Q is intrinsic. Low-frequency extraction assumes an ideal filter removing thermal ringing and preparation transients. Servo settling, resonant leakage, force-switching overhead and environmental noise are omitted. This is a design floor for a specified readout class.

For two sides, two isotopes, three positions and a separate blank at each, assume 24 equal independent dwells. The second difference variance is 12C/τ, including the blank. Linear propagation gives Var(J)=24 C (1/d₄₀²+1/d₄₈²)/τ. Solve for total duration 24τ at |J|/σ=3. No data likelihood.

| η | optical optimum | quantum alone | with 4 K, Q=10⁶ | yearly signal/noise with bath |
|---|---:|---:|---:|---:|
|1|25.05 mW|5.15×10⁴ s|272 years|.182|
|.25|50.11 mW|1.031×10⁵ s|272 years|.182|

One year would require Q≈2.73×10⁸ at 4 K and η=.25 even before systematic allowances. Exposure time grows as the inverse square of the small signal. At short exposure a negative noisy difference must be kept as a failed log read or analyzed in the raw channels. Postselecting positive samples would bias the contrast.

## Systematics and scale tests

Limit each contribution separately to one tenth of |J|. A change in sum of gaps must be below 24.2 nm and fractional error in the isotope density ratio below .000307. At minimum 40 mm source edge clearance the [finite Newtonian bound](../force/README.md) gives ≤8.01×10⁻¹⁸ m/s² per source-on setting and ≤.000296 linearized log error. The file also reports a stricter |J|/30 target. If all four amplitudes can shift adversarially, require ≤2.22×10⁻¹⁷ m/s² on each second difference or ≤5.54×10⁻¹⁸ on each on-minus-blank setting. Dividing the latter by the largest modeled load gives a fractional dwell-gain tolerance of about 6.94×10⁻⁸. This assumes common backgrounds are already removed. Full optical pressure drift would impose a much smaller tolerance.

Equal clock counts remove a common gain from J, while independent frequency changes can alter each integration. Equal spatial steps cause the range factor to cancel, while a total spacing change spoofs composition. Count ratios therefore survive common changes of clock and distance units separately. The actuator metric, optical wavelength, oscillator transfer, ℏ and thermal time scale remain supplied. A fundamental metric with the same statistics survives.

Run bash replay.sh or add --skip-lean. Eight Lean results verify conditional algebra. Three Z3 exclusions and two witnesses test reduced claims. Arb at 128 and 192 bits encloses printed-input calculations. No theorem here certifies optical or thermal performance.
