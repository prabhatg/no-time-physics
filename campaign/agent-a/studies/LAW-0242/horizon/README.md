# Does horizon heat supply a negative pressure?

[Plan](plan.md) · [Envelope](extension.md) · [Positivity test](follow.md) · [Literal pressure](pressure.md) · [Scores](expansion.log) · [Bound](bound.log)

**The apparent-horizon first law recovers an evolution equation and leaves a free constant.** Adding a pressure requires another assumption. One literal pressure model predicts the chronometer value within 0.001 km/s/Mpc yet fails the six-bin distance-shape test by a large margin. A different phenomenological model can fit both when the matter density is allowed to move.

## Where the pressure enters

[Jacobson](https://doi.org/10.1103/PhysRevLett.75.1260) considers heat flow across local causal horizons. Here use [Cai and Kim](https://arxiv.org/abs/hep-th/0501055), Eqs. 2.12–2.17, for a flat expanding FLRW apparent horizon. In natural units take radius R=1/H, area Sₐ=4πR², entropy S=Sₐ/(4G) and temperature T=1/(2πR) with their instantaneous horizon prescription. The energy flux and heat relation give

    δQ/dt = Sₐ (ρ+p) HR = T dS/dt = Ṙ/G
    Ḣ = −4πG(ρ+p),      H² − 8πGρ/3 = constant.

The last step uses total conservation. It includes all matter and reservoir stresses. The entropy law and temperature are geometric inputs. With zero constant and only ordinary dust and radiation, internal transfers cannot accelerate the universe. A positive constant can accelerate it but its value is undetermined. The pressure in the flux is already part of the stress. Counting entropy writes does not determine it. The horizon location, crossing time and metric light paths have been assumed. A metric universe producing the same records remains possible.

[Easson, Frampton and Smoot](https://arxiv.org/abs/1002.4278) (EFS) Eq. 11 instead assign −T(dS/dR)/Sₐ=−2ρcrit/3 as a pressure, with ρcrit=3H²/(8πG). It contributes +H² to the acceleration equation. A separately conserved sector with identically zero density and this pressure is impossible at H>0. Three readings illustrate why a closure matters.

Write u=1+z, y=H²/H₀², D=dy/d ln u=−2Ḣ/H₀². Measure densities and pressures in today's critical units. Radiation is r u⁴ with r=.00009. All three use the acceleration equation

    y−D/2 = −(ρm+2r u⁴)/2 + A y−B D/2.

1. **Literal bulk pressure.** Take A=1, B=0 and y=ρm+r u⁴. Total conservation requires dust production, ρ̇m+3Hρm=2Hy. Then D=y+r u⁴ and y=(1−r/3)u+(r/3)u⁴. Dust stays positive through z=2.33. This is our additional interpretation.
2. **Conserved matter.** Follow the standard scalings in EFS footnote 5. Set ρm=m u³ and solve the acceleration equation with y(1)=1. Its solution is y=b u³+k u⁴+(1−b−k)uⁿ with n=2(1−A)/(1−B), b=m/(1+2A−3B) and k=r/(1+A−2B). EFS Eq. 16 uses (1,0), Eq. 17 uses (3/(2π),3/(4π)), Eq. 18 allows the connecting rectangle. This treatment supplies no independent Friedmann constraint. A metric-fluid rival uses X=y−m u³−r u⁴, Pₓ=(D−3m u³−4r u⁴)/3−X. It obeys conservation and reproduces the identical expansion. Even if X is negative, the same y admits a background reading with effective matter b, radiation k, and a component of constant equation of state n/3−1. These reassignments would need separate checks against clustering and early-universe physics.
3. **Vacuum exchanging energy with dust.** Following the consistency criticism in [Basilakos and Solà](https://arxiv.org/abs/1402.6594), Eqs. 2–9, put the same extra term A y−B D/2 in the Friedmann constraint as a vacuum density, retaining separately conserved radiation here. Subtraction gives D=3ρm+4r u⁴ and (1−3B/2)D=3(1−A)y+r u⁴. Thus b=0, n=3(1−A)/(1−3B/2), k=r/(1+3A−6B). Dust follows from D and generally exchanges energy with the vacuum. Eq. 16 would require negative dust for r>0. Without radiation q=n/2−1 is constant, excluding a transition. A radiation term can change that statement, motivating the bound below. The no-transition objection cannot be transferred to the conserved-matter prescription. Growth also depends on the perturbations of the exchange. This background test cannot certify their consistency.

## Observations and degeneracies

Use the [same six DESI DR2 bins](desi.txt), uncertainties and [chronometer](https://doi.org/10.3847/1538-4357/ae610a) as [LAW-0241](../../LAW-0241/gravity/horizon.md). For F=√y(z)∫₀ᶻ dz′/√y(z′) with y evaluated at u=1+z, profile each correlated distance pair (M,R) along (F,1). Sum (M−FR)²/(σM²+F²σR²−2F corr σM σR) for AP. For numerical fits add [(H(.12)−71.33)/4.20]². Fix H₀=67.4 below. The final column of [the log](expansion.log) includes this extra term. Minus one in the transition column denotes no crossing found by the endpoint test.

| Treatment | Dust today | AP | H(.12) |
|---|---:|---:|---:|
| Constant fixed at .69991 | .30000 | 6.217 | 71.378 |
| Zero constant, flat dust and radiation | .99991 | 418.211 | 79.889 |
| Bulk pressure | .99991 | 528.539 | 71.330 |
| Conserved Eq. 16 | .30000 | 304.323 | 68.752 |
| Conserved Eq. 17 | .30000 | 14.699 | 74.618 |
| Conserved Eq. 18 fit A,B | .30000 | 12.875 | 74.167 |
| Also fit dust | .59537 | 5.462 | 72.166 |
| Require X≥0 as well | .33004 | 11.546 | 74.122 |
| Exchanging Eq. 17 | .81397 | 89.508 | 77.404 |

[Optimization](expansion.py) uses multiple starts and bounds m to [.1,.6] when free. The best conserved fit has A=.87182, B=.23873 at the upper B boundary, b=.29365 and X crossing zero at z=.37619. For the optional nonnegative-X test, X/uⁿ decreases because b≤m, k≤r and n<3. Thus the endpoint gives an explicit upper bound on m. Profiling H₀ to match the one chronometer yields AP 5.460 without this condition and 11.545 with it. The numerical minima are exploratory. AP below the fixed reference with extra parameters is weak evidence. The retrospective tests omit cross-bin covariance, the sound ruler, growth, CMB and supernova constraints.

## A uniform bound on the vacuum interpretation

For all 0≤n≤3 and 0≤k≤.00009 with b=0, [Arb](bound.py) gives **AP >35**. This includes the entire exchange rectangle, including its inadmissible dust cases, and the literal pressure. For n in [s,t], the pure-power AP function f(n)=∫₁ᵘ (u/v)^(n/2) dv increases in n. The radiation correction multiplies this integrand by the ratio of two increasing factors √(1+k(u^(4−n)−1)) at u and v. Therefore

    f(s) ≤ F ≤ f(t) √(1+.00009(u^(4−s)−1)).

Use the smallest possible absolute numerator from this interval and the largest denominator, at the upper endpoint because every correlation is negative. Summing bin bounds over each of 3000 exponent boxes proves the inequality conditional on these inputs and flat light propagation. H₀ cannot rescue this shape.

Run `bash replay.sh` or add `--skip-lean`. [Lean](Pressure.lean) checks the normalized conservation, closure and rival identities. [Z3](checks.py) checks the coefficient domain and acceleration controls. Quadrature is checked independently. The geometric assumptions, interpretation, interval argument and observational inferences remain external to Lean.
