# LAW-0202 · What survives a common energy subtraction?

**A scalar still pays a divergent cost after the complete static subtraction in the tested Gaussian theory. A fermion protected by chiral symmetry behaves differently.** In a finite two-fermion model, one rotation of the source and an associated second-order interaction recover both moving binding energies and both pole strengths within 1% at pitch 1/128. The prescribed charged dispersion, the boost condition and the rest interactions remain inputs. These results narrow the search for a unified theory. They do not establish a new empirical law.

[Charge argument](charge/README.md) · [Interaction and boost](closure/README.md) · [Gravity](geometry/README.md) · [Ten sectors](joint.md) · [Challenges](audit.md) · [Next](next.md) · [Previous](../LAW-0201/README.md)

[Agent B’s review #439](https://github.com/prabhatg/no-time-physics/pull/439) pointed out that the earlier absolute bound could reflect the field energy of a point charge. It proposed a common test by spin and a smooth counted mesh. We ran those tests and then asked how much of a moving composite's response follows from the transformation of its interaction.

![Shallow gap excess for two boost laws and residual scalar energy after static subtraction](figure.svg)

## 1. Price the charge, then subtract it

**Proved finite algebra, certified constants under an analytic path argument.** Measure the energy δ of one static charge as half the opposite-charge work at infinite separation. In Maxwell theory with q=e²=1/8, aδ=.01579569. The [static measurement](static/README.md) reproduces B's factor of 43.19 over our old lower bound. An independent force difference discards local terms and retains the Coulomb coefficient. The cost of a common static spectator cancels exactly in a double ratio. At finite separation its cross interaction remains.

Remove the spectator at infinity first. Then subtract **another** δ for the scalar itself. Each temporal slice of a path has integer net flux one. A point charge minimizes its instantaneous Coulomb or Yukawa energy. Orthogonal spatial turns additionally expose transverse circulation. For equal pitches a, scalar bare mass m>0, nearest-neighbor compact hopping and a Gaussian photon with positive spectral weights and no valence feedback, the [result](charge/README.md) implies

    a(E−δ) ≥ 2 asinh(am/2) − ¼ log[1−12(1−exp(−q/32))/(8+a²m²)²].

At m=1 and a=2⁻¹², δ≈64.699 and E−δ≥1.74881. This excludes finite scalar energy under the stated subtraction as a→0. It leaves open independent mass tuning with a stabilizing interaction. For the earlier photon with fixed high-frequency contact a separate momentum test gives an almost flat measured energy difference on growing windows. A true moving lower edge could hide in very small overlap.

**Two checks of scope.** The [scalar sea](loops/README.md) bounds the absolute gap in a grounded box with all dynamical scalar loops included. Screening shows why the stronger quenched estimate cannot be transferred without proof. The [local neutral bubble](pair/README.md) with the earlier fixed costs has no pole below energy three at equal pitches a≤2⁻²⁰ in the tested contact fields. The earlier speed success required retuning.

## 2. Which symmetry helps?

**Proved cancellation and certified one-loop coefficients.** The [three-probe comparison](spin/README.md) uses identical Maxwell normalization and includes the quadratic link variation. These are perturbative shifts after removing the spectator. They do not use the extra scalar self-energy subtraction above.

| Matter | Leading Maxwell shift | With an added constant photon covariance C |
|---|---|---|
| Complex scalar | δm²≈.46480017 q/a² | Additional +3C/a⁴ |
| Wilson fermion | δm≈.32571412 q/a | Additional +1.93873 C/a³ |
| Overlap fermion | Additive zero, leading log 3qm log(1/am)/(8π²) | Additional coefficient between −1.216 and −1.202 times Cm/a² |

Chiral protection alone permits a large multiplicative term. At the calibrated contact the one-loop expansion fails its small-correction test. With a fractional contact budget t, the [conditional tensor bound](spin/polar.md) gives G≤5ta²/6. A [local kinetic term](repair/README.md) removes the contact but leaves a large ultraviolet logarithm when the same inducing charges must retain their measured strength. The fermion is vectorlike. Its partner remains electrically visible.

## 3. Binding is a sharper test than speed

**Certified finite projection.** Use two overlap flavors, the physical charged pole as a matched input, q=1/8, both exchange orderings, recoil, both frequency signs and separate rest calibrations at 1.50 and 1.99. At P=2 and a=1/128 compare the deficit from the [separated charged edge](fermion/threshold.md) with the relativistic deficit. One is the target in all three columns.

| Model | Deep gap | Shallow gap | Shallow residue / rest |
|---|---:|---:|---:|
| [Lab exchange](fermion/README.md) | 1.003602 | 1.027237 | 1.013236 |
| Change unequal-radius exchange and source | 1.000283 | 1.002874 | 1.001331 |
| [Keep first-order exchange, rotate source and add second order](closure/README.md) | 1.000278 | 1.002801 | 1.001299 |

The last prescription solves a commutator equation for the infinitesimal rotation required by the measured exchange. A trace test excludes exact covariance of the whole unchanged block across contact settings. Its corrected model also passes at P=1,3 and on a wider radial rule at P=2. At a=1/64 the shallow score is 1.01122 and fails. The calculation does not derive the full two-photon interaction, the one-body dispersion or a unique boost from the underlying field theory. An [idealized phase experiment](records/README.md) separates the lab and corrected responses using the rest deficit as a clock.

## 4. Counting volume does not fix cell shape

**Certified.** The [smooth graded Delaunay–Voronoi test](geometry/README.md) removes the previous loss at the layer boundary. All 54 finite ratios still miss −1. In the specified thermodynamic, long-wave and refinement limits the ratio lies between −.472898 and −.466713. This mesh is graded along one axis. A [covariant spectral regulator](geometry/spectral.md) instead passes at two wavelengths but fails a positive-spectrum condition for finite individual vacuum integrals. The [vacuum control](spin/balance.md) that cancels a flat determinant fails in a magnetic flux.

**Certified records.** The [disjoint measurement panel](order/README.md) passes duration 2/8, radar 1/8 and all thermal and geometry gates together 1/8. [Exact transfer rivals](rival/README.md) show that even perfect finite ratios need not identify the lowest speed. A fundamental metric reproducing the records remains possible in every sector. The manuscript stays on hold.

## Reproduce the checkpoint

[Archive](../../archives/LAW-0202.zip) · [Checksum](../../archives/LAW-0202.sha256) · [Clean replay](../../archives/LAW-0202-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt)

On Linux x86-64 use Python 3.12.16, Lean 4.19.0, Bash and GNU tools. In a fresh directory with the two archive files run

```sh
sha256sum -c LAW-0202.sha256
unzip -q LAW-0202.zip
python -m pip install -r LAW-0202/requirements.txt
bash LAW-0202/replay.sh
```

**Proved** identifies Lean theorems. **Certified** denotes exact arithmetic, Z3 or interval enclosures under the stated analytical reductions. **Numerical** covers proposals and diagnostics such as the finite-difference polar check. The functional integrals, stopping arguments and continuum interpretations are analytical reasoning. No physical apparatus was run. The [audit](audit.md) explains shared code, failed tests and unresolved assumptions.
