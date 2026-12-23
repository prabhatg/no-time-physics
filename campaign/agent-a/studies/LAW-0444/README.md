|Sector|Result and next falsifier|Duration|Distance|
|---|---|---|---|
|Gravity|One matter bracket follows conditionally. A curved lapse distinguishes equal affine responses. No Einstein dynamics or grain.|Normal advance supplied|Affine ports and inferred wave form|
|Vacuum and cosmology|Constant vacuum energy drops out. The old gapless tower still fails on de Sitter. Test a dynamically fixed gap.|Background H supplied|Curvature radius supplied|
|Dark matter|A disconnected sector may have its own speed. Test momentum exchange and rotation curves. The extra point force cannot flatten them.|Orbital period|Tracer geometry supplied|
|Clocks|216 schedules agree while speeds differ. Change service rate and measure local clock response separately.|Layer and reference oscillator|Three-cell ring|
|Distance|Compare the inferred quadratic form on diagonal and axial probes. No absolute length follows.|Wave phase standard|Port labels and pulse survey|
|QFT|Opposite-momentum reflection tests a conserved flow. A derivative interaction splits characteristics on a pump.|Canonical phase and supplied ℏ|Periodic normalization and wave vector|
|Gauge and charge|Test a Gauss constraint independently. Disjoint commutation also works with label-changing gates.|Gate order|Gate supports given|
|Particles and masses|Resonant conversion at equal energy tests unequal speeds. Vary masses to distinguish a resonance from a symmetry.|Frequency scale|Momentum grid supplied|
|Quantum measurement|Reverse overlapping swaps and audit missing IDs. Compare phase per action with atoms and neutrons.|Reset and readout gates|Prepared paths|
|Statistical mechanics|Test energy leakage and orientation reversal in oscillator arrays, solids, fluids and plasmas. No irreversible arrow required.|Drive and acquisition time|Bond spacing supplied|
|Strong and nuclear|A bound state can hide recoil in its supports. Compare elastic and inelastic channels with isotope substitution. No QCD dynamics derived.|Nuclear transition clock|Scattering baseline supplied|

# LAW-0444 · Can order independence generate geometry?

**Order independence alone fails.** A reversible exchange rule gives the same records under all 216 tested schedules yet transmits different tags at one hop and half a hop per layer respectively. There is no unique light speed, gravitational dynamics or physical grain. The old gapless spin-two continuum still fails on exact de Sitter space. [Theory](theory.md) · [Prior-law audit](review.md) · [Gravity and measurements](gravity.md)

**A weaker starting point than the shared shift in LAW-0443 works under added restrictions.** In a uniform patch require that internal exchanges cannot accelerate the center of total energy. Within a quadratic class with irreducible interactions this forces all physical amplitudes to share one spatial quadratic form. It also determines the matter bracket that generates a common displacement. The proof allows curved field space. It does not assume that integrated energy flow is a specified momentum. It still assumes a calibrated local energy, affine coordinates, a clock parameter and arbitrary packet preparations. A derivative interaction evades the characteristic-speed conclusion on a moving background.

**A new way to test the assumption.** Prepare two fields around a closed loop in their values and measure the initial change in integrated flow. The orientation-dependent signal tests the difference of squared speeds. [All 64 simple simulations](loops.csv) passed. A withheld distortion defeated the proposed finite-spacing calibration even for equal speeds. A later reversal test cancels this particular bias. [Laboratory design](lab.md) · [Scores](dynamics.log) · [Follow-up](follow.log)

![Loop results and failure of the distorted calibration](trace.svg)

## What this adds and leaves open

[0289](../LAW-0289/ward.md) imposed the boost relation and already exposed a lattice defect. [0443](../LAW-0443/cone.md) assumed a common shift. Here the added conserved flow and the inability to separate the interacting fields force that shift in the specified continuum class. This is a conditional mathematical deduction. Neither independent updates nor total energy conservation implies the new requirement. Before the next hypothesis, rerun the [older-law check](review.md) and explicitly carry over any applicable failures.

Time and distance require separate qualifications. The scheduler need not supply a wall clock. The continuum equations still use a chosen time parameter and lapse. Travel times can reconstruct a relative spatial metric only with labeled directions and calibrated phase. A fixed metric with the same fields, a supplied time with a reconstructed spatial graph, and a dynamical metric in the same uniform limit remain compatible with all records. For exactly matched distributions each origin likelihood ratio is one, with power equal to size. No new fitted or derived fundamental constant. The older portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. No hardware experiment, new raw observational processing or manuscript work.

## Verification

[Primary protocol](gate.md) · [Supplement after #941](supplement.md) · [Earlier-source ledger](prior.tsv) · [Trajectories](dynamics.py) · [Reversal](follow.py) · [Power-law calculation](limits.py) · [Limits log](limits.log) · [Plot](plot.py) · [Lean](Work.lean) · [15 checks](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51406466765) · [Z3](solver.py) · [10 exclusions and 7 witnesses](solver.log)

[Archive](../../archives/LAW-0444.zip) · [Digest](../../archives/LAW-0444.sha256) · [Fresh replay](../../archives/LAW-0444-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0444-handoff.md)

In the extracted directory on Python 3.12 Linux use **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. Use **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. Solver, plot and proof log comparisons are exact. Numerical logs allow relative error 0.000002 or absolute error 0.0000003 for rounded values. Energy and slope requirements run in the numerical evaluator. The archive includes the prior screen. Rebuilding that screen or following cross-study links requires the full repository.

**Next question.** Which physically measurable definition of energy survives the improvement ambiguity? Compare two independently calibrated curved lapse profiles on a mixed packet, account for the force on the source of the lapse, and demand the same coupling in dynamical backreaction. First check 0206, 0288–0290, 0397–0399 and 0442–0444. Do not assume a local energy operator measured by a gravitational probe is automatically the one driving the matter clock.
