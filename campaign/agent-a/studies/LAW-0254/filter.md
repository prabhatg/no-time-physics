# A return-time prediction from the shape of the pulse

[Plan](plan.md) · [First pass](pulse/README.md) · [Solver](run.py) · [Follow-up](follow.py) · [Held cases](held.log) · [Algebra](Return.lean) · [Intervals](check.log)

## From local work to a delay map

Use proper Jordan units z=mI t, spatial coordinates mI x, y=φ/v₀, p=y′, κ=k_phys/mI, mi denoted mI=10.7819495619 GeV and v₀=1180484.28888 GeV. Keep the late part of the [calibrated potential](../LAW-0253/dynamics.md) with G=1500 GeV, mI²v₀²=32G⁴. In a short flat patch the effective scalar equation and local mechanical energy in G⁴ units are

    p′=Δy + y³(1−y⁴)/4 − g p
    e=16p²+(1−y⁴)²,       e′=32p Δy−32g p²
    g=3H/mI+γy⁶,           γ=mI²/(64πv₀²).

Take H=G²/(√3 M), M=2.435×10¹⁸ GeV. This first model includes the optimistic decay of LAW-0253. The [3D gauge calculation](hard/README.md) instead evolves the hard current without that width. Expansion and spatial redshifting are negligible at this accuracy over 400 units of z. We retain friction because the minute homogeneous loss sets the return energy. The omitted background change is O(HΔt). The model supplies a growing branch, direction of dissipation and vacuum state.

Let Y be the conservative excursion of e=1 with outer turn 2^(1/4) at z=0. Then p=±Y²√(2−Y⁴)/4. Write I=∫p² dz over the complete pulse and J=∫Y⁶p² dz. Substituting Y⁴/2 gives I=2^(5/4)Beta(3/4,3/2)/8=.28496738 and J=2^(11/4)Beta(9/4,3/2)/8=.19089860. Leading homogeneous loss is 32(3HI/mI+γJ)=3.88813×10⁻¹². The pulse carries integrated trace deficit 96I≈27.35687 for a uniform conservative excursion.

For a spatial delay with the sign convention y=Y(z+ξ), a constant ξ is an invisible translation. For slow variations the first-order energy change is 32I Δξ. Equivalently for a scalar linear perturbation D the derivative of pD′−p′D is −κ²pD. The incoming time-shift mode has D≈pξ. This is an asymptotic expansion in the long-wave limit. The [independent interval attack](pulse/README.md) treats the transfer at finite momentum.

On the incoming shoulder Y≈−√8/τ with τ<0 and dτ/dz=1. Neglect the far smaller Y⁷ term there. Then D″+(κ²−6/τ²)D=0. Its positive-frequency factor relative to massless vacuum is

    F=(1−3i/u−3/u²)exp(−iu),      u=κτ.

Use F and its derivative, with both quadratures drawn from the same pair of Gaussian coordinates. In a box of dimensionless volume V, each Fourier coefficient has initial massless variance (mI/v₀)²/(2κV). The growing part gives rms delay per logarithmic interval 3mI/(2πv₀√8 κ). Thus the impulse spectrum in rms units per log κ is A κ with A=32I×3mI/(2πv₀√8)=1.40597825×10⁻⁵. This is the origin of the large contrast despite small seed energy. A squeezed incoming state changes the coefficient. An absolute translation does not.

## Outgoing filter and a closed moment

On the outgoing shoulder Y≈√8/t with t=z+offset>0. Match energy perturbation δe=32(pD′−p′D) to D∝t³ at small κt. Retain the growing solution

    D/Y = −δe t⁴ W(κt)/1280,      W(u)=15 j₂(u)/u².

Here j₂ is the spherical Bessel function. The decaying translation and subleading finite-pulse terms are omitted. Matching t to the orbit at Y=.1 gives offset √8/.1 minus the time of flight from .1 to the outer turn. This uses the potential alone.

In three flat spatial dimensions W is the transform of 15(1−r²/t²)₊/(8πt³). Applying its Laplacian to the delay convolution gives 15/t² times the difference of surface and volume means, because the radial derivative jumps at the sphere. In particular

    D/Y = −(3I/8)t² [mean_surface ξ − mean_ball ξ].

This relation is insensitive to the unknown additive phase and probes a neighborhood at a finite propagation radius. It assumes a Euclidean spatial measure, a field speed and proper time. It provides a potential link to records of crossings, with no derivation of that geometry from order. Independent period readings alone do not give the surface contrast.

The broad-band linear variance has a simple analytical normalization. Set M₀=∫uW² du, M₁=∫uW′² du over the positive half-line. The equation uW″+6W′+uW=0 implies

    [u²(W²+W′²)]′=2u(W²−5W′²)
    [uWW′+5W²/2]′=u(W′²−W²).

W(0)=1, W′(0)=0 and both decay as O(u⁻³) at infinity. Integration gives M₀=5M₁ and M₀−M₁=5/2. Therefore

    rms(D/Y) = A √(25/8) t³/1280 ≈ 1.94175148×10⁻⁸ t³.

The .25 threshold is at t=234.377. A factor two in initial growing amplitude moves that scale to 186.03 or 295.30. This is a prediction of the leading similarity model, extrapolated over 0<κ<∞. It is neither a continuum quantum stress calculation nor a proof of nonlinear breakup. The numerical test uses only realized finite modes. At late times even the mean Y receives a cubic correction proportional to 3Y〈D²〉 plus skewness. A 25% threshold is an operational marker, not a thermalization criterion.

## Tests and failures

[Primary grid](grid.log) used orders two and four for the Laplacian and DOP853 in time. Each retained ±k pair has two independent complex Gaussian coordinates with conjugate symmetry. The normalized lattice symbol is used in the initial modes and linear prediction. The central physical cutoff is .02, fundamental .005, y_launch=.1. The starting velocity subtracts the first-order prelaunch homogeneous loss. There is no scalar reset at the turn. The energy ledger uses periodic summation by parts with D_grad=−16〈yΔy〉, dissipated work and Hubble loss. The crossing near y=.10 uses the first site as trigger. Slight offsets of the sampled mean are retained.

| Check | Result |
|---|---|
| Three central seeds, 32³ | Measured rms energy contrast 1.765–1.9223×10⁻⁷, 45,000–49,500 times homogeneous loss |
| Impulse map | Spatial correlation >.99995 on those seeds, amplitudes about 1.7% below prediction |
| Grid refinement | Impulse rms change below .1% from 24³ to 32³. Changing launch to .06 or halving temporal scale has little effect |
| Local energy above barrier | 49.27–52.02% at first return section for 32³ |
| Actual sign changes | Zero in these three runs by 250. The 1% test fails. Gradients continue to redistribute energy |
| Dispersion ≥25% | First sampled 238.81–249.82. The null stays homogeneous. The tenfold seed reaches it by 121.34 |
| Volume and cutoff | Doubling box side at fixed 32³ gives 234.76. Doubling cutoff alone gives 238.78. Finite-volume variation matters |

[Held forecast](held.md) used seeds 300–307, fundamental .004, cutoff .028, 24³, launch .08. For each realization use its initial long-wave quadrature and the analytic transfer above to predict its first 25% marker. No coefficients were fit on earlier seeds. The prediction consumes the same Gaussian amplitudes as the nonlinear code, so this tests evolution conditional on preparation. All eight hits lie within .8% of the numerical marker against the 2% gate. First sampled markers have up to about one z unit of cadence uncertainty. By z=330 six of eight have reached 1% negative sites. High-frequency tails outside half axial Nyquist reach .53% of nonconstant field power and 5.90% of momentum power. The later map needs more resolution.

[Follow-up](follow.log) and [spectra](spectrum.log) show the limits. At 24³, z=250, the first four shells have field–momentum correlations .995, .972, .214, −.782. A free massless basis gives n+1/2 from (|p_k|²/κ+κ|y_k|²)V(v₀/mI)²/2, ranging from 2.8×10⁸ to 5.2×10¹⁰ on those shells. This large squeezing supports a classical growing-mode test. Tachyonic modes have no unique particle basis. The massless half-quantum energy over the retained band is ~2.55×10⁻¹⁸ G⁴. We report raw classical stress and this subtraction scale. Interacting UV counterterms, unrepresented vacuum modes and decoherence are unresolved. At z=500 the 12³ and 16³ snapshots disagree in 1+w by a factor ~1.74. Gradients around returning peaks require a lattice resolving mI itself. No late convergence, oscillon lifetime, equilibrium or renormalized stress is inferred.
