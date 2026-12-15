# What do the terminal labels determine?

Run `bash replay.sh`. [Design](design.md) was written before the packet scores. [Extension](extension.md) adds film hypotheses, a periodic regulator and a radiation calculation after seeing those scores. These are conditional experiments on the sheet and bulk model, with a separate comparison to the older film. No interacting real-time samples enter. The line beams use free bands, the static reader includes one polarization insertion, and the radiating probe follows a prescribed orbit. Only the radiation calculation uses a dynamical quantum field coupled to the probe history.

## Time — two latches compete

Use a coherent pair of levels per arm. In the bright and dark basis the Hamiltonian is (g X⊗I + w I⊗X)/2 for carrier and photon gaps g,w. Prepare both bright. With D the dark projector, the three jump effects are .4 D⊗I, .4 I⊗D and .08 I. For L=−iH−ΣE/2 solve L R + R L†=−ρ₀. Each probability tr(E R) integrates the first jump with backreaction and no external stop. Uniform loss makes survival decay. A common factor on H and every rate divides R by that factor, leaving the labels unchanged.

Use the [joint film thresholds](../../LAW-0182-joint/matrix.log) as if a filter could isolate them. The carrier gap uses rest subtraction in quadrature and equals the A value. The photon uses a coherent vacuum reference. The free hypothesis changes the field gap alone to 2 asinh(√j/2) for j=1,2. These preparations and filters are assumptions. In particular, a threshold could be a continuum.

| Field wins minus carrier wins per attempt | A | B | Free |
|---|---:|---:|---:|
| Axial | 0 | .087581 | .088286 |
| Diagonal | 0 | .064591 | .066306 |

With calibrated rates and total absolute error below .04379 on the axial difference, zero versus a result above .04379 distinguishes A from the specified B prediction using the midpoint. B versus free needs error below .000352. A 10% high field drain alone moves axial A to .028557. Loss probabilities at nominal rates are .23223, .22125, .22114 axially. [Z3](guards.log) checks the real and imaginary matrix equations with decimal gap inputs including a rounded free value.

On the new sheet choose p=.6,1.2 in each arm and normal k=0, using positive energies √(m²+v²p²) and p. At v=.8 and 1 the asymmetries are .132689 and .003830 at m=.1, then .126674 and 0 at m=0. Even equal limiting speeds can give unequal clocks. [Full race](extra.log)

## Distance — another instrument with no timer

Let s be the source, d its translation by R, and γ=.25. Set S_R(t)=⟨d|exp(−iEt)|s⟩ with the normalized spectral weights in [design](design.md). For an absorber γ|d⟩⟨d| and loss λI, the no-click amplitude at d solves

    a_R = f_R − γ/2 (f_0 * a_R),   f_R = exp(−λt/2) S_R.

The convolution is causal. Pλ=γ∫|a_R|²dt counts hits, 1−Pλ losses. Log ratio D=ln(P.05/P.10)/.05 averages the conditional mean hit delay over that interval of loss rates, since the scalar loss commutes with the rest. This favors early hits. Calibration gives 16(D_R−D_0)/(D_16−D_0). Finite aperture tails can overlap before flight. These clicks measure neither a sharp front nor the fastest signal.

| Held-out range | 24 | 32 |
|---|---:|---:|
| Bulk light, normal modes retained | 27.707 | 39.452 |
| Light k=0 or massless sheet v=1 | 27.578 | 39.170 |
| Sheet m=.1, v=.8 | 27.954 | 39.925 |
| Sheet m=.1, v=1 | 27.596 | 39.204 |
| Static m=.1, v=.8 | 23.996 | 31.994 |

All packet readers miss the frozen 10% range test. The two coincident readers have exactly equal free kernels. Normal leakage alone cuts the photon hit probability at 32 from .19369 to .09200 at λ=.05. Reflections (19.2,±25.6) are identical by the beam rotation rule. A spectator shear g_xy=.5 assigns squared lengths 1024±491.52 without changing that rule. If the same shear had to control isotropic propagation, the reflection comparison could instead challenge it.

For the static work take the parity-even sheet insertion Π₀₀=p²/π ∫₀¹ h dy/√(m²+v²p²h), h=y(1−y). Expand 1/(2Kp+Π₀₀) once. The planar inverse transform of 1/√(p²+M²) is exp(−MR)/(2πR). At R>0 the interaction magnitude is

    V(R)=[1−∫₀¹ √h exp(−mR/(v√h)) dy/(2πKv)]/(4πKR).

Read 16 V(16)/V(R). The massless correction is a constant factor 1−1/(16Kv), invisible to this calibration. No resummation or finite-m density is assumed.

[Packet log](measure.log) checks a finite direct generator and total probability. Causal trapezoids with FFT padding to at least four times the integration window are numerical approximations. The t>640 hit tail is bounded by exp(−32) from survival. Refining momenta and halving steps changes probabilities by at most .000095 and fractional ranges by .000050. These are convergence diagnostics.

### Off-plane challenge

A separate periodic lattice control uses d=4Σ sin²(k_i/2), photon proxy energy √d and weights proportional to d, a sum over gradient channels. H is a compact circumference, **not** a plate separation. Axial 6 replaces 16. Static G is the inverse transform of 1/d omitting zero. Read 12/[1+(G(r)−G(12))/(G(6)−G(12))]. A separate supplied bending energy Σ(Δu)²/2 under opposite point forces gives compliance 2[J(0)−J(r)], J the transform of 1/d² omitting zero. Normalize compliance to its axial 6 value.

| (4,±4,2), L=64 | Static | Mechanical | Photon | Carrier |
|---|---:|---:|---:|---|
| H=8 | 5.829 | 5.588 | 12.142 | unreachable |
| H=32 | 6.054 | 5.927 | 12.107 | unreachable |

Photon acceptance at H=32 is only .000570 at λ=.05. L=32 gives 11.356. The flight failure survives the size and step checks. Both reflections are checked numerically. The same unused shear gives 52 and 20. The isolated sheet forbids a carrier click there. No larger grounded-film result follows from periodic boundaries.

## Interference — two different readouts

1. Prepare equal photon paths at p=.3,.6. A sheet hit at λ=.05 triggers a projection back onto the original normal mode followed by a balanced recombiner. For normal averages Z_j=⟨exp(−iω_j t)⟩ and hit density b, set S=∫b(|Z₁|²+|Z₂|²)/2 and C=∫b Z₁ Z₂*. Outputs (S±Re C)/2, rejection ∫b−S and loss 1−∫b exhaust the launch. At m=.1, v=.8, R=32 these are .019930, .022981, .088208 and .868881. Conditional visibility |C|/S=.255806 hides an incident modulation of .010977. A constant efficiency multiplying hits cannot explain S at both 16 and 32 within .0001. A distance-dependent mask and a phase randomizer with first moment C/S can reproduce all these counts. A shared lapse, including the photon and rates, cancels by changing integration variable.
2. Launch a separate charged interferometer only on a sheet hit at R=16 (.365207 probability, same m,v). Use x=t/2, y=±sin²(πt/8), z=0 from 0 to 8 with matching endpoints and velocities and common continuation. Guidance and splitting are supplied. For a Gaussian Maxwell vacuum the difference of conserved currents forms a closed Wilson contour. Each transverse mode is a driven oscillator. Its displacement difference is iq J_T exp(−k²/8)/√(2Kk), where J integrates the difference of velocities weighted on each path by exp[i(kt−k·r)]. Smearing is a physical input. The coherent-state overlap magnitude is exp(−q²χ) with χ=∫d³k exp(−k²/4)|J_T|²/[4Kk(2π)³]. Reflection cancels the relative self phase for symmetric drives. [Quadrature](wilson.log) to k=10 gives χ=.009739417 at both orders. The tail is below 3×10⁻¹¹ using |J|≤16.

Tracing radiation gives V=.990308 and .961791 at q=1,2, incident modulation .361667 and .351253. The normalized symmetric and antisymmetric combinations of the two radiation states yield probabilities (1±V)/2 conditional on launch. Each has unit fringe with opposite sign. Correcting by the recorded sign restores the accepted fringe, with .634793 loss unchanged. This requires an ideal collective radiation measurement. No autonomous eraser or recoil calculation has been demonstrated.

**Emergence verdict.** Race labels and detector records order events but use input Hamiltonians, rates and a continuous evolution parameter. Static ratios need no timing record, yet require marked axes, interactions and calibrations. The radiation readout additionally uses prescribed lengths and durations. A fundamental metric generating the same records remains possible in all three tests.
