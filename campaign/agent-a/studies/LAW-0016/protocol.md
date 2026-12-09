# LAW-0016 · Monitoring one unstable clock changes the other clock's reading

**Registered intervention.** Initially B carries one excitation and A carries none. Both systems and a shared local coupler are co-moving. Each has its own decay channel and its own commissioned population clock. Monitor only A's occupation, leaving the result unread, at three independently calibrated dephasing strengths. At detuning 4 exchange-rate units the forecast for B's remaining excitation first falls and then rises as the monitor is strengthened. At resonance the same increase in monitoring gives a monotone rise. The held test includes a reversal of the energy detuning and a gate-speed change.

T523 and T556 already showed that a physical unread mark can change a later clock. T536 transferred a finite photon reservoir to a second absorber. T525 assumed co-moving passive clocks and T553 used a common release distribution. LAW-0012 used passive registers and dimensionless event races. LAW-0013 used a load-energy intervention. Here the discriminator is **a resolved turnover in a different material clock induced by continuously monitoring A, conditional on detuning**, with a separate energy-coherence observation and a gate test of an exact classical single-setting equivalence. This is a finite model of dephasing-enhanced/inhibited transfer, a known physical mechanism in broader contexts. It does not measure natural radioactive decay. [B199](https://github.com/prabhatg/no-time-physics/blob/7fb59fb1e041351442940e4f504416d02d0e89bd/docs/B199.md) · [B204](https://github.com/prabhatg/no-time-physics/blob/7fb59fb1e041351442940e4f504416d02d0e89bd/docs/B204.md) · [B212](https://github.com/prabhatg/no-time-physics/blob/7fb59fb1e041351442940e4f504416d02d0e89bd/docs/B212.md) · [Kofman and Kurizki, Nature (2000)](https://doi.org/10.1038/35014537)

## Independent commissioning, finite source and gate

In the excited basis A,B use H/ℏ=[[Ω+Δ,g],[g,Ω]], with two distinct zero-energy absorbing records for escape from A and B. The excitation-conserving local transfer strength g=1 sets a design frequency. Ω=20, Δ=0 or ±4, spontaneous rates κA=1, κB=.2, and the independent reunion gate has rate s=.3. A switch can multiply s by ten. An ideal nonselective energy monitor on A damps the off-diagonal coherence at rate γ without directly changing either population. Equivalently, random A phase flips at rate γ/2 realize this particular unread channel. A Markovian common proper-time parameter and a time-independent Lindblad evolution are **supplied**. The gate marks reunion by reading whichever record holds the excitation. All devices are co-located in one local frame and no trajectory or spatial measurement is inferred.

Commission seven independent pilot cohorts with 4,000,000 issues each, seed 160817. Isolated A, B and the separate gate report survival over one reference-clock unit to identify their three rates. An interaction-only resonant exchange pilot measures sin²(0.4g); opposite-quadrature spectroscopy measures [1+sin(0.2Δ)]/2 at positive detuning. The phases are independently locked and the inverse branches known. Isolated A Ramsey contrast on .25 and .025 reference-unit exposures measures exp[−(γ+κA/2)t] for the middle and strong monitor. The switch-off gives γ=0, and a gate-speed factor of ten, exact detuning sign reversal, Ω and the monitor-on-B crosstalk null are apparatus calibrations. Both solo population laws are invariant under this monitor, which commutes with their isolated energy. Reference exposure calibration and energy units ℏ times the angular-frequency standard are supplied. No absolute time, ℏ, c or G is inferred. The finite simulated counts precede the scored cases in calibration.json. Their uncertainty is shared across settings according to the Jacobian and covariance in forecasts.json.

## Predictor and competing rules

With D=s+(κA+κB)/2+γ, integrating the coherence equation up to the independent exponential gate produces a population-exchange coefficient r=2g²D/(D²+Δ²). Let Z=(s+κA)(s+κB)+r(2s+κA+κB), IA=r/Z, IB=(s+κA+r)/Z and IX=−gΔ(IB−IA)/(D²+Δ²). The four registered probabilities on the issued denominator are sIA, sIB, κAIA, κBIB. One of these four mutually exclusive fates always contains the initial excitation. Survival means occupancy of B at reunion, allowing temporary transfer and return; it is not a continuous no-jump history of the original B occupant.

| Setting | Calibrated B occupancy | Signed monitor work, ℏ·frequency units |
|---|---:|---:|
| Detuned, monitor off / medium / strong | .501039 / .422956 / .548941 | 0 / +.914826 / +.332929 |
| Resonant, monitor off / medium / strong | .227387 / .348730 / .548512 | 0 / 0 / 0 |
| Reverse detuning, medium | .422956 | −.914826 |
| Disconnect A, medium | .600009 | 0 |
| Gate ten times faster, detuned, monitor off | .873716 | 0 |

A monitoring-blind rule uses γ=0 for all held settings after calibrating each detuning in the sham apparatus. A monotone response law also fails if B's middle occupancy lies more than twice the registered fate tolerance below *both* flanks. A stronger classical symmetric hopping rule with exchange coefficient r calibrated separately at each detuning and γ, but with the same fixed base gate, gives exactly the same four fate probabilities at that gate. It is given this calibration explicitly, including at the disconnected control. Freeze its coefficient when the gate is made ten times faster. It then predicts .907964 B occupancy versus .873716. An unrestricted gate-specific rate or a classical memory kernel can mimic this finite set. The study does not prove that an observed turnover uniquely requires quantum mechanics.

## Energy readout and conservation

For the inclusive final Hamiltonian, signed mean work from the monitor into the two clocks is W=−2γg IX. The outgoing channel energy terms are QA=κA[(Ω+Δ)IA+gIX], QB=κB[ΩIB+gIX]. The energy still stored at the gate is s[(Ω+Δ)IA+ΩIB+2gIX]; it must add with QA and QB to initial Ω plus W. The photon counters measure numbers. Equating a number of emissions to a fixed bare gap without the coherence term would omit interaction energy. These inclusive channel fluxes follow from the stipulated local dissipators, whose microscopic power supply and physical reservoir bandwidth have not been independently measured.

On a separate cohort measure the excitation in the ±x basis or obtain no excitation. The observed probability difference estimates 2s IX, giving an independent finite simulation readout of W after using the calibrated conversion −γg/s. This is an inference from coherence, not direct calorimetry. Detuning reversal changes W's sign while preserving fate probabilities. The project's physical follow-up should measure the work of the external monitor and both escape channels independently, including the monitor's preparation/reset expenditure.

## Frozen acquisition and failure criterion

The evaluator constructs the full four-state Lindblad generator from the Hamiltonian, two jump operators and an unread phase-kick instrument, then integrates over the gate analytically with a matrix resolvent. It never calls the predictor or uses the reduced exchange coefficient. Draw 300,000 multinomial fate records and 16,000,000 independently prepared tomography issues per case, seed 160822. Preserve every issue, both absorbing channels and the ±/empty readout. Missing returns invalidate the ideal comparison and must be reported. The frozen tolerances are .004 on every per-issue fate, .015 energy units on signed inferred work (.12 at the strong monitor where coherence-to-work conversion amplifies noise), and 1e−10 on nominal cross-implementation fate/energy errors. Mark each mechanism and every survival setting. Preserve failed and inconclusive outcomes. Shared calibration and multinomial shot contributions to forecast covariance are provided. A comparison of inferred work shares its conversion calibration with the forecast; the quoted absolute tolerance is not a calibrated frequentist p-value.

```sh
python commission.py --out calibration.json
OPENBLAS_NUM_THREADS=1 python predict.py --out forecasts.json
OPENBLAS_NUM_THREADS=1 python apparatus.py --out raw.json
OPENBLAS_NUM_THREADS=1 python score.py --raw raw.json --out scores.json
```
