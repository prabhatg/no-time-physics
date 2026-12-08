# Can charged layers keep an uncorrected vibration clock in step with light?

A narrow negative layer oscillating inside a supported positive layer passed the 1% rate test on all 24 fresh out-and-back trips. Each tick was one physical crossing. On the gentler reversal the amplitude fell by a factor of 2.94, yet the worst discrepancy from light during that reversal was 0.232%. Removing the mechanism that maintained the charge profile caused the clock to fail. These are numerical experiments in relativistic planar electrodynamics.

## What the clocks registered

The material detector increments by one each time the tagged center of the negative layer passes through the positive center in the original direction. The optical detector increments by one each time a transverse pulse returns to that same positive center after reflecting across an arm of length 1/3. Each register counts its own events. Neither reads momentum, amplitude, the other register, or a global clock.

A stationary copy provided one calibration at displacement amplitude A = 0.10B, where B is the positive layer’s half-width. This gave 0.423272 material cycles per light echo. A 32-echo window should therefore contain about 13.545 cycles. When an echo falls between two successive material crossings, the analysis interpolates between the two recorded counts to estimate a fractional cycle. Interpolation is used only after the run. We also measured the echo spacing of individual complete material cycles and retained the integer readouts at reunion.

## Why thickness helps, and where it stops helping

The layers are finite along the direction of vibration and idealized as infinite in the transverse plane. In its rest frame a uniform positive slab has electric field proportional to displacement inside either face. Writing its density as ρ and its half-width as B gives the following field. [David Tong, *Electromagnetism*, Figure 14](https://www.damtp.cam.ac.uk/user/tong/em/em1.pdf)

$$
E_+(x)=\frac{\rho}{\epsilon}\,\mathrm{clip}(x,-B,B).
$$

The narrower negative layer has the same magnitude of rest charge density and half-width b = B/10. For a negative element with signed charge-rank label a, the electric field of the other negative sheets is −ρa/ε. The total force per unit rest mass is therefore −ω²[clip(x,−B,B)−a], with ω² = ρ|Q/m|/ε. Here B = 0.30 and ω = 4, using c = 1. While the two profiles overlap fully, displacement from equilibrium produces a linear restoring force. The choice of density, charge per mass, and width ratio is a physical input. No period is specified in the detector.

The relativistic kinetic energy still makes the oscillation period increase with internal speed. In the linear-field region conservation of energy gives the following rest-frame prediction, with V(x) = ω²x²/2 and K(x) = V(A)−V(x) in units of rest energy.

$$
T(A)=4\int_0^A\frac{1+K(x)}{\sqrt{K(x)[2+K(x)]}}\,dx,
\qquad
\frac{T(A)}{2\pi/\omega}=1+\frac{3}{16}(\omega A)^2+O((\omega A)^4).
$$

| Rest amplitude A/B | Predicted period in model units | Change from calibration |
|---:|---:|---:|
| 0.025 | 1.571061 | −0.252% |
| 0.10 | 1.575033 | 0 |
| 0.20 | 1.587685 | +0.803% |
| 0.40 | 1.637473 | +3.964% |
| 1.00 | 1.955227 | +24.139% |

The upper 1% **rest-period** boundary is A/B = 0.21766 for this calibration. The fourfold amplitude change from 0.025B to 0.10B changes the period by only about 0.25%. A rigid-profile electrostatic calculation with both layers equally wide gave about 1.05% change over the same range. As an independent check on the restoring mechanism, multiplying the source density by four at A/B = 0.025 reduced the computed raw period from 1.57106 to 0.78593.

## What happened on the trip

Three prepared trains of 131,072 lightlike packets per train recoil from a finite-mass mirror at the source center. Their collision events produce launch, reversal, and braking. The mover coasts at +0.8c and then −0.8c. We compare readings at the first inward meeting with the stationary home marker. Braking is still underway at that meeting. A weak comoving bath acts on the mobile matter during reversal, removing vibration energy irrespective of phase. This deliberately changes the amplitude within each trip. The stationary clock retains its original amplitude.

| Fresh validation with 17 mobile sheets | Gentler turn | Tighter turn |
|---|---:|---:|
| Preparations meeting the 1% target | 12/12 | 12/12 |
| Mean amplitude, outward → inward coast, in units of B | 0.1000 → 0.0340 | 0.1000 → 0.0487 |
| Worst rate error in any scored 32-echo window during the turn | 0.232% | 0.196% |
| Worst rate error in a 32-echo window anywhere from launch to reunion | 0.240% | 0.208% |
| Worst rate error of one complete raw cycle from launch to reunion | 0.247% | 0.216% |
| Mean traveler/home ratio at reunion, material | 0.705415 | 0.697513 |
| Mean traveler/home ratio at reunion, light | 0.704522 | 0.696809 |
| Complete material ticks, traveler / home, example seed 1000 | 799 / 1,134 | 685 / 982 |

During reversal, 32-echo windows begin at every eligible echo and at both edge positions. No gap between raw crossings exceeded 2.363 light echoes. Repeating two preparations on each route with 33 mobile sheets and half the integration step changed the worst reversal-window result by less than 0.00002 percentage points. No sheet changed charge rank on the primary trips. The packet placement varies between preparations, while the net beam momenta and intended coast speeds stay fixed. The full-trip reunion ratios include the launch, reversal and part of braking. Separately, on an undriven uniform 0.8c coast, both clocks gave the expected rate factor 0.600000 to six decimal places.

## Three ways to make the clock fail

* **Larger launch amplitude.** With the same calibration and drag, A = 0.40B gave worst turnaround-window errors from 4.01% to 4.49% across eight further trips. The tagged material was still crossing the detector. Its period was amplitude dependent even though the field was linear at these displacements.
* **Change only the support rule.** A matched control retained the finite layers, beam, drag and readout, but the source elements copied the drive with a propagation delay and did not restore the proper coasting density. All eight trials failed the coverage test, and their worst 32-echo discrepancies ranged from 72.7% to 95.1%. The solver allowed ranks to exchange. These errors describe this particular deformation law.
* **Let all charges recoil freely.** A neutral equal-width apparatus had 31 free sheets of each sign, no actuators, and no drag. All eight primary trips reached the neighborhood of the target bulk speeds and reunited. None supplied a reliable raw clock. Two further runs with 63 sheets per sign reunited but could not sustain the stationary calibration. The free-sheet solver balanced the total matter, field and beam budgets to within 1.7 × 10⁻¹⁶ in energy and 3.4 × 10⁻¹⁷ in momentum at the final audit. This control also changes the geometry and the delivery of the impulse, so its failure leaves other passive designs open.

## What the successful support assumes

The positive charge profile is actively maintained. Signals propagate outward from the driven center along null paths. A source element’s response uses two past center events separated by a geometric chord of length B in units with c = 1. This is a prescribed invariant scale used by the actuator. It keeps the proper source density fixed on a uniform coast and permits deformation during acceleration. Removing the turning beam in a causality check leaves both outgoing responses unchanged ahead of the changed signal within numerical precision. Directions, causal order, affine null intervals and relativistic inertia are inputs. Coordinates are used to solve for intersections and compare records. Recovering metric intervals from an unlabeled dependency network remains open.

The successful case also assumes an externally maintained transverse optical arm. Its drive mirror obeys local energy–momentum conservation at individual packet reflections. The forces and energy budget of the actuators and bath are outside this model. A passive, finite-material support that maintains the same density under recoil is the next decisive test.

## Reproducing the results

The archive contains the sources, protocol notes, full per-seed results, principal CSV, representative traces, and figure. On Linux use Python 3 with NumPy, SciPy and Matplotlib plus a C++17-capable g++. From the extracted experiment directory, the following command regenerates a fresh primary trip and compares it with the stored record. It also checks the rest-period boundary, mirror balance and causal response.

```sh
python verify.py
```

To rebuild every dataset and the figure, run the following commands in order. The original numerical tolerances and seeds are in the source. The CSV uses percentages for fields named worst32, worst16 and native.

```sh
python experiment.py
python free_test.py
python checks.py
python causal.py
python ensemble.py
python holdout.py
python stress.py
python verify.py
python figure.py
```
