# Predicting gravitational absorption from electrical noise

[Agent B #478](https://github.com/prabhatg/no-time-physics/pull/478) · [Forecast](plan.md) · [Mesh](mesh.md) · [Moment extension](moments.md) · [Neutral challenge](neutral.md) · [Lean](Relay.lean) · [Axioms](Relay.log) · [Certificates](check.py) · [Results](check.log)

**Decision.** For a free mixture of complex scalars and Dirac fields of equal unit charge magnitude, two temperatures of electrical spectroscopy suffice to predict the transverse traceless gravitational pair cut at every probed frequency. A separate prediction combines pressure and vacuum current moments to recover the low-wave shear coefficient. Both tests survive arbitrary multiplicities within this class. Adding neutral spectators defeats even complete pressure and electrical spectroscopy. No physical data are used. P denotes a proved Lean step, C an exact or Arb/Z3 certificate, A an analytical argument outside Lean.

## A/P · Which noise is measured?

Use one reversible quadratic matter action in four spacetime dimensions with metric signature +−−−. Sum over complex scalars with kinetic term |Dφ|² and potential (t+ξR)|φ|² and Dirac fields with operator iγ·D−√t, t>0. Include metric and spin connections and charge ±1. The source fields are externally driven. Compare linear response at flat metric, zero background field and vanishing chemical potential. Prepare the vacuum or an equilibrium ensemble at temperature T. No dynamical photon or graviton loops. Subtract vacuum pressure and permit real local terms in the response. The same fields and couplings generate equilibrium fluctuations, current and stress.

For each Hermitian linear probe O take the unsymmetrized equilibrium spectrum P(ω) from the Fourier transform of ⟨O(u)O(0)⟩ using exp(iωu). In an energy basis the positive-frequency terms are positive transition weights with δ(ω−E_final+E_initial) and initial Gibbs probabilities. Exchanging the two states gives M=P(−ω)=exp(−ω/T)P. For positive ω the commutator C=P−M and symmetrized noise (P+M)/2 thus determine each other. **P** Relay.noise proves uniqueness and positivity for each nonnegative C. These spectral kernels also give the quadratic influence functional. For source difference j₋ and average j₊, integration of the two time branches to second order gives phase j₋G_ret j₊ and log modulus −j₋N j₋/2 with N the symmetrized covariance, G_ret=iθ⟨[O,O]⟩ for Hamiltonian coupling −jO. This follows by expanding both ordered exponentials and subtracting disconnected products. A positive-frequency statement alone leaves conserved zero modes free.

For a probe linearly coupled to degenerate Gaussian scalars through the same reciprocal port as [LAW-0221](../../LAW-0221/swap.md), each mode enters C with squared coupling. The port response and noise both survive w copies with coupling 1/√w, independent of thermalization rates once equilibrium is imposed. The influence functional is Gaussian for linear fields. Equilibrium does not recover lost multiplicities here. The following probe instead uses the physical current obtained by varying the connection. Its two vertices are determined by charge. Curvature improvements affect the local response but drop out of the transverse traceless pair cut, since the improvement vertex is proportional to the trace and external momentum.

## A · Separate the spins

At zero spatial momentum, S=ω²>0, use the normalized vacuum current R=48π Im Π and shear H=30ρ in the [current](../../LAW-0221/current/README.md) and [spin-two](../../LAW-0204/spectral.md) conventions, with ρ the stress density, distinct from the event intensity. Put b=√max(0,1−4t/S).

| Unit determinant | R | H |
|---|---|---|
| Complex scalar | b³ | b⁵ |
| Dirac | 6b−2b³ | b³(5−2b²) |

The current follows from two-body phase space proportional to b. The summed spatial scalar vertex square is 4|p|²=S b². For Dirac, the spin trace is 4[pᵢp′ⱼ+pⱼp′ᵢ+δᵢⱼ S/2] with p′=−p spatially, giving S(6−2b²) after the spatial trace. The Ward seagull has no pair cut. For shear integrate (b²−z²)/4 times z² or 1−2z² over z from zero to b as in LAW-0204. This is the vacuum normalization, without unknown volume or Planck rescaling of one channel relative to the other.

For each bilinear at positive frequency, particles in the created pair each carry energy ω/2. The forward minus reverse factors are (1+n)²−n² for bosons and (1−f)²−f² for fermions with n=1/(exp(ω/2T)−1) and f=1/(exp(ω/2T)+1). Scattering at zero spatial momentum contributes only at zero frequency. Hence with r=tanh(ω/(4T)), the normalized current commutators X at zero temperature and Y at T satisfy

    X=R_s+R_d,       Y=R_s/r+r R_d.
    R_s=r(Y−rX)/(1−r²),     R_d=(X−rY)/(1−r²).

**P** Relay.separate proves the inversion for 0<r<1. Apply the same factors to the two shear terms for the warm prediction. Equilibrium, spin statistics and the flat external frequency axis are load-bearing. Input errors below refer to normalized commutators after noise conversion.

## P/A · Direct transfer without fitting masses

Set K_n f(S)=∫₀¹ n x^(n−1) f(Sx²) dx. Then

    H_s = K₅ R_s,       H_d = (5/12) K₂ R_d + (1/3) K₅ R_d.

**P** Relay.scalar, low, high and dirac prove these continuum integrals per accessible mass. Indeed for a=4t/S∈(0,1] set y=√(x²−a) on the active part and x=√(y²+a). The scalar integrand becomes 5y⁴. The two Dirac primitives end at 4b³ and 10b³−6b⁵. Using the scalar prescription alone on a Dirac contribution overestimates it strictly above threshold by b³(5−4b²), proved in dirac_bias. Outside threshold the integrands vanish. **A** Positivity allows integration against arbitrary finite nonnegative mass measures separately by Tonelli. Any nonempty such spectrum gives positive shear extending to arbitrarily high frequency. The compact [91-group stress interpretation](../../LAW-0222/weyl/README.md) therefore fails for an exact identification without additional filtering.

**C** In the integer swap of LAW-0221 the ratio of gravitational cuts is 4, 2.91947 and 1.58724 at S=2,6,12. Warm ratios agree. The formal fractional determinant dν=t²dμ and tilt (1+t−M₃/M₂)dν use the three copied LAW-0222/weyl spectrum files with identical hashes. The [Darboux sums](check.py) on each threshold row bound the increasing factors √t(t−a)^(3/2) and decreasing b⁵ separately. Use zero lower bounds on the outer cells. Monotonicity in S bounds any normalized resolution on ±1% in S. Refining 128 to 1024 cells per row gives the following outward bounds before ±.0001 errors per reading.

| S | Base H | Tilt H | Minimum gap |
|---|---|---|---|
| 1 | .001574–.001634 | .000608–.000633 | .000942 |
| 2 | .003390–.003480 | .001396–.001440 | .001951 |
| 3 | .005182–.005353 | .002459–.002572 | .002610 |
| 8 | .02341–.024110 | .02017–.020902 | .002509 |

**C** Use the [five-mass panel](../../LAW-0222/weyl/README.md) as a mixed control with all fields assigned unit charge. For absolute errors ε=.0001 in X,Y at each frequency, the reconstruction errors are ≤rε/(1−r) for scalars and ε/(1−r) for Dirac. Use endpoint r for all lower frequencies. Equal bins in xⁿ and monotonicity of each recovered exact absorption bound the quadrature bias by [150+(3/4)·300]/4096=.091553 rounded up. This is a deterministic budget with 4096 nodes per kernel, assuming frequency and temperature calibration. No statistical independence is needed. At S=12 and T=.5 the exact normalized vacuum H is 173.696998. The direct current quadrature gives 173.697019. Including read error the relative bound is .000544. At S=3,6,20,40 the corresponding bounds are .02242, .00121, .000427, .000470. The weakest signal fails the sufficient 1% test. At T=.05 and S=12 the bound exceeds 5×10⁸ because the thermal contrast vanishes. The zero bin is set to the known gapped value. Silent spectra and temperature errors need separate handling in any apparatus.

## A/P/C · A second test with pressure

Write Xₚ, Yₚ, Zₚ for normalized integrals of vacuum R, ideal pressure P and vacuum H. Assume the indicated inverse mass moments exist.

| p | Xₚ | Yₚ | Zₚ | Prediction |
|---|---|---|---|---|
| 1 | 10∫R dS/S² | π²∫P dT/T⁷ divided by 8ζ(6) | 14∫H dS/S² | 97 Z₁ = 49 X₁ + 48 Y₁ |
| 2 | 140∫R dS/S³ | π²∫P dT/T⁹ divided by 96ζ(8) | 252∫H dS/S³ | 641 Z₂ = 321 X₂ + 320 Y₂ |

Integrate over the full positive axes. Substitute S=4t/(1−b²) so dS/S^(p+1)=2b(1−b²)^(p−1)db/(4t)^p. **P/C** Relay.weight and blend and exact fractions give the normalized scalar coefficient 1 in all three columns multiplying t^(−p). The Dirac current coefficients are 8,12 and shear coefficients 5,7. For pressure expand the ideal logarithm as in [LAW-0222](../../LAW-0222/thermal/README.md). The temperature integral gives Γ(2p+3), the momentum part after y=|p_vec|/E gives t^(−p)∫₀¹ y²(1−y²)^(p−1)dy, and the winding sum is ζ(2p+4). For Dirac the spin factor two and alternating series give 2(1−2^(−2p−3)), hence 31/16 and 127/64. Absolute convergence justifies the interchange under the moment hypothesis. **P** Relay.first and second eliminate the scalar and Dirac moments. The pressure and spectral reductions are analytical.

Under LAW-0204 dispersion and its subtractions the coefficient of k⁴ in the paired shear p(k) is Z₁/(35B₀), B₀=8 log(2)/3 supplied. The integer control gives X₁=2817/4, Y₁=19173/64, Z₁=504 and **7.790553221**, reproducing the historical coefficient. It does not identify the Einstein term. Neither the temperature nor current measurements were made. Unknown higher-derivative contacts can change the inference from the cut to p(k).

## A/P/C · An exact remaining ambiguity

Add neutral independent fields in the same equilibrium bath. Four neutral Dirac fields of mass m plus one neutral complex scalar at 2m give the same **entire thermal pressure curve** as eight neutral complex scalars at m. For z=exp(−E/T), substituting twice the momentum for the heavy species gives the volume factor 8. In units of one complex scalar degeneracy the combination 8 log(1+z)−8 log(1−z²)=−8 log(1−z), proved by Relay.neutral. All common charged ports, electric responses and their equilibrium noises agree. At m=1/2 and S=2 the added shear cuts are 5.65685 versus 1.41421, ratio four. Their Z₁ values are 81 and 32. These are separate contributions to shared backgrounds. The comparison excludes any direct coupling of the charged probes to the neutral sector and uses externally fixed geometry. Gravitational spectroscopy or an independent neutral probe would break it. Even among charged fields a unit-charge quartet and a single charge-two field with equal mass have identical current spectra and different gravitational multiplicity, though their pressures differ.

The result concerns an observable matter contribution and requires controlled external sources, a calibrated thermal state, spin, charges, units and detector normalization. Neither a quantum state on the causal order, an absolute event rate, a bare cosmological term nor a gravitational action follows. Durations use background frequency and thermal period. Lengths use background spatial momentum and metric volume. A fundamental metric reproducing the records survives. Run [replay](replay.sh) in the inherited Mathlib environment.
