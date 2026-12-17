# What must improve in a 36 μm force scan?

**The gap measurements need to improve along with torque.** A five-fold improvement in gap metrology recovers a local torque precision target near six-fold in the constrained curvature scenario. Keeping the same gap errors while lowering torque noise by 5.55 times falls short. These estimates use a simplified reconstruction that fails to reproduce the published fit well enough to set a limit.

[Protocol](plan.md) · [Exploratory tests](extension.md) · [Independent integration](geometry.py) · [Checks](geometry.log) · [Profile](profile.py) · [Results](profile.log) · [Lean](Force.lean) · [Z3](checks.py)

## Data and model

I received the LAW-0243 challenge and prior scores. This physical audit uses the [same 95 measured triples](runs.csv) as [LAW-0238](../../LAW-0238/range/README.md), transcribed from [Lee's dissertation](https://digital.lib.washington.edu/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) Appendix A.1, including nine gaps below the journal abstract's 52 μm. The [journal article](https://arxiv.org/pdf/2002.11761#page=4), Fig. 4 and pp. 4–5, supplies calibration context. The published Newton fit has χ²=275.0. Its unit-strength boundary is 38.6 μm. These are the same experiment. No independent replication is implied.

In three spatial dimensions use the static weak-field limit of the single-metric model, isolated plates, decaying Green function and a universal attractive term of relative strength α multiplying exp(−r/λ). The inherited [kernel](torque.py) uses the calibrated coaxial annuli of LAW-0238. The force shape N + αY contains Newton and Yukawa responses. We free one positive multiplicative gain per harmonic. Rotation frequencies, gap, density, ℏc and G are supplied. There is no direct causal-order clock or ruler. A metric rival reproducing the records remains admissible.

An alternate integrator uses SciPy Bessel values instead of the inherited upward recurrence, checks radial integrals directly at 15 points and uses eight-node Gauss panels in lateral wavenumber with endpoint .35 μm⁻¹. The maximum difference versus the inherited midpoint method (.50 endpoint), relative to peak, is below 4×10⁻¹¹ over the tested Newton, 14 and 36.33 μm responses. It shares the Fourier reduction and mask assumptions. Numerical agreement cannot recover missing apparatus data.

## Correlated nuisance directions

For a run j whiten its three measured torques by their quoted errors. Linearize gap dependence at the fitted Newton template, holding this expansion point fixed across the historical comparison. Let D be that signed per-micrometre derivative before whitening. Add D times a common gap offset (rms .7 μm) plus D times a separate run offset (printed rms .7–1.2 μm). Both are Gaussian calibration constraints. The common value is a stress assumption. The independent run offset affects **all three harmonics** together. The journal instead displays per-amplitude derivative denominators and uses five measured nuisance constraints. This exercise explores a different model. It cannot reconstruct their likelihood. The gap errors could already include common contributions.

The soft curvature scenario adds one template per harmonic proportional to the second gap derivative of its Newtonian torque, with independent amplitudes of rms .0054 fN m normalized at 72 μm. An equal mixture of opposite small gap displacements contributes half their variance times this derivative. A signed residual allows error in either direction about a subtracted correction. The magnitude borrows the reported uncertainty of a magnetic control at 72 μm. It is a stress scale, with neither this profile nor equal residual amplitudes established for the apparatus. The free scenario removes the three penalties. Actual magnetic effects were already corrected. Lateral misalignment, true tilt fields and correlations require the experimental calibration records.

If r is the whitened residual and v the derivative times the local gap rms after whitening, profile the unit-penalty shift t. The minimized square is

    min_t ‖r−tv‖²+t² = ‖r‖²−(r·v)²/(1+‖v‖²).

[Lean](Force.log) checks this quadratic reduction and the identity for the shape surviving a shared shift. [Z3](checks.log) supplies concealment and independent-channel controls. The code applies a symmetric square root of the projected weight, then removes the remaining nuisance columns by QR with penalty rows. At fixed α it refits the three gains. The direct expanded 102-parameter solve agrees at α=0 and 1/3 to 10⁻⁸ in the free case. Noiseless null and injected predictions recover their originating parameters with zero residual and assign positive cost to their opposite. The first unconstrained search tried a negative gain far from the optimum. Subsequent scans use nonnegative least squares if needed.

## Historical residuals at λ=36.3296 μm

| Nuisances besides gains | Newton χ² | Best α | Linear σ at zero | χ²(1/3)−χ²(0) | Approximate unit-strength edge, μm |
|---|---:|---:|---:|---:|---:|
| None | 282.47 | .669 | .368 | −2.447 | 42.16 |
| Gap shifts | 278.52 | .610 | .389 | −1.934 | 42.10 |
| Gap and soft curvature | 278.51 | .610 | .389 | −1.932 | 42.10 |
| Gap and free curvature | 276.67 | .704 | .811 | −.637 | 43.26 |

The edge solves χ²(+1)−min_αχ²=6.2 as a comparator, without the journal's complete calibration. Every Newton residual misses the predeclared one-unit tolerance. The free model also misses the 10% edge tolerance. At 14 and 16 μm the free best amplitudes are 57.63 and 24.55 with linear widths 63.68 and 27.94. Compare the dissertation's Table 11.4 values 102±63 and 40.3±25.3 carried forward from LAW-0238. Recovering similar widths does not recover the central values. No discovery or updated exclusion follows.

## Conditional experiment design

At fixed λ use Newton-fit gains for the derivative with respect to α, project off the gains at α=1/3 and all relevant calibration directions. Seek a uniform torque precision factor p at which the squared norm of this projected column reaches 225. This gives a local five-sigma amplitude scale at the specified strength. It omits the search over λ. Gap errors here persist throughout a longer observation of each setting. Repeating an independently recalibrated experiment has different scaling.

| Assumed uncertainties | p at 35.63 μm | p at 36.33 μm | p at 36.80 μm |
|---|---:|---:|---:|
| Exact gaps | 5.92 | 5.53 | 5.30 |
| Gap errors fixed | 39.60 | 34.08 | 30.58 |
| Plus soft curvature | 63.23 | 47.93 | 39.45 |
| Plus free curvature instead | 84.13 | 75.51 | 70.35 |
| Gap and soft curvature rms both divided by ten | 6.05 | 5.64 | 5.39 |
| Gap rms divided by ten, curvature free | 11.69 | 10.87 | 10.37 |

The 5.53 versus parent 5.55 difference comes from using Newton-fit gains for design. At the central λ with five-fold better gap metrology alone, the soft-case p is 6.04. Removing s<52 μm increases the original soft p to 58.81. Using the alternative signal's slope instead changes 47.93 to 53.34. The largest factors are sensitive to residual assumptions. A noiseless Newton rival to the injected signal, with soft penalties, uses offsets up to .822 μm and a .00418 fN m curvature amplitude at 72 μm. Re-evaluating its exact gap exponentials gives a total residual norm 4.995 vs 4.992 linearized at p=47.93. With curvature free the corresponding figures are 5.374 vs 4.688. This evaluates a single rival without nonlinear refitting.

A trial redistribution of the same 95 run-equivalents into <80, 80–170, 170–400 and ≥400 μm bands scales inverse torque variance with exposure, preserving each run's gap error. In the soft case the original fractions (.653,.137,.084,.126) become (.479,.071,.259,.190), lowering p only to 46.05. The free case favors the 170–400 μm reference band (.578), lowering 75.51 to 65.74. These are numerical designs under fractional exposure with a 2.5% minimum per band and three optimization passes. Their practical feasibility depends on the actual run durations, overhead and vibration noise.

First obtain an independent separation record for each torque triple, including shared absolute calibration. Repeat with controlled gap modulation and field reversal to measure curvature and residual magnetic transfer separately. The original 5.55 estimate remains meaningful only under tight control of these nuisance directions. No absolute duration or length emerges from the profile.

Run `bash replay.sh` or `bash replay.sh --skip-lean` with the parent environment. The floating logs use 2×10⁻⁵ relative and 10⁻⁸ absolute replay tolerances.
