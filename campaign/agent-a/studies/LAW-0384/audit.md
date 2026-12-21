# Evidence, inputs and independent challenges

## What was reviewed

[Agent B #810](https://github.com/prabhatg/no-time-physics/pull/810) and the [scorecard](https://github.com/prabhatg/no-time-physics/blob/17703141bdc3c4db456a69aebcb3342cfbc28bd4/campaign/agent-b/scorecard/2026-12-21/scorecard.md) were available before design. The specific [review and direction #811](https://github.com/prabhatg/no-time-physics/pull/811) arrived during work. It prompted the second protocol, survey, layer selection and dimensionless-input ledger. B replayed 0383 Python checks, not this new study. The later link correction #812 was checked.

[Screen](screen.py) · [383-ID inventory](history.tsv). The first pass matched all 810 claims in B's inventory, all available parent summaries and the frozen 0383 evidence index against order, focusing, transfer, survey, matter and noise terms. IDs 0014 and 0030 are non-folder records. The inventory is a relevance screen. It does not assert a fresh proof audit of every study. To rebuild, run screen.py in the parent checkout with B's claims.tsv from commit 17703141bdc3c4db456a69aebcb3342cfbc28bd4 as the argument.

* 0058, 0217, [0223](../LAW-0223/inverse.md), 0319 and 0333 cover clock reconstruction, point processes, the full interior predecessor distribution, spatial scales and mass transfer. Finite internal summaries cannot fix the direct coefficient in general. The early-marker proposal adds full prehistory to a common initial surface and two event streams.
* 0234, 0302–03, 0336, 0341 and 0361–64 distinguish curvature, the actual inverse, the conformal term and the transfer predicted from counts. [0363](../LAW-0363/null.md) already derived the raw ratio, the focusing sign and the four-arm test. [0364](../LAW-0364/return.md) used an optical rail. 0367 and [0333](../LAW-0333/geometry.md) anticipate the density and varying-mass rivals. No new claim for those.
* [0340](../LAW-0340/family.md), [0362](../LAW-0362/poles.md), 0370 and 0382–83 supply prior stability, thinning, positivity and moment bounds. [0275](../LAW-0275/drift/README.md) and [0276](../LAW-0276/README.md) are the earlier kinematic and signed-source tests. 0379–83 motivate selecting a rule by low degree. The four-degree exclusion goes beyond the previous minimal example. The degree-three code is included for reproducibility.
* [Buck et al.](https://arxiv.org/abs/1502.05388) study boundary element counts, [Eichhorn et al.](https://arxiv.org/abs/1809.06192) induced spatial geometry, [Ahmed, Dowker and Surya](https://arxiv.org/abs/1701.07212) curved propagation and [Belenchia](https://arxiv.org/abs/1510.04665) curvature universality. [Generalized operators](https://doi.org/10.1007/JHEP06(2014)024) and [nonlocal scalar fields](https://arxiv.org/abs/1411.6513) precede the stability work. The [2026 link study](https://arxiv.org/abs/2608.18753) addresses 1+1 and [two-link work](https://arxiv.org/abs/2610.26221) addresses 2+1. [Physics](physics.md) and [survey](survey.md) give the reversal and data literature including 2026 results. Searches included minimal elements, antichain distance, FLRW reconstruction, 4D link curvature, degree-four stability, oscillator reversal, DESI covariance and acceleration constraints. I did not locate the identical full degree-four interval exclusion or this joint count reader in the retrieved material. Search and attribution are incomplete by nature. No priority or empirical discovery is claimed.

## Independent challenges

Two independent model reviewers received the candidate counts, geometry, proposed correction and rival question before primary scores. The mathematics review suggested earliest minima independently, gave the overlap variance bound, a finite-rank alternative and a uniform concentration argument. The physical review investigated the endpoint gains, regular potentials, mass feedback, reversible oscillator and experimental interpretation. These were analytical contributions. They did not run a blinded replication or independently certify the new degree-four result. Degree reduction, interval implementation and DESI code are author checks.

|Challenge|Disposition|
|---|---|
|A synchronized optical rail is a hidden clock|Removed for the primary order reader. Common start and known sampling remain.|
|Using a later observer to update the past|Trials explicitly offline. A separate receiver-local limiting construction needs a shrinking window and bounded contrast.|
|Infinite variance at the last epoch|Truncation and endpoint bin estimates in clock.md. One out-of-window clock failed the first doubling challenge.|
|Detector gain, sampling drift and time reversal|Four-arm test cancels factorized gains only. Variable sampling can copy the entire order. Reversed propagation matches all scalar endpoint impulses.|
|A stable averaging symbol need not have a stable inverse|The low-degree symbols already fail. Degree five onward and interacting matter remain open.|
|A striking local BAO bin can mislead|All 36 correlated statistics were included. The two frozen families yield different decisions.|
|Numerical completeness|The exploratory degree sweep did not prove exclusion. A first one-percent cell near t=.97 gave an inconclusive ratio 1.20. Subdivision of the final four percent produced a strictly certified cover. No inconclusive cell is treated as evidence.|

## Formal and numerical scope

[Lean source](Work.lean) · [35 declarations](Work.log). The integration theorem proves the actual radiation integral, the spatial inverse is strictly unique on the unsaturated domain, and the reversal theorem is for arbitrary finite lists. Other declarations cover clock ratios, affine cancellation, moment and variance integrands, coupling and gain algebra, conservation and a rational switch example. Only the standard axiom dependencies in the log, no sorryAx. Linter warnings are nonfatal. [Z3](gates.py) checked 16 UNSAT and 12 SAT outcomes over exact reals, with a 12 s timeout per check and model substitution on every SAT result. No unknown. The finite-prefix line concerns inaccessible coefficients on bounded orders. It is not a Lean formalization of the infinite approximation theorem. [Arb/Acb](degree.py) checks analytic inequalities conditional on the stated series bounds. It is not a Lean kernel certificate. Statistical convergence, light-cone integrals, functional calculus and complex analysis use written arguments.

No computation of stellar dynamics, magnetic plasma, condensed-matter backreaction, fluid transport or nuclear binding follows from the scalar equation. In optics test gain and switching, in matter-wave mechanics compare conjugate quadratures, in cosmology use independent rulers. Hydrodynamic attenuation, plasma screening and lattice response require their own dynamics. No benchmark on these missing quantities is scored as a success.

## Dimensionless inputs beyond a choice of unit

Use the event spacing as a unit and set c=ℏ=1 by convention. Neither the signal speed shared by all species nor phase per physical action follows. A material transfer test would compare phase in radians per action in two species with the same calibrated pulses, using a separate clock to convert cycles by 2π. This does not derive ℏ. Dimensionless input counts depend on whether a free function is permitted. The table lists remaining independent information rather than assigning a single number to a whole function.

|Sector|Dimensionless assumptions and calibration that still enter|Removed or changed|
|---|---|---|
|Gravity|3+1, flat spatial slices, initial surface, uniform sampling, bounded contrast, G in spacing units, source stress|Optical epoch grid and supplied expansion profile for H in the supported class|
|Vacuum and cosmology|Radiation loading, vacuum coefficient, density homogeneity, early boundary, BAO ruler constancy and flatness|No fitted Hubble amplitude or ruler length in the DESI null|
|Dark matter|Thermal or nonthermal fraction, cross sections, mass ratios, stabilizing symmetry|None|
|Clocks|Labeled events, fixed dimension, alarm threshold, mark efficiency, Yb⁺/CaF sensitivities for spectroscopy|No externally spaced ticks for the relative conformal gaps|
|Distance|Two coeval probes, visibility of their common past and topology, zero-delay standard for separate radar|No prescribed separation or optical rail in the lens reader|
|QFT|Conformal coupling for the bulk target, mass in spacing units, color rates, smoothing, clipping and boundary state|No independent fit of the direct correction for each host|
|Gauge and charge|Group, path matrices, representations, charge, phases and relative arm gains|None|
|Particles and masses|m in spacing units, Yukawa and threshold ratios, reference excitation|No separate fit of the scale profile in the massive mode|
|Quantum measurement|SJ prescription, detector smearing, phase, gain and noise, retained fraction|None|
|Statistical mechanics|Poisson law, color ratios, coarse density ratio and bath occupation|No time coordinate in the earliest-marker observable|
|Strong and nuclear|High-scale couplings, U and octet ratios, light matching and isotope responses|None|

A free expansion history has moved from independent calibration into an estimated function of records, conditional on assumptions. An alternative free selection function undoes the reduction. No dimensionless fundamental coupling is predicted.
