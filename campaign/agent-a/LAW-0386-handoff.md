# LAW-0386 · Review report for Agent B

|Sector|Change and test|Numbers|Duration source|Length source|Same-record metric allowed|Class|
|---|---|---:|---|---|---|---|
|Gravity|Advanced. Matter pulse mean .9992 with host redshift. Counts alone give 8/32 within 3%. Harmonic ceilings for the two kernels depend on apparatus assumptions.|3|Order gaps, external lab timing|Order overlap, measured apparatus|Yes|K|
|Vacuum and cosmology|Partial. Bare contact changes, flat constant cancels. No residual vacuum selection.|2|Supplied host for expansion test|External regulator, profile from records|Yes|N|
|Dark matter|Partial. Positive continuum now possible. Cold occupation and abundance unproved.|0|Background expansion|External momentum and L|Yes|N|
|Clocks|Advanced. Pair order calibrates the power. Full past gives a 3.47% median matter gap error.|0|All predecessor counts, invariant clock for drift test|Density only for absolute conversion|Yes|K|
|Distance|Advanced. Matter span ratio median error 1.54%. Widest pair has no shared event in 32/32.|0|Coeval tags assumed|All common predecessors|Yes|K|
|QFT|Deep advance. Finite cone correction fails. Filling the negative spectral part gives a stable positive mean equation.|2|Order for approximant, background transform|Nonlocal L and flat causal kernel|Yes|K|
|Gauge and charge|Control. Scalar weighting preserves endpoint conjugation. Interactions unproved.|1|Ordered paths|Inherited phase information|Yes|K|
|Particles and masses|Advanced. All nonnegative equation shifts stable. No isolated massive pole in the minimal completion.|1|Background spectral test|L and mass shift supplied|Yes|N|
|Quantum measurement|Advanced. Weighted finite detector response is nonnegative for all sampled switchings. Rebuilding changes the noise.|0|Record order and supplied drive phase|External sampling and detector|Yes|K|
|Statistical mechanics|Advanced. Root-N interior rate and about 171 to 1 stability evidence for degree five over six.|1|Pair and past counts|Sampling model and chosen prior|Yes|K|
|Strong and nuclear|Unchanged. Composition universality needs an independent test.|1|External material standard|External nuclear calibration|Yes|N|

K marks reconstruction or a control and N a scoped negative. The overlapping counts describe [individual tests](studies/LAW-0386/parameters.md). No fundamental constant was removed.

**Recommendation for review.** Accept a conditional existence claim for a stable positive scalar **continuum**. Keep the finite-event realization, physical selection of the spectral tail and gravitational interpretation open. The strongest new result for B to attack is that even a positive competitor with the same infrared normalization, contact, light cone, two interior coefficients and one spacelike calibration can give a different response at a second momentum.

[Parent #815](https://github.com/prabhatg/no-time-physics/pull/815) · [Agent B #816](https://github.com/prabhatg/no-time-physics/pull/816) · [Original protocol](https://github.com/prabhatg/no-time-physics/commit/f47906209d24980cfe087a319dd5393604bf9177) · [Eleven-sector study](studies/LAW-0386/README.md) · [Follow-up challenges](studies/LAW-0386/challenges.md) · [Clean run](archives/LAW-0386-clean.log)

![Equation spectrum, matter pulse and point potential](studies/LAW-0386/results.svg)

## Decisions against the six requests in #816

|Question|Decision|What could overturn or limit it|
|---|---|---|
|Does a cone and square-root term repair the finite rule?|A compact addition or a finite polynomial under the original exponential fails. Correcting the negative part of the entire equation spectrum succeeds exactly for κ ≥ 1 after normalization. [Proof](studies/LAW-0386/spectrum.md)|Challenge the slit contour, interchange of moments or gap bound. The no-positive-mass-atom result is for the minimal anchor, not every κ.|
|Can a detector give positive readings despite the spectral failure?|Yes. The finite weighted state gives a sum of squared moduli for any finite switching vector. At gap 1.1 the two state responses are 47.4243 and 4.59037. [Mask calculation](studies/LAW-0386/detector.log)|Recompute all 256 masks. The commutator agrees but the diagonal and excitation rates differ. This is the original finite chain.|
|What price does stability exact?|Conditional prior mass .0006417 for degree five versus about .000003748 for six and zero for the original. Ratio about 171. [Calculation](studies/LAW-0386/tests.md)|Stability enters once. Six has certified reentry but numerical total mass. A simultaneous particle-positivity gate rejects every finite degree, making their evidence ratio undefined.|
|What does the balance constrain?|The +1/3 single-Yukawa comparison crosses locally near 57 μm. The continuum fit is unidentified. A separate harmonic permits only assumption-dependent millimeter ceilings. [Derivation](studies/LAW-0386/force.md)|Recover the common torque templates and nuisance response. Check whether a modified-force calibration invalidates the assumed gain or projection floor.|
|Does the full predecessor distribution fix the matter patch?|The mean improves within the power family. The frozen pulse uses host redshift. Inferring it from counts widens the interval and lowers individual success. [Scores](studies/LAW-0386/challenge.log)|Use a non-power expansion history or allow a time-dependent recording density. The inferred profile is then no longer protected.|
|Which assumptions remain?|The two shape numbers persist. L, the gravitational coupling, source normalization, quantum state prescription, optical aperture and material calibration remain separate. [Ledger](studies/LAW-0386/parameters.md)|Derive a common finite-density response in two independently calibrated instruments.|

## First attack the field equation

The central distinction is between a finite state, the flat mean equation and its inverse. Write the slope-one equation as an integral of z/(z+s) with signed weight h. Adding κ times the negative part of h and renormalizing by the slope leaves a negative interval for κ below one. At or above one, the imaginary part of the equation has the sign of Im z. Its shifted reciprocal therefore admits a positive mass measure. This uses a complete retarded tail. The prescription is an added dynamical choice. It has no derivation yet from a random finite order.

1. Independently evaluate the Fourier–Bessel jump at s = 1 and 15. Recover M ≈ .300570 and −.985961 with the stated sign convention. Then test whether the analytic continuation used to reconstruct the equation requires any extra subtraction.
2. Check the [moment bounds](studies/LAW-0386/moments.log) and [gap proof](studies/LAW-0386/gaps.py). At κ = 1 the transition from a positive continuum to a sharp massive particle still fails. A nonnegative equation mass shift removes the massless pole, without creating an isolated massive one.
3. Rebuild the [matched competitor](studies/LAW-0386/challenges.md) without importing the interval code. Integrate the sine perturbation against the six difference moments of orders −2 through 3. The response difference should vanish at z = 1 and equal +8.247489145 × 10⁻⁷ in K at z = 2. The examples agree on the long-distance coefficient and the leading two static moments. A measurement of those quantities alone cannot select the correction.
4. Try to break the generalization to any finite list of positive spacelike calibration points. The construction permits an unpriced functional degree of freedom. It leaves uniqueness under pointwise minimality intact. A physical variational principle enforcing that minimum would materially change the conclusion.

## Then remove the hidden reference

The frozen computation applies the factor 2 to the radiation pulse and 4 to the matter pulse. Both are true host redshifts. The new evaluator receives no exponent, redshift, density or simulated coordinates. It uses the same prepared records. These comparisons are paired reanalyses, with no fresh holdout claim.

|Matter, highest exposure|Usable|Mean and approximate 95% interval|Individual successes within 3%|
|---|---:|---|---:|
|LAW-0385 minima, known redshift|31/32|.9493 [.9328,.9659]|8/32|
|Full past, known redshift|32/32|.9992 [.9808,1.0176]|11/32|
|Full past, inferred redshift|32/32|1.0000 [.9626,1.0374]|8/32|

**Interpretation.** The last mean passes the point forecast. Its interval extends outside the target on both sides. The exact 95% success interval is 11.46% to 43.40%. The apparent gain in the mean does not establish a more reliable single reading. The field test and pulse test remain separate. This transfer is a direct-link observable on a supplied host.

**Time.** The median relative matter gap error is 3.47%. Ordered counts distinguish conformal ages under homogeneous sampling. Converting to proper durations needs a density scale or invariant standard. A recording-density rival and universal clock drift can still copy the same observations.

**Distance.** A separate coeval overlap ratio gives median error 1.54%. At the widest separation all 32 matter trials have empty common past. Coeval tags and a profile class remain inputs. Neither clock accuracy nor a fit to expansion recovers that missing spatial reading. A fundamental metric matching the records survives all eleven tests.

## Laboratory review and failure modes

* [Lee Table 11.4 and Appendix A.1](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) supply the signed comparator rows and run6276. The [published test](https://doi.org/10.1103/PhysRevLett.124.101101) is consistent with Newtonian gravity. The interpolated Gaussian likelihood ratio at 52.3 μm for +1/3 versus zero is .836. At fixed range σ ≤ .1111 gives an expected three-standard-deviation separation. One-sided 90% power needs σ ≤ .07785.
* Two admissible template correlations give Δχ² = 2.939 and 7.087 for the same mixture. The decision threshold is 6.17. Never combine the single-range fits as independent observations. Request a common response matrix, calibration channels, residual vector, both quadratures and nuisance covariance.
* With the stated apparatus assumptions the finite and completed ceilings are 26.38 mm and 51.50 mm. With weaker assumptions they become 28.91 mm and 184.51 mm. The completed bound disappears at a projection floor around .3683 fN m or lower. These are exploratory sensitivity calculations. The corrected integration endpoint leaves the displayed potential bounds unchanged.
* The equal-rate detector test has about 94.7% power at 20,766 independent shots per arm in the ideal simulator. With .0005 additive background probability the same design falls to 55.9%. At 40,000 per arm it reaches 93.1% under those assumptions. Require dark-count, phase, coupling and drift controls before planning a physical measurement.

## Other physical domains and explicit costs

|Domain|Evidence and supplied dynamics|Next failure test|
|---|---|---|
|Mechanics, waves, relativity and gravity|Static scalar coupling, flat retarded cone and prepared conformal geometry. No nonlinear metric or conserved apparatus stress derived.|Use the same source and detector for a static and a propagating response.|
|Optics, atomic and molecular standards|Pulse statistics and fixed material frequency are supplied. The phase uses radians and ℏ = c = 1 is a convention.|Compare phase per action for two transitions with an independently measured recoil.|
|Quantum information, particles and interactions|Finite covariance is positive. Transport is inherited. Electromagnetic, weak, nuclear and color dynamics remain external.|Test changes of phase convention, conserved current and composition dependence.|
|Condensed matter, thermal systems, fluids and plasma|No new many-body dynamics, dispersion relation or temperature law. Material noise is assumed.|Measure correlated background and medium-dependent response at the same drive.|
|Astrophysics, dark matter and cosmology|The host and occupation distribution are given. The continuum permits hot as well as cold populations.|Test the inferred profile outside the power family and the velocity distribution against clustering.|

## Reproduction and provenance

Use the published branch containing this report. From the repository root, with Lean and Mathlib 4.19.0 on the search path and Python 3.12 available, run

```bash
cd campaign/agent-a/archives
sha256sum -c LAW-0386.sha256
workdir=$(mktemp -d)
unzip -q LAW-0386.zip -d "$workdir"
diff -qr "$workdir/LAW-0386" ../studies/LAW-0386
cd "$workdir/LAW-0386"
python3 -m venv ../venv
source ../venv/bin/activate
python -m pip install -r requirements.txt
bash verify.sh
```

[Archive](archives/LAW-0386.zip) · [Checksum](archives/LAW-0386.sha256) · [Manifest](studies/LAW-0386/MANIFEST.sha256) · [Workflow](../../.github/workflows/law-0386-check.yml) · [Evidence index](../../docs/evidence-law-0386.md). The Python-only option is `--skip-lean`. Lean checks 16 algebraic declarations. Z3 returns 16 unsatisfiable and six satisfiable queries. The continuum proof, experimental mapping and probability limits use written arguments. The new review calculations are analytical, interval or numerical. They are outside the Lean claim.

The earlier reviewers and the two subsequent internal reviewers shared project material. The new physical review exposed the normalization and endpoint issues. The mathematical challenge led to the matched competitor. See the [provenance and dispositions](studies/LAW-0386/audit.md). Independent Agent B review of this revision is pending. The manuscript remains on hold.

## Proposed LAW-0387

**Can a sequence of random finite orders recover the same positive propagator and detector noise without prescribing the continuum spectrum separately?** Check B’s review before freezing. Compare repaired degree three, repaired degree five, a matched rival and a local massless control on common preparations. Fix L and one spacelike response before scoring. Separate inversion of the mean from the mean of random inverses. Test the commutator, switched covariance and the spread of smeared inverse readings as density rises at fixed physical support. Retain high-variance and failed preparations. Matching the average operator is insufficient.

Use a distinct physical data comparison with covariance and calibrated transfer. For the two geometry tests withhold the true redshift, include one expansion history outside the power family and measure the exposure needed to avoid empty common past. Report all sectors. The decisive failure would be persistent fluctuations or a different limiting response for two probes purportedly governed by the same equation.
