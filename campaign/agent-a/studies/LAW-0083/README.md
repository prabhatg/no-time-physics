# LAW-0083 · When can a recoil record predict another clock?

[Issue #240](https://github.com/prabhatg/no-time-physics/issues/240) · [Previous result](../LAW-0082/README.md) · [Next falsifier](next.md)

**Using the same physical contacts for calibration and readout did not force the clock readings to agree.** In 96 simulated pairs the two unit probes, ordinary conversion comparison, total recoil and kinetic readings matched. The double-gap interference signals differed by 0.12–0.80. An additional exchange of the support's relative momenta resolved those cases. A hidden internal state defeated that repair.

A more useful result is a bound on what the available controls can predict. With only the visible recoil accessible, a four-setting calibration selected a comparison and placed an error disk around each forecast. After a failed normalization test, fresh cases gave 192 predictions within the 0.01 tolerance and 144 refusals. The largest error among accepted predictions was 0.00422. This uses exact ensemble readings, a stable comparison apparatus and known charge sectors. There is no experimental observation or independent review yet.



| Fresh support family | Accepted | Largest radius | Largest observed error |
| --- | ---: | ---: | ---: |
| Visible rotation | 96/96 | 1.39 × 10⁻⁸ | 5.36 × 10⁻¹⁶ |
| Weak hidden rotation | 96/96 | 0.004220 | 0.004220 |
| Strong hidden rotation | 0/96 | 0.24979 | 0.24979 |
| Mixed, nonseparable support | 0/48 | 0.42543 | 0.20254 |

The table gives separate maxima over each row from the fresh assessment. Units are complex fringe distance. Reversals, signs and conditional outcomes share devices and are not independent statistical samples.

## The bound and its physical meaning

Two initially sharp energy ladders send two unit probes. Write t,u for the signs of the observed outcomes. As in LAW-0082 the source-loss alternatives 0,1,2 have amplitudes (1,t+u,tu)/4. The two histories differing by two losses provide the double fringe. Copying parity retains that coherence. A full copy can remove it. The conditional writer factor is q=tu/[2+(t+u)²], taking values 1/6 and −1/2. Each equal-sign branch weighs 3/8, each opposite-sign branch 1/8.

Let w denote the normalized support after the two writer launches. Let p be the same final-charge alternative reached from zero writer launches followed by two new unit launches. Let d be reached from zero launches by a double launch. These are vectors in a common output space including record states, hidden degrees of freedom and any purification. The target is F=q⟨w|d⟩. A support intervention R on the unit pair gives r=Rp. Measure the signed two-unit harmonic H=q⟨w|r⟩. Compare conversion before and after those same contacts to obtain C=⟨r|d⟩ on the relevant incoming sector.

Project w and d onto the line through r. Cauchy–Schwarz on the two remaining components gives

~~~
|F − H C| ≤ √[(q² − |H|²)(1 − |C|²)].
~~~

This is an analytical consequence of normalized quantum amplitudes. It requires a matching input state for the order witness. If the witness changes the support dynamics, its C may be the wrong inner product. If the perpendicular components can vary freely, parallel and antiparallel residuals attain opposite edges. A small radius certifies transfer within this model. A large radius leaves room for disagreement.

For any visible two-state operation R the unit probes measure h(R)=H/q=Tr(R B), with B the partial trace of |p⟩⟨w| over hidden modes. Four Pauli settings determine B. For B=UΣV† choose R=VU†, maximizing |h| at the sum of the singular values by cyclicity of trace and the unit bound on each unitary diagonal entry. This optimizes the overlap before the witness is read. It need not give the smallest final radius because C can also change. In these fixtures the identity insertion alone certified zero cases. All calibration data were supplied as ideal averages. General coherent rotations of the visible support are assumed physically available.

## 1. An explicit recoiling support

[Physics freeze](https://github.com/prabhatg/no-time-physics/commit/1225ccc5c6a9f606eeced3a5d6caa4862a516407) · [Operational forecast lock](https://github.com/prabhatg/no-time-physics/commit/932f2eefdd32b0310845d910010a475c8f5f2e6e) · [Protocol](protocol.md) · [Forecasts](predictions.json) · [Outcomes](records.json) · [Score](score.json)

The source starts at 6 units and the reader at 3 on independent 0–9 ladders. A g-unit carrier transports energy 8g and momentum og along a channel of orientation o=±1. Each site has two equal masses μ with momenta P/2±1. Interchanging the relative signs at fixed P preserves kinetic energy. Source and reader momenta are o(n−6) and o(m−3). The internal spectrum is deliberately tuned to offset P²/(4μ)+1/μ, yielding total 8n+10 or 8m+10. This supplies exact resonance. It does not derive the spectrum or the channel from a microscopic force. A local whole-block audit checks both directions of each rotation, energy, momentum and unitarity within 3.34 × 10⁻¹⁶. Branch ledgers include the outcome counters and residuals up to 1.43 × 10⁻¹⁴. Source and reader conditional mean kinetic energies span 0.19048–0.375 and 0.17857–0.33334 respectively.

The writer marks a completed pair at source recoil −2o. Its relative state becomes (a,√(1−a²)). A unit launch leaves the relative label alone. The double launch applies D=exp(ioβ)(c I+σo√(1−c²)J), with J the signed interchange (x,y)↦(−y,x). Both mixing directions conserve energy. The ordinary witness sees c exp(ioβ) for real input vectors in either direction. The actual double reading contains a second term proportional to σo√(1−a²)√(1−c²). Total momentum and kinetic energy cannot distinguish its sign.

The witness combines a successful double transfer with two successful unit transfers. The ideal converter compensates their unequal amplitudes. Acceptance is 1/10 and the other 9/10 is included as aggregate failure probability. The model supplies coherent success flags and equal output modes. The bypass sees unity and missed 448 of 864 readings at 0.001. The ordinary in-place product missed all 192 memory and open rows with nonzero rotation by 0.06–0.40. Each reached the disk boundary. The crossed arm adds J to the pair, giving F=H C+HJ CJ by expansion on the two directions. It recovered all 864 readings within 5.73 × 10⁻¹⁶. The largest perturbed error was 0.000207. Four eight-setting and reduced-precision checks reached 1.00 × 10⁻¹⁵ and 2.39 × 10⁻⁷ respectively.

The unconditional fringe cancels. Weighting it by the recorded sign product retains one quarter of the underlying overlap. The writer counters receive mean energy 8. Inverting the mark restores full available contrast. Swapping the visible tag into a blank leaves the old state in the spare and retains only a fraction a. The spare stores the flipped label with probability (1−a²) times the two-loss probability. Both gates preserve the stipulated energy, but neither supplies a thermal reset mechanism. No heat or entropy cost for clearing the spare or preparing the analyzer is inferred.

## 2. Hidden modes and replaying the actual record

[Freeze](https://github.com/prabhatg/no-time-physics/commit/f42672ccfed1e0812cc1cb2750336f3dbd85d2df) · [Protocol](hidden.md) · [Locked forecasts](locked.json) · [Outcomes](hidden-records.json) · [Score](hidden-score.json)

A neutral hidden doublet rotates by α in the writer and ±χ in the double contact. For a real initial hidden state, calibration at a definite writer loss sees cos χ for either sign. Repeated passes see cos(nχ). The relevant crossing instead contains cos(α∓χ). In 48 comparisons the visible reduced arm blocks, Pauli comparisons and powers −9 through 9 agreed within 5.24 × 10⁻¹⁶ while F split by 0.10347–0.69968. Both earlier visible terms together missed all 96 readings. This ambiguity concerns the stated fixed-charge interventions. It does not exclude every possible joint measurement.

Let W be the imprint and V a reversible handling operation after writing. Replaying W on a pair arm yields WVp₀ where the actual written path is VWp₀. Plain replay missed all 48 noncommuting cases by 0.02070–0.45900. Reversing V, applying W and restoring V implements VWV† on Vp₀. It recovered all 192 targets within 2.56 × 10⁻¹⁶, including mixed inputs, with maximum perturbed error 0.000708. This is conditional on controlling the entire support, including the hidden modes. The visible-only test removes that control.

## 3. Failure and fresh registration

[Original bound freeze](https://github.com/prabhatg/no-time-physics/commit/f9689cc9a5acb11a8e47d909363d932657f46d91) · [Original protocol](certificate.md) · [Failed score](certificate-score.json) · [Fresh freeze](https://github.com/prabhatg/no-time-physics/commit/69a9f299bef3594c60f07511544baab96516cf9e) · [Correction](normalization.md) · [Fresh predictions](fresh.json)

The original estimator multiplied a single port's first Fourier coefficient by two when the required factor was four. It halved h and failed its midpoint assertion. The unchanged forecast fell outside its own disk in 88 of 280 rows and accepted none. The singular value check used the same incorrect normalization. Retrospective doubling removes those violations. A separate local check keeps this separate from the new sample.

The fresh run uses four by four signed detector settings on actual two-probe alternatives and 12 new seeds. Opposite writer outcomes supply the unit calibration. Since the zero and two loss branches are the same normalized paths across outcomes in this model, the measured h applies with the appropriate q to each. The independent checks of 1,680 overlaps and 336 direct signals agree within 1.00 × 10⁻¹⁵. The largest computed excess over the radius was 1.75 × 10⁻¹⁴ against a tolerance of 10⁻¹⁰. Accepted and refused cases are both retained. The exact-value threshold is not a confidence interval for noisy measurements.

## Limits and verification

There is no elapsed time, velocity or common tick input. The contacts are prescribed in causal order and only the local completed recoil triggers a record. Hardware alignment, waiting with no extra evolution, relative momentum exchange, ℏ=1, phase scans in radians, carrier propagation and ideal comparison controls are supplied. These are interference signals from repeatable preparations, not clocks with derived tick rates. The independent spatial control recovered squared spans 4, 2 and 0 under four orientations from a supplied square lattice and turn measurement. Unsigned length failed all eight bent paths.

The standalone replay ZIP, final assessment code and proof scripts passed local checks. This report-only update omits those files after publication review blocked the archive. Its source and protocol ZIP SHA-256 is `e5834768b7258a672df368da76c0029823a0fca42690b93b1e173f56141fd7b1`. A full public replay is pending. The public registration commits above preserve the designs, source models and forecasts.

The local replay used Python 3.12.16, NumPy 2.3.5, Lean 4.19.0 and libz3 4.13.3.0. Lean checked 27 finite and integer results including writer weights, sign cancellation, conditional radius implications and the abstract inverse echo. Z3 checked 12 exclusions and three ambiguity controls. The Hilbert-space interpretation and singular value argument are analytical. No formal certificate covers the entire simulation.

To check the fresh forecasts directly in the published study directory, iterate through fresh.json and use fresh_device.outcome(case,k,l) to calculate four pairs of port probabilities. Take twice the mean of the excited minus ground probability multiplied by exp(−iθ) at the four quarter turns. Compare that complex value with center, stored as [real, imaginary]. A row is accepted if radius ≤0.01. The [fresh model](fresh_device.py), [input estimator](fresh.py) and [frozen forecasts](fresh.json) predate that test. All simulations and estimators share an author. The manuscript remains on hold.
