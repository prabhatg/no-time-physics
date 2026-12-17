# LAW-0244 · Does thermal production select a force range?

[Parent](../LAW-0243/README.md) · [Agent B review](https://github.com/prabhatg/no-time-physics/pull/526) · [Lab note](limits/note.md) · [Eleven sectors](joint.md) · [Audit](audit.md) · [Next](next.md)

**A null near 36 μm can exclude a specified production history. It cannot by itself exclude the quadratic gravity action with arbitrary incoming scalar data.** Using the same thermal trace and a small primordial oscillation, we find a 20 meV state that reaches the same projected abundance as the unseeded 5.43 meV fit. The energy required in this example is only 3.29×10⁻¹² of the early plasma density. It already accounts for about 96% of the desired cold energy after redshift. Preparing that state would require an additional explanation.

![Numerical incoming energy witnesses](figure.svg)

## Results from one universal coupling

1. [Thermal history](history.md). On common adiabatic sections the nonlinear evolution preserves dΦ dh/s. The [independent canonical derivation](area/README.md) also explains the prior dependence of any focusing claim. The thermal force target is conditional on a restriction of the incoming state.
2. [Late evolution](continuation.md). A first continuation fails the density test. A revised smooth model matches both endpoints and predicts the unused 1 GeV density within 1.3%. With the [QCD-era drift bound](late/README.md), its unseeded 20 meV amplitude stays below .0206 of target. This result is conditional on thermodynamic smoothness and no extra sources.
3. [Gravity](limits/README.md). Under ten specified profiles, negligible incoming mode and conserved entropy the local abundance fits span 5.34–5.56 meV, giving 35.49–36.96 μm at universal strength 1/3. This sensitivity envelope lies below the reviewed limits. The [95-run audit](force/README.md) finds a serious gap calibration cost. In the constrained background scenario, improving torque precision alone needs about 48×. Improving gap precision 5× lowers that torque requirement to about 6× at the central range. These are local designs. No new exclusion or detection is claimed.
4. [Speed test](speed.md). The product 2πν₀λ/c measures scalar speed in light units for an identified single quadratic pole. A two-mode counterexample matches both separate spectra while changing propagation. A mixed frequency and momentum measurement breaks it. The scalar mass does not fix Λ.
5. [Clocks and lengths](order/README.md). Ratios fix spans up to a common scale on each connected comparison graph. Echo delay calibration is decisive. Five gaps test a single positive range against mixtures in the affine background model. Absolute time and length still use supplied standards. A same-record fundamental metric survives.
6. [Materials](strain/materials.md). A bilayer breathing mode is worth testing by strained diffraction. Its energy alone cannot fix absorption. An [electronic rival](strain/README.md) defeats inference from two static strain directions even with several extra calibrations.

## Reproduction

Use Python 3.12.16 and the [pinned packages](requirements.txt), Linux, Lean 4.19.0 and built Mathlib v4.19.0. Set MATHLIB_ROOT to that checkout and run `bash replay.sh`. Run `bash replay.sh --skip-lean` for computational checks with stored Lean hashes only. Inputs, outputs and figure are listed in the [manifest](MANIFEST.sha256). Historical links resolve in the project checkout. Manuscript held.
