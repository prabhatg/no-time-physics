|Sector|Result and test that could fail|Time source|Distance source|
|---|---|---|---|
|Gravity|Dual pairing gives Einstein–Cartan. Test drift and axial contact separately. Unit normalization fails.|Stationary clock|Marked frame and H|
|Vacuum and cosmology|Family inversion demands curvature near 10²⁷ m⁻². Reject that identification. No vacuum cancellation.|No expansion clock derived|Λ input|
|Dark matter|Unpaired chirality cannot obey the nonzero reciprocal product. Test any added neutral pair against lensing and relic density.|No production history|Metric lens model|
|Clocks|Raw timelike transport fails unitarity. Compare unwrapped transition phases with redshift.|Cycles plus reference|Static baseline|
|Distance|Endpoint directions survive the old rank loss. Stretch a flat patch at fixed loop traces.|No time needed for spatial arc|Open links plus scale and branch|
|QFT|Dirac shell survives. Positive quantization of composite gravity and spin statistics remain assumptions. Test reflected two-point norms.|Hamiltonian evolution|Continuum input|
|Gauge and charge|Exact exchange invariance blocks pure left currents. Test extra transforming fields against mixing.|Prepared phases|Common tetrad|
|Particles and masses|Equal rapidity steps predict 21.85 GeV for the tau and fail. Try a rule fixing the readout frame.|Rest phase|Compton conversion|
|Quantum measurement|Compare swapped and bare returns, retaining losses. A calibrated optical network ties.|External reference pulses|Bench paths|
|Statistical mechanics|Reversible links allow zero entropy production. Audit pumping, reset work and correlated drifts.|Protocol order and resets|Cell geometry|
|Strong and nuclear|Nuclear projections change the spin signal. Compare Xe–He and Xe–Xe. Quark phase matching remains open.|Precession against lab clock|Earth gradient and cells|

# LAW-0454 · Can internal and exchanged rotations set mass and gravity?

**The algebra separates a rest energy from tidal curvature. It leaves the absolute mass and gravity scale free.** In every row a conventional metric model can supply the same records. The most discriminating new test is whether the relative phase of chirality conversion tracks clock redshift with unit slope. That additional law predicts a 5.206 nHz spin splitting on Earth. The minimal action predicts zero. Existing measurements cannot decide between them.

## What changed from LAW-0453

The previous positive-curvature construction lost two independent directions on a spherical exterior. Its tidal mass changed with location. Here a local exchange changes chirality with amplitudes $l=s e^\eta$ and $r=-s e^{-\eta}$. The product $lr=-s^2$ fixes the curvature term, whereas a calibrated matter frame reads $m=2(l+r)$. This permits a stable rest standard on the same curved geometry. Transporting and comparing endpoint directions also recovers a short interval where the old curvature inversion was singular.

**The catch is experimentally meaningful.** Change both amplitudes reciprocally. All unmarked rotation traces stay the same. A reference held fixed sees a different mass. A reference transported with the change sees none. In one spatial channel the marked return satisfies $C-1=m^2 L^2\,{\rm sinc}^2(sL)/8$ in natural units. A rest frequency and a short-distance return would overdetermine the same parameter if an apparatus could implement the fundamental swap. The optical control tests the algebra.

[Derivation, energy, clocks, geometry and families](model.md) · [Data, likelihoods and laboratory design](experiment.md) · [Prior work and challenge ledger](review.md)

|Decision|Outcome|
|---|---|
|One rule fixes gravity and mass|Fails. A dual action, its multiplier, a shared metric and relative frames are extra inputs.|
|Equally spaced internal rotations|Fails for every sign choice. The smallest tau prediction is 12.30 times its observed mass.|
|Emergence of time|A transition counts relative phase with a reference. Bare transport is not unitary clock evolution.|
|Emergence of distance|Marked exchanges give dimensionless arcs. Counts alone allow a stretch.|
|New static spin coupling|Minimal scalar gives zero. A separate P- and T-odd phase postulate gives +1/2. The common-coupling likelihood ratio against zero is 0.997 to 1.000 in two nuclear benchmarks.|
|Lab proposal|Reverse helium-3 and xenon-129 spins relative to gravity. Require independent control of rotation and differential magnetic fields before a 64-block test. No data taken.|

![Nuclear transfer comparison](response.svg)

**Ledger.** Assume the graph, smooth patch, real spin structure, endpoint markers, kinetic frame, dual action, minimal stress coupling and unit conventions. Supply $\Lambda$, $G$ and calibration energies. Fit no spin slope. The unit slope is a new hypothesis. Equal family steps and unit action both fail. The conditional identities add no measured fundamental number. The prior tally remains 15 supplied, 20 inclusive, one conditional, zero unconditional. Manuscript held.

## Reproduce

[Initial decisions](gate.md) · [Supplement after Agent B #962](supplement.md) · [453-entry screen](prior.tsv) and [builder](prior.py)

[Matrix checks](spin.py) and [output](spin.log) · [Mass and scale calculations](masses.py) and [output](masses.log) · [Spin and lab scoring](bench.py) and [output](bench.log) · [Figure](plot.py)

[Lean](Work.lean) · [26 kernel declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51452487726) · [Z3](solver.py) · [15 exclusions and six witnesses](solver.log)

[Archive](../../archives/LAW-0454.zip) · [Checksum](../../archives/LAW-0454.sha256) · [Clean replay](../../archives/LAW-0454-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0454-handoff.md)

Extract on Linux and install the [pinned packages](requirements.txt) with **python -m pip install --no-deps -r requirements.txt** in a Python 3.12 virtual environment. Run **bash verify.sh --skip-lean** or **bash verify.sh** with Lean and Mathlib v4.19.0 available. The [script](verify.sh) checks hashes, solver, figure and proof lines exactly and numerical tokens to relative 0.000003 or absolute 1e−90, alongside the internal tighter checks. Earlier studies and rebuilding the screen require the full repository.

**Next decisive test.** Can a dynamical, energy-conserving local reference fix both a relative chiral frame and the phase response to acceleration? It must distinguish a supported laboratory from free fall, explain the absence or size of anomalous gauge terms and predict a second spin observable without a fitted slope.
