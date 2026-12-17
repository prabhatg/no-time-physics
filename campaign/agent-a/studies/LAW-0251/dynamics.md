# A local exit with electric memory

[Plan](plan.md) · [Grid](grid.md) · [Parent](parent.cpp) · [Solver](mixed.cpp) · [Table](grid.log) · [Trajectories](samples.csv) · [Endpoints](last.csv) · [Plasma](visible.log) · [Late continuation](tail.log)

## Shared equations

Use a spatially flat expanding 3+1 FLRW metric (−+++), periodic spatial averages, ℏ=c=1 and Jordan proper time. The action density divided by √−g contains

    M²(R+R²/(6m²))/2 − (∂φ)²/2 − A(1−φ²/(4M²))²
    − (X₁²+X₂²)/4 − φ(X₁ X̃₁−X₂ X̃₂)/(4f)
    + Σ ψ̄ᵢ iγ·(∇+igAᵢ) ψᵢ .

X are field strengths. The charge basis has strengths (X₁±X₂)/√2. The axial coupling becomes −φ F₊ F̃₋/(2f). Each species carries just one vector charge g=.3. There is no visible portal in this action. We replace the quantum fermion current by a causal response to test necessary behavior. Current and heat equations are additional constitutive assumptions. The anomaly is tested separately. The Planck scale M=2.435×10¹⁸ GeV, pole m=5 meV, A=1500⁴ GeV⁴ and f/M=r follow the protocol. The scalaron produces an attractive potential −G_N M₁M₂ exp(−mR)/(3R) in the linear unscreened point-source limit, absent at zero source. Matter and light share the metric. Nonlinear inhomogeneous gravity and the origin of M remain open.

Use x=mt, q=φ/(2M), l=q′, Y=R/(3m²), V=Y′, h=H/m and N=ln a. Densities below are in 3M²m². U=u²(1−q²)², u²=A/(3M²m²), K=2l²/3. Bath b includes gauge, drift and deposited energy Q. Write Fₜ for the bath trace. Initial q=10⁻¹⁶, l=uq(√21−3)/2, Y=4u², V=N=b=0. On the positive constraint branch,

    (1+Y)h²+hV=K+U+b+Y²/4,     N′=h,
    Y″+3hY′+Y=4U−2K+Fₜ,
    l′=3u²q(1−q²)−3hl−3W/(2r),    b′=2lW/r−h(4b−Fₜ).

First loss of acceleration is Y/2<h². At q=.1 supply a classical finite-band Wigner preparation at its explicit positive energy cost. No scalar reset. This is a free Gaussian seed with half-quanta, neither an interacting vacuum calculation nor a regulator-independent continuum result. Comoving k/(m exp 46) spans .003 to 12, physical p=k/(am). The upper boundary is initially 126.36 in these units rounded up. The seed costs 7.96×10⁻⁵² A. The finite start, preferred slicing and comoving band are inputs.

For equal responses, rotate back to the helical eigenbasis and double one spectrum for the second field with reversed helicity. Current J=Ωc satisfies ċ+(2H+ν)c=ΩE. Drift energy c²/2 redshifts as radiation and collisions deposit νc². In rescaled variables with σ=±1, o=Ω/m, n=ν/m,

    z′=pP,   P′=(2σl/r−p)z−o j,   j′=oP−n j,
    (z,P,j) initially (1,−i,0),   w=m⁴p⁴ Δln k/(2π²·3M²m²),
    b=Σ w(|P|²+|z|²+|j|²)/2+Q,   W=Σ w σ Re(z P*),
    Q′=n Σ w |j|²−h(4Q−Fₜ).

The conservative kick solves l″=−6Bl/r² with B=Σw|z|²/2 fixed during that substep. Free rotation uses integrated conformal phase, expansion uses RK4 and current relaxation uses the constant two-by-two exponential. Charge drift returns energy or transfers it irreversibly. The symmetric split is second order. The r=0 control means drive disabled. Reverse r at fixed initial conditions to reverse W and preserve the stresses. The grid script checks both signs. The largest integrated matter balance residual is below 7×10⁻¹¹ A. That is a diagnostic, not a trajectory enclosure.

## Constant response

With Fₜ=0 report the heat-equivalent scale (30Q_phys/(106.75π²))^(1/4). Fraction means Q/(K+U+b). It omits geometric scalaron energy and is meaningful only as a matter partition.

| r | o | n | First exit N | Peak received / A | Peak heat equivalent GeV | Best downward fraction |
|---|---:|---:|---:|---:|---:|---:|
| .01 | 0 | 1 | 45.95 | .02832 | 0 | — |
| .01 | 1 | 1 | 45.95 | .01916 | 171.08 | .34686 |
| .01 | 3 | 1 | 45.95 | 1.28×10⁻¹⁸ | .0167 | — |
| .005 | 1 | 1 | 50.13 | .12356 | 254.54 | .98979 |
| .005 | 3 | 1 | 45.95 | .14351 | 278.17 | .65049 |
| .005 | 10 | 1 | 45.95 | 1.98×10⁻³⁵ | .00000104 | — |
| .0025 | 3 | 1 | 49.45 | .07390 | 313.73 | .97249 |

No primary run meets the target. Instantaneous peak fraction can cross .99 away from the test event. At .005, o=n=1 the integrated positive and returned work are .845 and .401 A. Peak self RMS is .0291 A even though the mean vanishes. The weighted Gaussian obstruction in [bound.md](bound.md) shows why interpreting the current as massless charged matter is inconsistent under local kinetic closure.

[Refinement](edge.log) and [lower current tests](counter.log) give raw columns r,o,nodes,step,upper then the same diagnostics as grid.log starting at seed_A. Halving steps and doubling modes passes the 1% test on the resolved primary peak pairs above threshold. At .0025, o=3, extending the band to 48 raises the received peak by 22% and reduces conversion to .925. Reject bandwidth robustness. At .01, o=3, the tiny received peak shifts by 17% in the wide run. The separate [31-point final crossing scan](crossing.log) interpolates .25-spaced samples. The best sampled o is 1, with .989774 after refinement. These are local comparisons without a global optimum claim.

## Grant a perfect portal

[Exploratory specification](visible.md) · [Generation](generate.py) · [Source](visible.cpp) · [Evaluator](visible.py) · [Late equations](tail.cpp) · [Late evaluation](tail.py)

Assign all dissipation instantly to visible equilibrium radiation. Use [one matched pressure](tilt/README.md) and its trace Fₜ(Q) on heating and cooling, zero trace below the table. The continuity equation implies T d(sa³)/dt=a³ν〈c²〉. The SM temperature now uses the inverse energy table. Its 170 GeV density differs from the constant-g benchmark. This run supplies no microscopic justification for a meV current response while producing a hot plasma.

At .005, o=1, n=1.2 the refined central run reaches 255.69 GeV and passes 170 GeV downward twice. At the last crossing x≈566.84, heat fraction .990665, B/Q=.009387 and roll/Q=.0000182. Comoving entropy subsequently grows by .055% through x=3400. The ± plasma variations give .990649–.990680 and 2605–2620 times the cold target. At n=1 the corresponding central fraction .989836 fails. These outcomes depend on external response constants. The altered damping test is exploratory. No parameter was chosen by fitting the relic density.

At x=3400 use the [signed wave estimator](tilt/README.md) subtracting the residual rolling trace as well as the bath trace. Continue the n=1.2 central case with its Y,V and visible density, transferring all remaining nongravitational stress outside the bath to a decoupled radiation approximation at equal total energy. The remaining roll is 1.34×10⁻⁹ of the bath or less. This drops its future forcing and stops further magnetic diffusion. At 1 GeV the step .32 and .22 results are 2611.071 and 2611.080. Treating the cold action per entropy as conserved thereafter and redshifting the hidden radiation gives cold/plasma and hidden/plasma of 9.22×10⁻⁶ and .00505 at 155 MeV, .000305 and .00408 at 5 MeV. This tracks one upward QCD crossing numerically and the downward crossing by adiabatic transport. No nucleosynthesis network, late transfer bound or empirical likelihood. Erasing the excess by late entropy alone needs roughly 2611-fold dilution, far beyond the residual magnetic energy budget.
