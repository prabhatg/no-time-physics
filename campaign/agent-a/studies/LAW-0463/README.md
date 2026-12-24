|Sector|Result and next test|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|The corrected surface weighs a wave. Test the torque and propagation through a moving cut.|Impulse history|Oriented faces|
|Vacuum and cosmology|The uniform mode is excluded from the inverse. Test homogeneous expansion separately.|No Hubble clock|Periodic box|
|Dark matter|A quiet shell hides wave energy at linear order. Test deflection before interpreting hidden energy as mass.|Packet history|Enclosing shell|
|Clocks|Accumulated tide distinguishes two frequencies. Test unknown start offsets.|Prepared zero and sampling interval|Same receiver|
|Distance|A radar count yields a separation in clock units. Compare with an independent survey.|Round trip|Pitch and speed calibration|
|QFT|Two massless modes require constraints. Test the Nyquist product and additional poles.|Fourier frequency|Derivative stencil|
|Gauge and charge|Matching orientations leaves a double curl free. Vary the source wavelength.|Coherent drive|Normal and orientation|
|Particles and masses|A translating profile gives P=Mv. Compare an interacting bound source.|Prepared trajectory|Profile coordinates|
|Quantum measurement|A common interface record enforces agreement. Compare independent end transducers.|Readout windows|Instrument positions|
|Statistical mechanics|Reversible links conserve work. Measure hysteresis and heat separately.|Sequence and gate|Coupler geometry|
|Strong and nuclear|Static pressure contributes locally. Test a complete supported bound system including surface stresses.|Spectroscopic reference|Supplied system size|

# LAW-0463 · Can boundary recoil generate spin-2 gravity?

**Gluing alone fails. A scalar wave glues perfectly.** With additional local conditions the surface law becomes a version of the known electric and magnetic Weyl charges. It gives two tensor polarizations and the leading GR quadrupole power under a specified source and work law. The experiment that most changed the conclusion was a compact wave packet hidden inside a quiet shell. The first-order surface reads zero. A second-order field sourced by accumulated tidal impulses recovers both the energy and the momentum inside.

[Decision record](gate.md) · [Boundary equations](boundary.md) · [Packet and angular momentum](packet.md) · [Predictions and observations](data.md) · [Lab experiment](lab.md) · [Prior work and review](review.md) · [Agent B handoff](../../LAW-0463-handoff.md)

![Two halves recover a compact wave packet. The reflected scalar requires mutually incompatible gap values for the two pulsars.](response.svg)

## The physical hypothesis and its limits

Promote each common face to a shared record of recoil. Require the records on every empty patch to do zero net work on a rigid displacement, rotation or isotropic dilation. Supply two such sets of records, coupled by symmetric curl. Test whether integrating their local tidal impulses gives a conserved energy and momentum that can source those same surface equations.

1. **Conservation.** Opposite faces cancel exactly for arbitrary transfers. Integrating a wave's tidal field once produces an energy proportional to strain rate squared. A rival using instantaneous tidal strength gives four times the correct surface mass at double frequency after one calibration. It fails work reciprocity and a comparison of two binaries.
2. **Spin.** Gluing leaves both massless and massive breathing witnesses. The extra local vacuum conditions remove the trace and vector modes at nonzero wave number. The flux recovers total momentum, yet for a circular quadrupole its moment alone gives only 2/3 of the required torque. A spin correction supplies the missing third without changing integrated linear momentum. It requires a further record.
3. **Limits.** The backreaction construction is perturbative through quadratic order for free radiation in a chosen frame. A full matter action, boost invariance, common lattice source evolution, homogeneous modes and higher-order consistency remain open. The first-order curvature description, the use of accumulated records and the mass recovered in the numerical experiment do not prove an underlying event ontology.
4. **Data.** The accepted leading quadrupole and null displacement memory tie GR by construction, Bayes factor 1. With eccentric harmonics, neither version of LAW-0462's scalar source fits both pulsars under the fixed timing assumptions. The stronger angular test is underpowered. There is no surviving confirmed deviation from GR.

## Time and distance tested separately

**Time.** A calibrated impulse and a sinusoidal tide give $\omega^2=\langle E:E\rangle/\langle U:U\rangle$. Recovering a period in seconds needs the unit used to accumulate U. Even after the instantaneous alternative fails, an arbitrary integration constant survives until a quiet start or independent constraint calibration. Changing sampling interval and inverse frequency together preserves counts. Link order supplies causal bookkeeping. It supplies neither an absolute duration nor a thermal arrow.

**Distance.** A round trip of N steps gives $L=cN\Delta t/2$. Given the time standard, independent variation of c and pitch by the same factor preserves the arrival counts. Alternatively one can reconstruct a *relative* separation from two echoes in the same rest frame and then test a surveyed baseline. The assumed directional normals, spatial derivatives and the x weights used to measure mass already require geometry. Neither transfer derives length from bare order.

A fundamental metric with the same records remains allowed in all eleven rows. Clocks on a fixed mesh, timed dynamics with an inferred ruler and a relational description with matched phase records tie separately for time and distance. None has a demonstrated likelihood advantage.

## Assumptions, verification and continuation

Zero of G, pitch, n=2 and signature removed. Zero unconditional fundamental dimensionless numbers derived. In the normalized seven-coefficient source ansatz, five independent relations follow from propagation, one normalization is chosen and one contact convention remains. The conservative static readout fixes the latter within that class. Additional dimensionless choices include the common speed ratio 1, the reciprocal strain-work coefficient 1/2 and the decision to forbid a vacuum trace in both fields. Three spatial dimensions, field content, parity, metric operations, boundary initialization and the first-derivative restriction are supplied. The one-parameter spin correction is fixed conditionally by total rotation. The interface apparatus has its own calibrated scales. No parameter count here treats arbitrary higher gradients as derived.

[Lean](Work.lean) · [27 axiom reports](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51489724962) · [Z3](solver.py) · [16 exclusions and 7 witnesses](solver.log) · [Face tests](faces.log) · [Packet](packet.log) · [Angular check](angular.log) · [Timing](timing.log)

[Archive](../../archives/LAW-0463.zip) · [Checksum](../../archives/LAW-0463.sha256) · [Clean replay](../../archives/LAW-0463-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 on Linux. In a clean environment in the extracted directory run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. For the additional proof replay run **bash verify.sh** with Lean and Mathlib v4.19.0. Solver log and figure compare exactly. Numerical comparisons allow relative 0.000003 or absolute 1e−90. The prior index and cross-study links need the full checkout. Formal proofs cover the specified algebraic steps. The packet, spectral scans and fits are numerical.

**Recommended LAW-0464.** Can a single staggered face-and-cell action propagate the second-order constraints using the very same momentum that transports wave energy? Require exact transfer for a Nyquist-producing pair, a spinning packet and an accelerating source. Test the rotation correction under a change of frame before introducing a metric field. The manuscript stays on hold.
