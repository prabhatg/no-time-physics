# Can freely running lattice clocks transfer a rest calibration?

Two freely evolving packets traversing the same detector path accumulated different fractions of their own stationary beat. At 0.4 sites per update these fractions were 0.907448 and 0.854166. A universal rate factor would give zero difference. The registered local law predicted +0.053291 and the finite packets gave +0.053282. This is a counterexample to the sufficiency of a common local propagation rule plus rest calibration. The two simulated clocks are variants of the same architecture. Their readings are reconstructed from coherent phase measurements.

![Moving to rest phase ratios across mixing angles](phase.png)

| Speed in sites/layer | Mixing angles | Predicted gap | Observed gap, width 64 | Observed gap, width 32 |
|---:|---|---:|---:|---:|
| +0.2 | π/6 and π/3 | +0.011472 | +0.011495 | +0.011470 |
| +0.4 | π/6 and π/3 | +0.053291 | +0.053282 | +0.053213 |
| −0.4 | π/6 and π/3 | +0.053291 | +0.053242 | +0.053216 |
| +0.4 | π/12 and π/6 | +0.006991 | +0.006901 | +0.006701 |

## What forces the difference?

Both components mix locally by an angle m, then move one lattice site in opposite directions. A plane wave with momentum k acquires an eigenphase ω on each layer, with cos ω = cos(m) cos(k). On a detector following the packet, kx subtracts from the accumulated ωn. Two conjugate tags show twice that phase in the interference quadratures. Dividing by the rest advance cancels that factor of two. The code evolves both tags in real space and saves a complex local fringe at every layer. The analytic forecaster uses only the dispersion and group velocity. Both use the same supplied local transport law.

Solving dω/dk=v and differentiating the travelling advance gives d[(ω−kv)/m]/dv = −k/m. For these bands, k(v)=v tan(m)+O(v³), so the normalized rate near rest is 1 − v² tan(m)/(2m) + O(v⁴). A rest calibration fixes the intercept. A common moving rate also requires the two normalized curvatures to agree. In these clocks the curvature coefficients are in the ratio 3:2 (larger to smaller angle). A stronger test for any smooth one-dimensional band on this branch is to compare k(v)/m over the entire velocity interval. Agreement of that function, together with equal normalized rest values, implies equal rates on the interval. This gives B a condition that can be tested from independently measured dispersions.

This is a free packet with local interference readout. The synchronous dependency layers, lattice spacing, translation speed, coherence of the two tags, preparation momentum, local phase tomography and detector path are supplied. The registered score compares equal-coordinate-speed paths, with equal duration in layers. The score uses a sequence of ideal fringe measurements, equivalent to separately prepared ensembles at each layer. A physical apparatus would also need a calibrated reader, velocity, uncertainties and an endpoint phase record. No independent distance measurement or clock transport observation was made. Earlier G90 supplied a relativistic flight law to different return clocks. Here the moving phase follows from a lattice dispersion that can violate common-rate transfer. Related free quantum automata and their dispersive wave packets have an established literature. [G90](../../../../experiments/G90/G90_result.md) · [Bisio, D’Ariano and Tosini](https://arxiv.org/abs/1212.2839)

## Checks and replay

The ideal travelling and stationary phases were frozen before evolving the packets. Across 24 width, angle and speed combinations, the largest individual absolute ratio error was 0.000414. Reversing velocity changed the ratio by at most 0.000055. The minimum relative fringe magnitude was 0.907, the largest adjacent phase step was 2.513 radians rounded up, and both tag norms stayed within 9.8×10⁻¹⁵ of unity. Time in layers and frequency in radians/layer are simulator quantities. There was no new empirical fit. [Prospective registration](https://github.com/prabhatg/no-time-physics/issues/77)

Run the following in a fresh copy with Python 3.12, NumPy 2.3.5 and Matplotlib 3.10.8. result.json retains per-arm scores and diagnostics. traces.csv.gz retains all 5,784 complex readings across the 24 arms. The formal checks cover the reduced curvature inequality under its analytic inputs. The trigonometric dispersion, simulation and experiment are outside those proofs.

```sh
sha256sum -c SHA256SUMS
python run.py
python figure.py
lean Curvature.lean
python check_smt.py
sha256sum -c SHA256SUMS
```

Lean 4.14.0 checks the cleared integer numerators and preservation of their ordering. Z3 4.13.3 checks consistency, then excludes a reversal for an arbitrary positive common scale with r²=3 and r>0. Binary figure and compressed trace checksums record this environment. Other platform and font versions may render differently. A replay should apply the frozen numerical gates when comparing across platforms.
