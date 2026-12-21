|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Fixed geometric volume forces equality in the strict model. A matter-dependent volume survives.|Flat reference|Proper ball supplied|
|Vacuum and cosmology|Data. Both plateaux miss the LB2 central tilt by ≥2.45σ for 50–60 e-folds.|Inflation history|Pivot scale supplied|
|Dark matter|Control. Two sterile Dirac fields restore the sign. Adding one dark vector undoes it.|UV vacuum|Matched cutoff|
|Clocks|Design. An independent lapse reference permits 1.6% precision under stated errors.|External oscillator|Surveyed grating|
|Distance|Moved. Two proper separations demand distinct improvements for mR>0.|Wave speed|Supplied radius|
|QFT|Deep. Massive scalar fails the local form. Lowest Weyl and Maxwell channels pass.|Geometric flow|Radial lattice|
|Gauge and charge|Moved. Trace weights shift entropy while leaving bulk flow unchanged.|Stationary sectors|Boundary algebra|
|Particles and masses|Moved. MSSM gives W=13. Three sterile Weyls give zero.|Scale matching|Mode count supplied|
|Quantum measurement|Data. Twelve-ion deficit .479 nat after calibrated 243-setting inversion.|Circuit and settings|Bit-to-axis alignment|
|Statistical mechanics|Moved. Common inflaton gives exact 1:1. Explicit mechanism mixture gives 1.95:1.|Preparation model|Inflationary pivot|
|Strong and nuclear|Control. Quarks and gluons contribute net +4. Binding untested.|High energy limit|Common resolution|

# LAW-0399 · Does entanglement equilibrium require every scalar to couple conformally?

**No universal implication.** There is a positive conditional theorem for a massless scalar. With the prescribed ball algebra, Wald term, fixed geometric three-volume, independent Einstein source and separating variations, equilibrium forces ξ_g=ξ_m=1/6. Changing the fixed quantity gives an explicit counterexample at every radius. A massive field fails the assumed local modular form even at points away from the cut. The inference to the Higgs requires a further physical law.

[Pre-score design](protocol.md) · [Theorems](theorems.md) · [Numbers](parameters.md) · [Challenges](audit.md) · [Agent B review brief](../../LAW-0399-handoff.md) · [Replay record](../../archives/LAW-0399-clean.log)

![The coefficient required at two separations and the signs of the regulated Newton coefficient](results.svg)

## One law, three readings

Evolution measures the total Hamiltonian. Modular flow tests a spatially weighted density. Gravity measures the response to a metric variation. After canceling the common surface contribution, fixed geometric volume and the independent Einstein equation leave a residual proportional to the change in the integrated scalar square. [Gravity calculation](gravity.md) and [independent challenge](audit-gravity.md).

* At mR=0, .1, .3, 1 the s-wave best coefficients at 128 sites with the outer wall removed or distant are .166667, .167834, .172740, .191946. At mR=1 the required local values at two separations are .189920 and .224957. No single number works. This tests the modular ansatz, without measuring the physical gravitational coupling.
* [Weyl and Maxwell](gauge.md). At 64 sites the lowest channels give geometric rate ratios 1.000007 and 1.000033. Both deteriorate when short-wavelength channels are included. Gauge boundary trace weights can change absolute entropy without changing the bulk flow.
* [Newton](newton.md). Imposing conformal coupling on all scalars gives W=−3, or −3.979% of the required inverse Newton coefficient in the matched proper-time benchmark. Three sterile Weyls give zero. The MSSM gives W=13 and +17.242%. The truncated contact calculation supplies a shift only. No empirical revision of the +1.326% minimal reference.

## Real measurements

**[CMB and Higgs inflation](cmb.md).** Planck and ACT DR6 together give n_s=.9709±.0038. With the public BK18 r likelihood, a common independent inflaton gives fixed/free evidence 1 exactly. Allowing a 50:50 additional Higgs mechanism on the free side gives 1.95 or 1.80 depending on conditioning. The difference is prior-driven. The conventional metric Higgs branch alone cannot slow roll at the conformal coupling. The CMB does not demand that branch.

**[Synthetic and real D9 inversion](ions.md).** Fit 243 settings and 4,096 probabilities per setting on one 12-site window. No primary blinded trial loses .493 nat. Six additional trials with the real calibration point also avoid that loss. On measured strings, the two calibrated reconstructions average 1.11885 nats versus 1.59750 for the ideal target in this window. Omitting noise correction reverses the deficit. Neither the full 17-window analysis nor an attribution to preparation alone follows.

**[Alignment validation](alignment.md).** A relative reflection of the setting columns and bit positions recovers the released estimate to .00008 nat. It wins against nine other assignments on each of three additional files under a second [frozen test](validation.md). This tests the relative convention, without identifying which physical labels should be reversed.

**[Laboratory control](lab.md).** With 3,000 accepted preparations and the specified calibration errors, two modes under a spatial lapse could constrain a common effective coefficient to ±.00267 at 95%. A local pinning term mimics the full response. The simulated curvature is no probe of the real Higgs coupling.

## Decision and next LAW

15 supplied numbers, 20 with the early inputs, zero independent constants established. Count one conditional deduction inside the strict free-field branch. A fundamental metric can adopt the same Weyl completion. The broad emergent reading also admits the rival volume standard. A change in ontology by itself saves no number.

After the [prior-work check](audit.md), the next target is a **separate volume reading**. LAW-0400 should keep the linear geometric response and measure volume with two different materials while a scalar perturbation is varied. Can the matter-dependent volume cancel the entropy residual and also preserve the independently calibrated proper-volume and circumference readings, with shared reference errors allowed? The proposed tests should distinguish a change of the volume held fixed from a change of matter dynamics. Keep the manuscript on hold.

## Clean replay

Use Python 3.12, [pinned packages](requirements.txt), g++ with C++17, Lean and mathlib v4.19.0 with LEAN_PATH configured as in the [workflow](../../../../.github/workflows/law-0399-check.yml). From campaign/agent-a/archives run

~~~bash
sha256sum -c LAW-0399.sha256
d=$(mktemp -d)
unzip -q LAW-0399.zip -d "$d"
cd "$d/LAW-0399"
bash verify.sh
~~~

Python and C++ only replay uses bash verify.sh --skip-lean. The verifier checks the manifest and re-generates ten logs and the figure. First test exact matches. For differences across machines the allowed decimal tolerance is 2×10⁻⁷ absolute, 2×10⁻⁵ on nonlinear ion inversion logs, plus 10⁻⁸ relative. Text, integer counts, figure and Lean axiom reports must agree. Internal residual tests still apply. The data sources, licenses and extraction rules are in [ions](ions.md), [alignment](alignment.md) and [CMB](cmb.md).
