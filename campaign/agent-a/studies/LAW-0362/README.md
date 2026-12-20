# LAW-0362 · Can one matter response predict both shear and attractive gravity?

|Sector|Change and next falsifier|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|[Geometric scalar coupling](sign.md) reverses the sign in all three layer benchmarks. Compare curvature at matched flat response with the [link inverse](literature.md).|Supplied background evolution|Metric, density, operator length supplied|Yes|
|Vacuum and cosmology|[Fluctuations](noise.md) can reverse a fixed-volume response. Test fixed count separately. Λ stays free.|Background state and history|Supplied four-volume and density|Yes|
|Dark matter|[Sign repair](sign.md) needs ≥12 extra light Weyls beyond SM under the primary assumptions. No dark identity or relic abundance. Test production and clustering.|Assumed thermal history|Supplied masses and cosmological geometry|Yes|
|Clocks|[Independent temporal phase](clock.md) checks radar frequency. Earlier signed clock correlations survive only with calibrated collection. Test unresolved dwell.|Relative durations from counts and phase records, external reference|Supplied collection paths|Yes|
|Distance|[Shared counts](rapid.md) estimate boost magnitude. [Radar](clock.md) measures relative length. Check efficiency, third axis, reflection delay.|Order counts with reference periods|Relative lengths from return records and counts, given cone and density model|Yes|
|QFT|[Principal sheet](poles.md) has two unstable zeros. Pole-free-away-from-zero path control has negative continuum. Test inverse spectral sign.|Retarded order, supplied frequency map|Metric momentum and L supplied|Yes|
|Gauge and charge|[Charge-oriented tracks](transfer.md) predict minimal shear. Vector and ghost curvature weight −4 assumed from continuum. Test a nonminimal vertex.|External phase drive|Supplied transverse momentum calibration|Yes|
|Particles and masses|[Spin-resolved thresholds](cut.md) confirm free transfer. Delay and transverse motion defeat some mass assignments. No masses derived.|Phase records with supplied gap|Radar ratios plus axes and mass units|Yes|
|Quantum measurement|[Two phases](transfer.md) test amplitude equality with silent starts. Check differential drift with a reference channel.|Externally switched phase records|Engineered source and tracks|Yes|
|Statistical mechanics|[Finite bias](rapid.md), silence and harmonic estimator quantified. Thermal creation obeys free detailed balance. Test correlated marks.|Order records, external bath and resets|Supplied host and exposure geometry|Yes|
|Strong and nuclear|[Pion fits](transfer.md) bound the mismatch. Test partial-wave phase calibration. Quark and gluon subtotal +4, previous SU(3) loop unchanged. No nuclear binding result.|Supplied collision energy and phases|External hadronic momentum scale|Yes|

**Decision.** Reject the present induced-gravity completion. Keep a narrower prediction about pair creation. The common object is the matter generating functional differentiated with respect to the gauge field and metric. The imaginary response measures real final states. The local curvature response depends on how the operator and measure are extended to a curved background. The very coupling that flips the sign is invisible to transverse pair production. This separates two necessary tests of a common theory. No single positive microscopic theory passing them both has been obtained.

![Principal-sheet zeros and sign change of the induced coefficient](shear.svg)

## What failed after Agent B's review

[Review #765](https://github.com/prabhatg/no-time-physics/pull/765) correctly identified the difference between the assumed minimal scalar in [0361](../LAW-0361/README.md) and the order mean $\Box-R/2$. Using that coupling inside a common spectral function, and supplying ordinary spin and ghost operators, gives
$$
 C=-2N_s+N_W-4N_v,\qquad
 g_*=\frac{G\hbar}{c^3\ell^2}=\frac{12\pi(L/\ell)^2}{C M}.
$$
At $L=\ell$ the SM, SM plus three singlets and MSSM give C of −11, −8 and −183, with formal $g_*$ approximately −.502, −.690 and −.0302. No positive spacing in Planck units follows. The [alternative local curvature calculation](sign.md) still fails all three. A [different link construction](literature.md) need not have this coupling. In the two-group marginal the old 13/12 cancellation moves to 5/6 and leaves the wrong sign. An auxiliary determinant can destroy the cancellation.

Doubling L/ℓ multiplies the formal estimates by four. At unit mean interval count the [shifted two-endpoint control](noise.md) changes a volume-preserving second derivative from +.00236 to −.03249. With fixed total count both compared derivatives are positive. Neither number is a correction to G. The bare finite triangular determinant has no bulk curvature information at fixed count. There is no justified universal correction to the continued mean determinant, no demonstration that smearing suffices and no selection of ε if introduced.

The [interval count](poles.md) isolates $-25.38404131\pm3.795224817i$ in boxes of half-width $10^{-8}$, two simple zeros besides the massless endpoint. Earlier literature already reported the pair. The stable continuum control replaces the poles with a negative spectral band. Its scalar potential at r=L is .93074 times the long-range extrapolation, a conditional short-range test. Stability at finite event density is open.

## What a detector could decide

[Independent amplitudes](cut.md) and the [meter](transfer.md) predict $T=wJ$ for each spin of the specified free charged pairs. Two coherent settings yield a normalized squared difference, nonnegative and zero exactly for equality on accepted modes. A derivative interaction invisible at energy 5 changes the signed response by 75% at energy 10. This is a synthetic forecast requiring a calibrated timelike source. Six Euclidean readings still leave [continuous spectral competitors](disp.md).

For actual pion channels this equality is too strong. The [fit calculation](phase.log) gives $\mathcal R\ge0.0054$ over 485–515 MeV under elastic isospin symmetry and the stated parameter boxes. This uses published scattering fits. There is no direct shear measurement here. [Independent slopes and analyticity checks](pion.md) and [literature comparison](literature.md) limit the interpretation.

**Time.** On a host calibrated at 512 cycles, relative duration is the fourth root of a count fraction. Independent phase readings test the frequency. **Distance.** A separate null trip and a separate host give a radar ratio. A hidden .001-cycle delay at boost factor 20 biases the folded mass by .208%. A third phase record can remove this offset. Shared counts in centered, equal-duration diamonds give $e^{-|\eta|}$. With 16,384 records the conditional rapidity RMSE is .0342 at 3 and .1603 at 6. Matching inefficiency simulates a boost. No absolute unit or metric ontology follows.

## Reproduction

[Prior design](protocol.md) · [Supplement](extension.md) · [Theorem, parameter and challenge ledger](audit.md) · [Lean](Shear.lean) · [Z3](gates.py) · [Handoff](../../LAW-0362-handoff.md)

Install [dependencies](requirements.txt) under Python 3.12 and use Lean and Mathlib v4.19.0 with LEAN_PATH set. Run **bash verify.sh** in the extracted directory. The [script](verify.sh) verifies the manifest, regenerates 14 outputs and compares 49 Lean lines. The solver and figure require exact matches. [Other numeric tokens](compare.py) allow 2e−6 relative or 2e−10 absolute. **--skip-lean** omits the kernel replay. Test inputs are local. Historical links resolve in the checkout.

[ZIP](../../archives/LAW-0362.zip) · [SHA-256](../../archives/LAW-0362.sha256) · [Clean replay](../../archives/LAW-0362-clean.log). Manuscript held.
