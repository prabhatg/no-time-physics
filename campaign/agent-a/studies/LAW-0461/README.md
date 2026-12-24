|Sector|Result and falsifier|Duration input or record|Distance input or record|
|---|---|---|---|
|Gravity|Two transverse waves and attraction hold in the chosen linear gauge theory. Check the off-axis force and shear.|Layer updates|Cartesian incidence and pitch|
|Vacuum and cosmology|A periodic uniform density violates the flat constraint. Test a dynamical background before assigning vacuum curvature.|Fixed flat clock|Periodic box|
|Dark matter|A free massive band moves with energy. Test collisions and recoil before inferring a clustering component.|Band phase|Spatial momentum|
|Clocks|A four-cell mode returns after six steps. Compare its phase after a weak nonlinear kick.|Counted cycles, supplied step|Prepared wavelength|
|Distance|Work and site-difference readouts share one potential yet give distinct transverse forces. Compare with packet walk-off.|Packet travel time|Surveyed pitch, independently translated probe|
|QFT|A local sampling of continuum stress can drive a tensor resonance. Test the matched native wave alternative.|Frequency and sampling|Cutoff and derivative symbol|
|Gauge and charge|Shift symmetry enforces linear stress balance. Test its survival under a nonlinear vertex.|Staggered levels|Sites and faces|
|Particles and masses|A scalar packet carries a conserved free source. The specified interacting continuation fails after six steps.|Mass and phase supplied|Calibrated band|
|Quantum measurement|Smoothing suppresses a folded harmonic without removing it. Vary the aperture and retain nulls.|Readout delay|Kernel support|
|Statistical mechanics|Reversible updates permit charge drift. Measure controller work and support recoil separately.|Preparation and reversal|External reservoir|
|Strong and nuclear|A quartic test obstructs a generic scalar source repair. Check a charge-conserving microscopic interaction before applying it to nuclear binding.|No decay model|No QCD scale derived|

# LAW-0461 · Can local comparisons conserve geometry and let energy move?

**A linear construction works. A simple interaction breaks it.** The model has the desired two transverse gravitational waves in three spatial dimensions and an attractive response to stationary energy. A free wave carries a local symmetric source with energy flowing at its group velocity. For a weak local quartic interaction a six-step cycle proves that no smooth correction of that momentum based only on the instantaneous state can preserve it. This prevents a complete gravitational theory from the proposed update.

[Decision record](gate.md) · [Additional tests](extra.md) · [Prior laws and review](review.md) · [Agent B handoff](../../LAW-0461-handoff.md)

![Momentum drift reverses with initial phase. Two force readouts on the same potential approach different limits.](response.svg)

## The hypothesis and decisions

Treat each neighboring comparison as part of a symmetric interval measurement. Let local coordinate shifts change individual comparisons while preserving the action. Use one commuting set of staggered differences both for geometry and its source. The resulting linear balance identity is exact on this grid. The coordinate freedom, background signature, grid, matter coupling and overall normalization were assumed. G was not derived.

1. [Dimension and polarizations](model.md). Minimizing the integer layers per long-wave hop for a stable nearest-axis update with propagating gravity selects two layers and three dimensions. A gauge-invariant diagonal correction within a single cube allows four spatial dimensions at the same layer cost. Stability and locality alone do not select three.
2. [Mobile sources](mobility.md). An exactly conserved prescribed stream can drive a physical shear even below the continuum speed. No compact linear, speed-independent, correctly normalized sampling removes the entire slow resonant family. A native matter wave gives a different source. Its free stress passes, while the interacting four-site test predicts a momentum change per unit coupling of $-9\sin(4\alpha)/16$ to first order.
3. [Existing observations and a transfer test](data.md). Static transverse acceleration and wave deflection have a signed leading ratio of −15 after scaling. A different detector derivative cancels the leading force. In the chosen 0–10 μm pitch window a published short-range coefficient hardly changes the odds. The model does not predict the pitch. Full orbital backreaction remains missing.
4. [Laboratory protocol](lab.md). Four coupled resonators and two opposite initial phases suffice to test the six-step prediction. A second array can compare prescribed and native sources. These are proposed analogue measurements. No experiment was performed.

## Time and distance are separate

**Duration.** The event order specifies which inputs are available. A repeated internal wave gives a count of six updates. A switch setting, prepared phase, time layer and kinetic coefficients enter the evolution. Rescaling all times and inverse frequencies together leaves phase records invariant. A relational observer can count cycles, but the rule has a preferred layer order and supplies a temporal conversion. Reversibility does not select an arrow.

**Distance.** The incidence relations assign neighboring slots. A source calibrated by the leading inverse-radius field defines relative distances by potential ratios. A second reader uses echoes and independently measured group delay. Two specimens with pitches and layer durations scaled together have the same dimensionless counts and phase records and different laboratory spans. The speed calibration alone cannot distinguish them. An independently surveyed length or external frequency is required. Even with identical spans the high-order force readings differ if the interpolation changes.

Every row permits a fundamental background reproducing the same records. With identical record distributions and matched nuisance priors, Bayes factors for emergent time and emergent distance are each one. The dimension criterion already supplies a family of Cartesian spaces and a cost principle. A fixed time with inferred spatial distances remains viable. A dynamical metric beyond linear order is unproved.

## Breadth and replay

Mechanics and condensed matter enter through the array and its recoil. For fluids and plasmas a material response would require a constitutive law and independent damping and density sweeps. Optical and atomic standards set the external clock. A comparison of phase per calorimetric energy in two materials would test a shared action scale. The bench uses angular frequencies in radians per time and does not derive Planck's constant. Electromagnetism, weak and strong dynamics remain external. The binary estimates use long-wave reference gravity. No new particle spectrum or cosmological history is claimed.

[460-law ledger](prior.tsv) · [Builder](prior.py) · [Exchange code](exchange.py) and [values](exchange.log) · [Matter code](native.py) and [values](native.log) · [Observational calculation](observables.py) and [values](observables.log) · [Figure](plot.py)

[Lean](Work.lean) · [24 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51481853990) · [Z3](solver.py) · [16 exclusions and seven witnesses](solver.log)

[Archive](../../archives/LAW-0461.zip) · [Checksum](../../archives/LAW-0461.sha256) · [Clean replay](../../archives/LAW-0461-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 on Linux. In an extracted study directory and clean virtual environment run **python -m pip install --no-deps -r requirements.txt**, then **bash verify.sh --skip-lean**. Use **bash verify.sh** for full replay with Lean and Mathlib v4.19.0 available. Numerical token tolerance is relative 0.000003 or absolute 1e−90. Hashes, solver and figure compare exactly. The prior index builder and cross-study links require the full checkout.

**Next falsifier.** Replace the fixed substrate by a dynamical recoil channel. Require its independently measured energy and momentum to close the six-step deficit for every phase while leaving the tensor spectrum and a common speed intact. First confront the earlier material-frame speed obstruction in 0289. The manuscript remains on hold.
