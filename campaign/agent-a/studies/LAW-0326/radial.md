# From a transverse area field to clock and ruler readings

[Agent B extension](B-plan.md) · [Shell solver](shell.py) · [Output](shell.log) · [Null links](links.dat) · [Lean](Radial.lean)

## What is derived and what is supplied

Use G=c=ℏ=1. The common input for both the pressure and radial tests is metric variation against the full stress tensor. Projecting onto a transverse Fourier mode gives [the pressure test](response.md). Projecting instead onto round spheres with metric h on the two remaining directions gives, up to a boundary term,

$$I=\tfrac14\int\sqrt{-h}\,[r^2R_h+2(\nabla r)^2+2-2\Lambda r^2]+I_{\rm matter}.$$

Here the dilaton φ=r² carries the transverse area divided by 4π. This follows by inserting the warped sphere into the Einstein action and integrating the term −4r□r by parts. The two projections are comparison sectors of a common assumed action. No order-only origin of that action is established.

In advanced coordinates use ds²=−F dv²+2dv dr+r²dΩ². For a radial electric field plus ingoing null flux the radial equation and boundary integration give

$$\partial_r(rF)=1-Q_e^2/r^2-\Lambda r^2,\quad
F=1-2M/r+Q_e^2/r^2-\Lambda r^2/3.$$

This is the [charged Vaidya family](https://arxiv.org/abs/1201.2805). On an outgoing ray dr/dv=F/2. For affine parameter λ, A=dv/dλ obeys d log A/dv=−∂rF/2. Differentiating cancels the radial derivative and gives

$$r''=-4\pi rT_{\lambda\lambda},\qquad
\phi''=\frac{(\phi')^2}{2\phi}-8\pi\phi T_{\lambda\lambda}.$$

Thus the sign proposed in #692 applies to **r**. For r′=.4 and 4πr²Tλλ=.01 the squared radius still has φ″=.30. In non-affine coordinates the corresponding derivative includes the inaffinity term. In the impulsive limit with continuous r,A the discrete slope difference is −A e_local/r, where e_local=ΔM−Δ(Q_e²)/(2r) is the mass-function increment at r, expressed in the advanced normalization. Positive flux focuses. The signed negative-ingoing control violates the null energy condition. Ordinary positive outgoing flux would require a retarded chart.

## Independent reconstruction

On a product grid of incoming and outgoing null labels, successive values along one ray are links. Store φ at each event. Supply the advanced coordinate separation, the outgoing labels, initial radius values and one boundary mass. Apply the flux jump to rF on the innermost ray only. Integrate the radial equation to the other rays. In vacuum evolve (r,z=rF,A) using dr/dv=z/(2r), dz/dv=(1−Q_e²/r²−Λr²)dr/dv. Recover F from adjacent √φ and v samples by fourth-order differences without accessing z. Check against neutral travel time Δv=2Δr+4M log[(r₂−2M)/(r₁−2M)]. These are structured null grids. A generic sprinkled causal link is not an identified null generator.

The [Misner–Sharp mass](https://arxiv.org/abs/1207.0064) is m=r(1−F)/2. The constant on electrovacuum segments is m+Q_e²/(2r)−Λr³/6. Summing the radial constraint proves finite-chain constancy in Lean. This is the mass part of Birkhoff’s result. It does not prove the full spacetime theorem. A shell changes the corrected mass by the imposed net Killing energy. This tests propagation and recovery, with the jump fixed at one boundary.

At 6,8,10,12 with 16–128 steps per half-ray, the refined tests passed the 10⁻⁸ absolute tolerance. At radius 6 with charge 0→.4 and energy .1, the raw increment is .0866667 and the exterior electric energy is .0133333. The initial neutral slope .333333 drops by .0166667 for a neutral .1 transfer. Visible .10 plus hidden .05 gives .15. Pure charge increase at zero total increment requires negative local flux. Arb at 160 bits enclosed 32 ideal corrected jumps to absolute error below 10⁻⁴². Numerical integration errors are separately tested, without interval certification.

For a momentarily resting neutral massive shell of rest mass μ, the [junction equation](https://arxiv.org/abs/gr-qc/9601037) gives ΔM=μ√F_in−μ²/(2R), on the branch μ/R≤√F_in. At R=10 with interior M=1, μ=1 gives .844427. Converting .01 times the six-site singlet gap to a rest mass gives .0198740 and ADM increment .0177561. Converting the same number to **incoming Killing energy** gives the full .0198740 jump. This deliberate conversion is supplied. The calculation does not derive the matter-to-gravity scale or a nuclear mass.

## Clock and distance experiments

[Near records](clock.log) · [Far test design](transfer-plan.md) · [Far results](transfer.log) · [Frozen input distribution](patch.dat)

Use the parent four-meter probabilities and assign .1 of Killing energy per recorded carrier. Include an illustrative .0465 drive deposit and opposite controller loss, paid at the same location. A depletion of 0, .1 or .2 per click in the measured region produces the three net preparations. The opposite balance is outside the tested region. The exterior time normalization and its support are supplied. This is a prescribed flux ledger. The dynamics of a distant compensating apparatus are absent.

For fixed advanced exposure at a supported post-shell station, expect ticks proportional to √F. The instantaneous near/far ratio for a single .1 transfer changes from .894427 to .880631. At fixed coordinate widths dv dr the radial volume element is unchanged since det h=−1. The full invariant element additionally contains r² sin θ. Thus the proposed response of counts is sampling dependent.

| Placement | LAW-0325 expected count shift | Near mean tick change | Fixed v,r volume change | Observed pooled rate ratio ± SE |
|---|---:|---:|---:|---:|
| Transport | −.13937 | −1.033% | 0 | .89018 ± .00134 |
| Compensated | 0 | 0 | 0 | .89407 ± .00135 |
| Net removal | +.13872 | +.993% | 0 | .89922 ± .00135 |

There were 4,096 independent hosts per arm, equally weighted, hence nominal ESS 4,096 each. The near and far reports use independent Poisson draws conditional on the hits, mean 250√F after half loss. The quoted errors condition on hits. For the older model take the mean patch count relative to its unperturbed value as a relative tick rate. This identification is an extra calibration. The signs agree for supported clocks. The old count changes do not follow from the field equations.

The fixed spherical rule, fixed old rule and frozen host give near AIC 100304.44, 102561.14 and 100816.18. Fitting one slope each gives 100299.69 and 100299.71 for the first two. A second experiment froze these slopes and predicted clocks at 12 and 24 on 8,192 new hosts. The total spherical log score advantage is 327.08 ± 27.29, pairing the two readings within host. Data were generated from the spherical rule. A prescribed fundamental metric with the same conditional law reproduces the full distribution, and allowing the other rule arbitrary radius dependence forfeits the comparison.

The radius readout is √φ, given the angular normalization. Proper radial length on a static slice is ∫dr/√F. Between radii 6 and 12 this is 6.85201 before and 6.96022 after .1. The areal ratio stays 2. The rank-only order has the same grid relations in both exteriors and under common rescaling of r,M,Q,v and inverse rescaling of √Λ. The .0508 error in #691 was a different interval ratio with assigned null axes and profile reconstruction. It does not calibrate this radius. No density exponent is used in the shell solver. Its metric field and boundary data replace that calibration. A fundamental metric is allowed throughout.

## Equal total mass and different internal clocks

[Secondary design](sphere-plan.md) · [Independent integration](sphere.py) · [Results](sphere.log)

Follow the [anisotropic equilibrium equations](https://link.springer.com/article/10.1140/epjc/s10052-019-7265-7). Hold ρ=3M/(4πR³), m(r)=M(r/R)³ and spatial metric fixed. Set radial pressure p=αρ(1−r²/R²) and solve

$$\nu'=\frac{m+4\pi r^3p}{r(r-2m)},\qquad p_t=p+\frac r2[p'+(\rho+p)\nu'].$$

Both sources are conserved with p(R)=0. The lapse is exp ν and matches the same external Schwarzschild clock. With C=2M/R, comparison with α=0 gives

$$\Delta\nu(0)=-\frac{3\alpha M}{2R}\frac{C+(1-C)\log(1-C)}{C^2}.$$

To first order this is −3αM/(4R). The weak-field pressure source is p+2p_t≈3p+rp′. Integrating its contribution with radial Green weight r gives ∫rp dr by parts. With volume weight r² it gives zero, explaining why the exterior can agree. Full numerical Komar integrals of 4πr² exp(ν)(ρ+p+2p_t)/√(1−2m/r) agree with M to 10⁻⁹. For 0≤C≤.2 the magnitude of p_t/ρ is bounded by .05+1.05×.1×1.15/(2×.8)<.126 directly. Mechanical stability and an equation of state are open.

At M=1, R=10, α=0 and .05, surface rate .894427 and proper radius 10.36748 are identical. Central rates are .845897 and .842496. Their ratio .99597964 falsifies a mass-profile-only clock rule in this class. At M=.01 the relative discrepancy from the first-order log prediction falls to .000667. An exterior experiment alone would miss it.

## Horizon and vacuum

With vacuum energy ε per event at four-density n₄ the assumed cosmological term is Λ=8πn₄ε. At n₄ε=.0001 the flat-slicing de Sitter H is .0289441 and its static horizon radius is 34.5494. Neither ε nor n₄ is selected. A regular static exterior at fixed boundary mass avoids the previous unconstrained lapse minimization. It supplies no global ground-state proof, and static clocks cease to exist at F≤0.

At radius 2.1 the neutral pulse 1→1.1 switches the outgoing expansion sign. Using the stationary endpoints and area divided by four gives ΔS=2.63894 nats. As a secondary comparison place the four meters at the crossed sphere, assume all marks exist at crossing and use energy .1 per mark. Crossing occurs with probability .30962. Conditional on crossing, classical record entropy is 2.15198 nats and the mean stationary area entropy increment is 3.54110. This is a small illustrative system in Planck units. The two entropies refer to different degrees of freedom. The imposed stationary area formula is not microscopically derived.

## Can clocks predict an independent ruler reading?

[Fresh protocol](ruler-plan.md) · [Code](ruler.py) · [Batches](ruler.log). Let z be the squared ratio of near and far clock reports at areal radii R and 2R. The neutral exterior predicts u=2M/R=(1−z)/(1−z/2). Integrate (1−u/s)⁻¹ᐟ² over 1≤s≤2 to predict the proper radial distance divided by R. Compare with an independent closed-form integral at the withheld input mass. Across 128 batches of 4,096 preparations at each of four masses, median absolute errors ranged from .00104 to .00123 and there were no invalid inversions. At M=1.1 the median inferred ratio is 1.15987, against 1.16004.

This is a conditional transfer from two clocks to a geometric benchmark. It assumes the exterior field equations, equal efficiencies, stable exposures, the two station labels and the areal ratio. Scaling all masses and radii together leaves the rates identical. A 2% relative efficiency loss biases the baseline inferred ratio by +.02336, larger than the +.01803 signal of the .1 shell. An independently calibrated physical ruler remains necessary.
