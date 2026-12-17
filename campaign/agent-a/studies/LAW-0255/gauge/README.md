# Hard and soft fields returning in the same periodic volume

**The scalar returns carry most of the stress in this reduction.** The first peak loses about 1.95% of the plateau energy locally on our finest mesh. Much later, gradients account for about 29% of the mean energy. Coherent electromagnetic energy reaches only about 2×10⁻¹⁰ of the plateau. A measured pressure near the matter-like regime alone would hide very different mechanisms.

[Plan](plan.md) · [Extension](extension.md) · [Evolution](sim.cpp) · [Initial modes](run.py) · [Table](table.log) · [Stress](score.log) · [Paths](paths.log) · [Crossings](locations.log)

## What was held fixed

Keep the [previous transverse reduction](../../LAW-0254/gauge/README.md), now in a periodic line of length 2π/k₀ with k₀=.005, k in mI units. Use z=mI t relative to the outer turn of the conservative solution, y=φ/v₀, p=y′, mI=10.78195 GeV, v₀=1180484 GeV and densities divided by G⁴ at G=1500 GeV. With A=c y⁴/4,

    y′=p
    p′=Δy+y³(1−y⁴)/4+c y³E·B−3hp
    B′=curl E,    D′=curl(AE−B)−σE,    E=D−AB.

Both transverse polarizations are present, with no longitudinal flux or free charge density. The two divergences vanish identically by symmetry, including with the transverse Ohmic sink. Use fourth-order centered curl and Laplacian and h=G²/(√3 M mI). Retaining only scalar Hubble friction in a fixed physical box approximates a short window with hΔz below 6×10⁻¹¹. The scalar and gauge fields are fully reciprocal within the reduction. Neither the coordinates nor the preparation derive rulers or clocks from event records.

Launch the mean at y=.1 on the e=1 separatrix with leading friction correction. Initialize harmonics k=j k₀ up to j=m in the table. For each mode allocate the continuum massless three-dimensional scalar shell variance (mI/2πv₀)² [k²−(k−k₀)²]/2. Multiply Gaussian quadratures by the shoulder covariance F=(1−3i/u−3/u²) exp(−iu) at u=−k√8/.1 and by its z derivative for momentum, as in [LAW-0254](../../LAW-0254/run.py). This samples F at the upper edge rather than integrating the strongly varying soft transfer within a shell. Each of the four gauge components has fixed squared amplitude per shell in the rms convention and an independent random phase. The initial summed gauge energy is (mI kmax/G)⁴/(8π²). Match phases on retained modes across cutoff variations. One spatial direction with this radial weight does not capture angular mode coupling. This is a classical seeded response. Changing the volume also changes the stochastic modes. There is no interacting vacuum subtraction, quantum entanglement dynamics or guarantee of high occupancy.

## A stress diagnostic independent of the phase of a single site

Write K=16〈p²〉, Dg=−16〈yΔy〉, U=〈(1−y⁴)²〉, R=16〈E²+B²〉 and M₁=32〈yp〉. Brackets average over space. Let Q′=32σ〈E²〉. The total K+Dg+U+R+Q loses 6hK per unit z. Self-adjointness of the lattice curl gives

    R′+Q′ = −32c〈y³p E·B〉.

Even before averaging spatially the pump part plus dissipation is bounded by r times local field energy for r>0 and (c y³p)²≤r(r+2σ). Complete the square componentwise. The omitted spatial divergence cancels globally. The scalar trace Θ=4U−2K+2Dg, with electromagnetic trace zero. A useful additional identity follows by differentiating M₁ and eliminating K−Dg,

    Θ = 4(1−〈y⁸〉) − M₁′ − 3h M₁ + 32c〈y⁴ E·B〉.

The y⁴ term in the potential cancels exactly. Thus, while endpoint and gauge contributions stay small in an average, a radiation-like interval requires a mean eighth moment near one. This statement needs no separation into particles and oscillons. The trace here uses the continuum isotropic pressure prescription with discrete gradient energy. The line is anisotropic and has a preferred axis. No unique microscopic equation of state follows. In particular, a distribution of kinetic, gradient and vacuum energies need not be identifiable from its trace.

[Lean](Return.lean) checks eleven algebraic implications and [Z3](check.py) gives four exclusions and four witnesses. Arb checks constants and bounds the separatrix area by interval summation with 16,384 cells on each leg at 128 and 192 bits. The evolution, virial measurement and crossing claims are numerical. The maximum integrated trace residual against the separate virial terms stays below 5×10⁻¹⁰ in plateau units times z.

## Early and late results

The [after-score curvature test](extension.md) fixes the site at the first sampled positive spatial maximum reaching .25 after z=20. Let κ=−Δy/p there. The local mechanical energy 16p²+(1−y⁴)² changes at rate −32κp² if curvature alone supplies work. Freezing κ through the first positive return and using the conservative velocities predicts a loss

    32κ [∫(.25 to 2^¼) p dy + ∫(1 to 2^¼) p dy] ≈ 5.733κ.

The factor lies between 5.731 and 5.735. We compare against one minus mechanical energy at the first sampled downward crossing through one, including any earlier change. For seed 255 on 3072 sites, κ=.00340094, predicted .019498 and measured .019467. Across all ten cases the measured-to-predicted ratios span .978–1.017 to rounding. This tests a useful local estimate. It is neither a selection-free validation nor a statement about where the lost energy goes.

| Sites, seed 255 | First .8 | First −.8 | Downward loss | Late mean Θ | Peak (R+Q) / R₀ | Upper-half velocity power |
|---|---:|---:|---:|---:|---:|---:|
| 1024 | 558.59 | 654.65 | .01919 | .7959 | 19.35 | .384 |
| 2048 | 558.56 | 654.41 | .01938 | .7253 | 14.44 | .147 |
| 3072 | 558.63 | 654.36 | .01947 | .7234 | 14.67 | .068 |

Here late means the integrated average from the last stored point before 900 through 1000. Sampled unweighted means in table.log differ slightly. At 3072 sites the late mean eighth moment is .81963. Effective w≈.092 by taking (1−mean Θ)/3 at unit energy. The late trace is far too large for the proposed radiation criterion. Seed 256 at 1024 sites gives first .8 by 487.68 and mean Θ=.862. The .02 cutoff alone delays seed 255 to 612.14. Halving the box at a similar mesh spacing delays that seed to 755.96 and gives late Θ=1.127. Neither the pressure nor arrival time is universal.

Require a fresh |y|<.4 observation after z=10 before each |y|>.8 event. On the finest grid 94.0% of sites show three or more such returns. About 22.5% later show the sign opposite to their first crossing. These are local excursions. Passing waves count too, so they do not measure a trapped object lifetime. At the end, the finest gauge energy is 2.031×10⁻¹⁰, on an initial 1.385×10⁻¹¹. Absolute local pump work integrated in space and time is 1.074×10⁻⁹ compared to signed work 1.893×10⁻¹⁰. The c=0 control has no gain. Constant σ=.03 captures 1.498×10⁻¹¹ as Q, mostly from the initial energy. Even doubling the cutoff leaves the largest sampled R+Q below 1.36×10⁻⁹, over four million times below .00569. No extrapolation of this separation to the late cosmos is justified.

## Failed convergence gates and replay

The first large arrival passes the 5% comparison. Final Θ at the two finest meshes differs by .210 and peak gain by .229 initial gauge units. Those pointwise comparisons fail the .1 goal despite agreement of some integrated moments. Halving the nominal cap on 1024 sites changes the peak by .24 initial gauge units. Absolute energy drift stays below 1.2×10⁻⁹ but can exceed the gauge energy, so separately monitor signed work. The gauge balance residual relative to R₀ stays below 5.4×10⁻¹⁰. Large velocity power above half Nyquist, discrete dispersion and deterministic sensitivity limit physical interpretation. The approximate launch, assumed conductivity, missing transverse modes and short window all matter. No thermal bath, entropy, handedness preference, particle abundance or baryon yield is established.

Run bash replay.sh or bash replay.sh --skip-lean with an x86-64-v3 host and parent dependencies. The script generates the DOP853 update, evolves with hand-limited steps and regenerates the summary logs. The temporary full trajectories are reduced to every twelfth stored row of selected cases plus endpoints, with 128 selected site histories per listed case. In score.log, switch is the opposite-sign fraction and firstPulse is the latest first hit across sites. Locations are lattice indices. Replaying also reconstructs full arrays before reduction. The [table](table.log) includes maxima over solver steps and [score](score.log) includes integrated stress averages. No empirical likelihood or validated ODE error bound is assigned.
