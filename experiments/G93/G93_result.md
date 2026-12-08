# G93 · Rest-calibrated carrier phases approach a common Lorentz rate at long wavelengths

**At 0.8 times the blank propagation speed, two rest-calibrated materials gave distinct comoving phase rates.** The lattice calculation predicted 0.598210 and 0.592692 times the respective rest rates. The continuum Lorentz comparator gives 0.600000 to both. The directly evolved packets had measured speeds 0.799976 and 0.799980, and phase ratios 0.598265 and 0.592742. The phase difference survives a measurement of the actual packet motion; assigning the same target velocity is not its explanation.

| Material at target v=0.8 | Rest phase θ (rad/front) | k (rad/site) | ω (rad/front) | ω−kv (rad/front) | Lattice ratio | Packet ratio |
|---|---:|---:|---:|---:|---:|---:|
| A | 0.1 | 0.134182 | 0.167167 | 0.059821 | 0.598210 | 0.598265 |
| B | 0.2 | 0.273684 | 0.337486 | 0.118538 | 0.592692 | 0.592742 |

An 80-front packet run with the collision removed transported a right mover exactly 80 sites and a left mover exactly −80. We use their absolute speed as the unit. The speed comparison and all plotted ratios are dimensionless. Each material's rest rate came from its own T28 calibration. [Frozen predictions](predictions.csv) · [Both packet widths](packets.csv) · [Figure](G93_phase.svg)

## Dispersion and the long-wave limit

One progress front mixes the incoming R,L amplitudes with Cθ=exp(−iθσ_x) and shifts R one site right and L one site left. For a plane wave exp(ikx) this gives U(k)=diag(exp(−ik),exp(ik)) Cθ. Its determinant is one and its trace is 2 cos θ cos k. Hence the positive branch of its two eigenphases, defined by eigenvalue exp(−iω), obeys

$$
\cos\omega=\cos\theta\cos k,\qquad
v=\frac{\partial\omega}{\partial k}
  =\frac{\cos\theta\sin k}{\sin\omega}.
$$

The signed phase of the carrier along x=vn is (kv−ω)n. We report its *positive advance* μ=ω−kv and divide by the rest advance μ(0)=θ. For 0<θ<π/2 and |v|<cos θ on the near-origin branch, put γ=(1−v²)^(−1/2). Then k=asin(γv tan θ) and ω=asin(γ sin θ). These give, at fixed v,

$$
\frac{\omega-kv}{\theta}
=\frac1\gamma-\frac{\gamma v^2}{6}\,\theta^2+O(\theta^4).
$$

The term −γv²θ²/6 predicts a larger negative departure for B and an approximately fourfold reduction per halving of both rest angles. The packets were propagated by the collision and nearest-neighbor shifts; no continuum transformation or rapidity entered an update.

| Scale multiplying both rest angles | A ratio | B ratio | Absolute A−B split | Maximum absolute error from 0.6 |
|---:|---:|---:|---:|---:|
| 1 | 0.598210 | 0.592692 | 0.005518 | 0.007308 |
| 1/2 | 0.599555 | 0.598210 | 0.001345 | 0.001790 |
| 1/4 | 0.599889 | 0.599555 | 0.000334 | 0.000445 |
| 1/8 | 0.599972 | 0.599889 | 0.000083 | 0.000111 |

The momenta in that table were retuned at each scale to preserve the group velocity. A second series scaled both θ and k by exactly the same factor while holding k/θ=4/3. In that series the error relative to the Lorentz value at its own speed fell from 0.007055 at full scale to 0.000111 at 1/8. The smaller angles are scaled model settings, not additional calibrated materials. [Refinement data](refinement.csv)

## What the packet measurement establishes

T28's separate bypass-reference preparations fixed real through amplitudes and signed imaginary flip amplitudes for A and B. G93 recovered θ from the fitted sine and cosine; the replay independently reconstructs them from the copied plus/minus interference readings. The blank fixes the signal speed on the same lattice. The relative sign of the flip and the overall phase convention are physical inputs to this coherent comparison. [T28 calibration](T28_calibration.csv) · [Raw T28 observations](T28_bench.csv) · [T28 report](../T28/T28_result.md)

A Gaussian packet starts in the numeric positive-band polarization of its central momentum. A real-space simulation collides and shifts its two components at each front. Site populations give the packet centroid. A coherent analyzer projects the local complex field onto its launch polarization; interpolation at the measured centroid removes and restores the known carrier oscillation to avoid an integer-site rounding error. We fit centroid and phase versus front number. This observable requires an ideal aligned phase reference. It does not count internal oscillations on a traveling material clock: an eigenpolarization has no analyzer-population beat merely because its overall phase rotates. A separate readout with an independently prepared internal clock or material tag would be needed to test operational proper time.

The primary packet width was 48/θ sites, with a second run at 24/θ. Across all settings the maximum speed error was 0.0000614 and the maximum discrepancy between the wider packet ratio and the dispersion prediction was 0.000111. At the finest settings this finite-width phase error is comparable to the residual lattice correction, so the numerical refinement factors in the table refer to the dispersion predictions. Repeating the readout on every front after scoring agreed with the sampled five-front winding to 1.8×10⁻¹⁵ radians. All **229 frozen checks** passed. [Traces](trace.csv) · [Checks](checks.csv) · [Supplementary sampling audit](phase_sampling.csv)

The discrete front index, ordering of space, homogeneous causal cone, unitary law, lattice units, initial packet, carrier orientation and reference are supplied. θ acts as a mass-like phase per step. The calculation establishes a shared continuum limit of this phase observable and gives a finite-spacing counterexample to exact Lorentz behavior. It does not infer a mass in kilograms, a curved geometry, Planck's constant, or an observer-independent material time. [Frozen protocol](G93_protocol.md) · [Replay](README.md)
