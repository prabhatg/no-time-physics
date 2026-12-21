# LAW-0385 · The first stable layer degree and the cost of a singular start

|Sector|Change and test|Numbers|Duration source|Length source|Same-record metric allowed|Class|
|---|---|---:|---|---|---|---|
|Gravity|Advanced. Radiation focusing passes at high exposure. Signed torsion contour permits the specified force. G stays free.|3|Clock counts, lab timing external|Overlaps, apparatus geometry external|Yes|K|
|Vacuum and cosmology|Control. Radiation R=0 unchanged. No vacuum coefficient selected. DESI 36-contrast p=.0821 stands.|2|Count gaps for patch, survey redshifts external|Count profile, BAO standard external|Yes|N|
|Dark matter|No new species. A particle requiring a positive spectral measure fails if identified with this inverse alone.|0|Pole test uses background Fourier time|Background momentum scale|Yes|N|
|Clocks|Advanced. Singular gap error 1.88% or 6.37%. One invariant clock separates two epochs unless it drifts.|0|Order gaps, invariant ticks for separation|No supplied rail, calibrated density for units|Yes|K|
|Distance|Advanced. Median relative error 1.28% or 2.19% on the span ratio. Empty common past causes saturation.|0|Coepoch labels assumed|Shared minima, profile for physical lengths|Yes|K|
|QFT|Deep advance. Degree five first stable. One connected region. No positive particle spectrum anywhere in it.|2|Order for kernel, background in transform|Event density and background test modes|Yes|N|
|Gauge and charge|Control only. Covariance survives conjugation of the new inverse. Path data and coupling supplied.|1|Path order|Marked links, physical calibration external|Yes|K|
|Particles and masses|Advanced. Example stable for every nonnegative mass shift. Matter profile gets 27/32 zero modes within 5%.|1|Count profile and separate flat test|Mass scale supplied|Yes|K|
|Quantum measurement|Control only. Switching gives equal position, unequal momentum. No new measurement law.|0|External drive phases|External detector calibration|Yes|K|
|Statistical mechanics|Advanced. Singular gap noise scales as N^(−3/16) or N^(−1/8). Fixed smoothing misses the matter target.|1|Record counts and initial surface|Order overlap with Poisson law|Yes|K|
|Strong and nuclear|Unchanged. Bulk fifth-force data cannot isolate nuclear matching. Test composition dependence separately.|1|External material standards|External nuclear and laboratory calibration|Yes|N|

K denotes a reconstruction or control, N a scoped negative. [Numbers](parameters.md) count continuous or fixed physical inputs for the named tests in spacing units, with common and apparatus settings separated. They are not a whole-theory parameter total. **No fundamental dimensionless coupling was removed.** The manuscript stays on hold.

![Coefficient region, singular transfer and torsion contours](results.svg)

The [forecast](protocol.md) failed in a useful way. One real six-layer equation is free of growing flat mean modes even with any nonnegative additive mass. The same equation has a sign-changing spectral density. Selecting the smallest stable degree therefore leaves both a continuum of coefficients and a quantum obstruction. The formal result is a computer-assisted statement about a model class, with no claim that nature realizes this kernel.

|Decision|Result|Evidence|
|---|---|---|
|Minimum degree and stability region|5, area .0030734, prior probability .0006417|[Proof and interval checks](selection.md)|
|Curved inverse|At high resolution the tested matter zero mode follows the half-curvature target and misses the conformal target|[Propagation and model scores](transfer.md)|
|Singular start|At the largest dose radiation .9965 [.9879,1.0051], 25/32. Matter .9493 [.9328,.9659] among 31 available, 8/32.|[Reader, rates and failures](clocks.md)|
|Density ambiguity|Only an independent invariant standard breaks the specified copy. Drifting standards undo the result.|[Finite example](experiment.md)|
|Published Lee data|Positive limit .43086–.43880 at 52.3 μm by two interpolations. +1/3 allowed.|[Data and uncertainty audit](experiment.md)|

[Theorem ledger](theorems.md) · [Parameter ledger](parameters.md) · [Previous 384 studies and literature](audit.md) · [Milestones](milestone.tsv) · [Next decision](../../LAW-0385-handoff.md)

## Verify

Use Python 3.12 with [pinned dependencies](requirements.txt), g++ with C++17 and Lean/Mathlib 4.19.0. Verify [the archive](../../archives/LAW-0385.zip) against its [SHA-256](../../archives/LAW-0385.sha256), extract and run `bash verify.sh` in LAW-0385. The option `--skip-lean` runs Python and C++ only. After dependencies are installed no network is needed for replay. Regenerating the history screen separately needs the earlier repository and Agent B claim file. [Workflow](../../../../.github/workflows/law-0385-check.yml) · [Clean replay](../../archives/LAW-0385-clean.log) · [Agent B review of the parent](https://github.com/prabhatg/no-time-physics/pull/814).
