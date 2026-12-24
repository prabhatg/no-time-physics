|Sector|Result and falsifier|Time input or record|Distance input or record|
|---|---|---|---|
|Gravity|Five modes acquire a conditional zero pole. Drive xz shear and probe static dust. Both tests fail the graviton claim.|Wave phase and supplied Hamiltonian|Supplied 3D gradients|
|Vacuum and cosmology|Shift protects a displacement, yet any constant energy is allowed. Compare curvature with external GR.|Expansion model|Background metric|
|Dark matter|Increasing channel speed with mass dissolves the traveling line. Require an actual stable massive pole and abundance before claiming a halo.|Propagation and decay records|Background momentum|
|Clocks|A uniform zero coordinate has no period. Check spectral survival at nonzero momentum.|Phase, reference and cutoff|Selected wavelength|
|Distance|Compare orientation-dependent force ratios and echoes. The pole-only ruler has a calculable bias.|Echo records|Pitch, speed and cutoff length|
|QFT|An exact threshold eigenstate can carry 75% of a shear probe. Vary channel resolution and kinetic weights.|Spectral clock|Invariant mass labels and spatial operator|
|Gauge and charge|A global shift has no local tensor Gauss law. Check longitudinal response and charge mobility.|Pulse sequence|Imposed graph and probe|
|Particles and masses|A tree D wave is attractive but does not fix the tensor resonance. Test a real inverse-amplitude subtraction.|Phase shifts|Scattering momenta|
|Quantum measurement|Matched static devices differ by 2.088 on a second drive. Blind wiring and keep failed shots.|Ramp duration and readout|Probe placement|
|Statistical mechanics|A resonance spreads energy into a continuum. Measure finite recurrences and work recovery.|Preparation and reversal times|Bath spectrum and lattice|
|Strong and nuclear|The tree neutral D wave vanishes. Dispersive data reject that cancellation. Test the total A slope independently.|Spectroscopic scale|Breit convention and momentum|

# LAW-0460 · Can paired rotations generate a massless graviton?

**A protected zero at rest need not survive motion.** The proposed pair medium has a normalizable zero-mass quadrupole at the boundary of a continuum. A second medium has the same complete response at zero momentum and the same limiting phase velocity, yet loses its sharp line at every nonzero momentum. Even the first medium carries five soft modes and fails to attract ordinary stationary masses through the required monopole.

[Decision record](gate.md) · [Review 976 addendum](addendum.md) · [Prior laws, independent challenges and closing ledger](review.md) · [Agent B handoff](../../LAW-0460-handoff.md)

![Largest individual spectral weights separate with channel count. The measured pion coefficients lie off the predicted line.](response.svg)

## The strongest result

The square of the commutator of neighboring rotations contains an attractive spatial quadrupole term at fixed total gradient strength. Give pairs of squared-mass labels s and t an interaction energy proportional to $st(f_s-f_t)^2$. This conserves the momentum conjugate to common pair displacement. It turns the low-energy shear continuum from 0459 into an exact threshold eigenstate plus a continuous tail, provided the channels share one speed. The pair-space conservation law is an extra hypothesis. It has not been derived from elementary rotation conservation.

For the specified bare spectral density $s^2 ds$ on [0,1], the pole carries 3/4 of the probe weight. Change the squared channel speed to $1+a(s-1/2)$. The average stays one. Negative a leaves a line below the continuum at small wave number. Positive a gives a resonance with pole width parameter $-\operatorname{Im}\omega^2\sim\pi a^2 k^4/4$. The zero-momentum response cannot distinguish these worlds.

- [Pair Hamiltonian and derivation](pairs.md) covers the exact continuum, critical coupling, instability and propagation.
- [Gravity, time and distance](gravity.md) tests polarization, static mass, the Weinberg–Witten premises and the static force tail. Fundamental spacetime remains allowed in every sector. Identical clock and spatial records give separate Bayes factors of one.
- [The massive alternative](matter.md) applies review 976. An isoscalar pion D wave is attractive. The commutator alone predicts $a_2^0+2a_2^2=0$ at tree level, against a dispersive combination of 0.002150. Quantum corrections are needed. No parameter-free tensor mass, width or stress coupling follows. Two fits to one lattice ensemble disagree about the static proton slope.
- [Laboratory protocol](lab.md) gives a 32-channel test with identical first readings and a factor 2.088 difference on a changed drive. A larger array tests the fate of the propagating line. The experiment tests a collective wave mechanism. No physical data were collected.

## Assumptions and breadth

Supplied in the medium are the pair degrees of freedom, spectral cutoff, shape and measure, reciprocal kernel, probe, inertia, spatial operator and velocity law. In the matter calculation the pion action, quantization, phase per action, nucleon and Delta mass calibrations and static convention are supplied. The resonance comparator imports measured parameters. No scale for G or cosmological expansion follows.

|Additional areas|Coverage and next measurement|
|---|---|
|Mechanics and condensed matter|Passive oscillators implement the positive quadratic form. Compare equal static calibration against independent phase-shaped response.|
|Optics, atomic physics, electromagnetism|The photon cone and laboratory oscillator are external. Compare group delays against light and independent atomic clocks. No charge or weak rate follows.|
|Fluids, plasmas and thermal systems|No microscopic closure. Vary density, dissipation and screening in a material analogue to separate linewidths from dephasing.|
|Relativity and astrophysics|No gravitational source prediction licenses a gravity-data fit. Require both mobile mass coupling and lensing transfer first.|

Angular frequencies are in radians per unit time. The instrument frequency scale converts cycles using $2\pi$. Natural units use supplied $\hbar$ and reference speed. A classical bench cannot measure universal phase per action. A quantum extension would have to compare calorimetric transition energies with angular frequencies on different materials.

## Verification and reproduction

[459-law index](prior.tsv) · [Index builder](prior.py) · [Spectrum code](spectrum.py) and [outputs](spectrum.log) · [Matter and power code](matter.py) and [outputs](matter.log) · [Figure generator](plot.py)

[Lean](Work.lean) · [23 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51474628041) · [Z3](solver.py) · [16 exclusions and seven witnesses](solver.log)

[Archive](../../archives/LAW-0460.zip) · [Checksum](../../archives/LAW-0460.sha256) · [Clean replay](../../archives/LAW-0460-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 in a Linux virtual environment. In the extracted directory run **python -m pip install --no-deps -r requirements.txt** and **bash verify.sh --skip-lean**. Use **bash verify.sh** with Lean and Mathlib v4.19.0 available for a full replay. Numerical tokens allow relative 0.000003 or absolute 1e−90. Hashes, solver text, figure and proof output compare exactly. Deterministic calculations use no random seeds. The prior-law index builder and cross-study links need the repository.

**Decision.** Close the claim that the tested rotational mechanisms alone yield gravity. Keep the manuscript on hold. The next test is whether a local rule can generate a tensor constraint and let energy move, while predicting the longitudinal static force and both transverse residues from one normalization.
