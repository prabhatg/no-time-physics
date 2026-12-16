# An occupied interval can calibrate its own sheet in a limit

[Reader plan](reader-plan.md) · [Asymptotic plan](shell-plan.md) · [Generator and reader](reader.py) · [Relation counter](reader.cpp) · [Trial archive](raw.csv) · [Scores](reader.log) · [Normalization checks](shell.log)

## N · Finite trials

Conditional on occupancy m, draw m independent uniform volume points in the exact null profile. The generator inverts the CDF u²+J(u²) by table and Newton refinement, with logit x from the [inverse](inverse.md) in a fixed projective gauge. Draw Z of density 2(1−Z), then t uniform on [Z,1−x+xZ] and uniform azimuth. The relation kernel tests (Δx)(Δt)>|Δz|² in the chronological direction. For the first trial in each cell compare every predecessor count with an independent time plus three-space test. The reader sees only the induced relations. The two ordered tips and m are available. This is an artificially conditioned calibration, not a procedure for locating the required tips.

For each vertex let k be its predecessor count. The sample mean of (k)ⱼ/(m−1)ⱼ with falling factorials estimates E Rʲ without bias, since conditional on the vertex k is binomial. The j=1 value doubled estimates c. Measurements from different vertices are correlated. The reported SEM uses the 128 independent diamonds per cell. Beyond c, the archive contains moments 2 and 5, upper and lower link fractions, clipping and the one-parameter inversion for every trial, including failed estimates.

The restricted reader replaces P(u) by a constant p, hence p=(.1−c)315/4. Clip to [−.9,1.4]. In the [projected pair](rivals.md) the two c values agree exactly, so the restricted rule must fail on at least one history even at infinite precision. The postulated model gives a nontrivial finite diagnostic.

| History | m | c ± SEM | Pooled A | Relative error | Clipped per trial |
|---|---:|---:|---:|---:|---:|
| Flat | 64 | .100257 ± .002395 | 1.01357 | +1.36% | 69/128 |
| Flat | 256 | .099070 ± .001088 | .95247 | −4.75% | 28/128 |
| Flat | 1024 | .100527 ± .000579 | 1.02810 | +2.81% | 6/128 |
| Plus | 64 | .088201 ± .002077 | .52448 | −12.30% | 67/128 |
| Plus | 256 | .091540 ± .001071 | .63937 | +6.92% | 35/128 |
| Plus | 1024 | .090629 ± .000474 | .60732 | +1.56% | 8/128 |
| Minus | 64 | .091498 ± .002076 | .63790 | −1.75% | 72/128 |
| Minus | 256 | .091541 ± .001028 | .63940 | −1.52% | 32/128 |
| Minus | 1024 | .090570 ± .000543 | .60526 | −6.77% | 10/128 |

Zero of nine cells pass 1% and eight pass 10%. At 1024 the plus and minus fifth moments are .00041665±.0000163 and .00043041±.0000171. The gap has the expected sign but is below one combined SEM. No evidence of useful finite identifiability follows.

## A · A consistent order reader for a fixed regular profile

For each m, construct an empirical survival curve T̂ from √[k/(m−1)]. Use no supplied a, x, D, ρ, W or endpoint factors. This separate asymptotic construction has no favorable finite precision claim.

* Conditional binomial tails and a union bound put the maximum discrepancy in fractions below O(√(log m/m)) with probability 1−O(m⁻⁴). Thus the square-root error is O((log m/m)^(1/4)). This needs no independence among k's. The latent √R samples are independent with bounded density, since the density of u is O(u) at zero. Apply the same binomial bound at m+1 fixed grid points and sandwich between them. The uniform T error is O((log m/m)^(1/4)).
* Set trim δ=m^(−1/100), step h=m^(−1/16). Use central differences in the [tail formula](inverse.md) on [δ,1−δ] once h<δ/2 and δ<1/2. For the omitted small sizes one can return a unit correction. T‴ is O(1/δ) on the extended interval by the density formula. The J error is O((log m/m)^(1/4)/h² + h/δ). Here J is evaluated at t². It exceeds a profile-dependent positive multiple of δ² throughout the trimmed interval. Floor the estimate at δ³.
* Integrate 2t/Ĵ(t²)−1/[t(1−t)] over the trimmed interval. The propagated error is bounded by a constant times the J error divided by δ⁴ by [the reciprocal inequality](shell.py). Both powers decay. The trimmed tails of the **difference** cost O(δ) because P/D stays bounded. Take K̂=T̂(1−δ)/δ⁴, with a floor at δ. It has error O(δ+(log m/m)^(1/4)/δ⁴). The integrals are finite one-dimensional piecewise functions of the empirical counts. Increasing numerical accuracy to o(1) is understood.
* Set the correction to (2K̂)^(−1/4) exp(−Î/2), capped by log m for large m. For every fixed positive smooth profile it converges to 1/A in mean square by the high-probability bounds and cap. Neither convergence nor its onset is uniform over profiles with arbitrarily sharp endpoints. [Endpoint attack](endpoint/README.md) proves a corresponding failure at finite resources.

## A/C · A smeared direct propagator from those records

For a fixed ordered pair define an order observable by admitting **occupied** intervals with k in [m,2m), computing the preceding correction inside each accepted interval, and using zero otherwise. For a physical Green-function comparison multiply by

    √(π/24) √(ρ/m) / [2π(√2−1)].

The units require ρ. All admission and shape decisions use counts. The smearing parameter m is an external dimensionless resolution, not selected on the target. Seek m→∞ and ρ→∞ with m³/ρ→0 in fixed validation units. The observer can evaluate any one m without knowing this limiting relation.

For a compact smooth detector away from the coincident tip, change radial variable from squared chord σ to z=ρπσ²W/24. On an exact null profile the mean occupancy is z. The Jacobian is proportional to z^(−1/2) so the uncorrected flat normalization ratio is

    Σ_{k=m}^{2m−1} Γ(k+1/2)/k!  / [2√m(√2−1)] → 1.

**C** At m=2,8,32,128,512 this is 1.040108, 1.010840, 1.002750, 1.000690, 1.000173. Thus the bare distribution has the same 1/√W defect. Within the shell the conditional order converges to the correct factor above, giving the conformal direct sheet. For a smooth FLRW history within a thin diamond, the density differs by relative O(σ) from the limiting profile uniformly away from coincidence. At k=O(m) conditional independent volume draws differ by O(m√(m/ρ)) in total variation on the shell. To control the capped second moment via this particular bound take in addition (log m)²√(m³/ρ)→0, e.g. m growing as the fourth root of dimensionless density. Alternatively use a product square-root-density bound. The true shell boundaries have only O(√(m/ρ)) relative displacement. No preselected matching thin calibration interval is needed.

**Noise check for a smeared receiver.** Fix a receiving tip, sum over all sprinkled source events with a bounded deterministic compact test function and factor 1/ρ. Compare to the oracle which admits deterministic expected counts in [m,2m) and multiplies by 1/A. The oracle's Poisson variance is O(1/√(ρm)) from its support volume O(√(m/ρ)) and its squared per-event weight O(1/(ρm)). To control reuse of the same points, couple the two sums on the same order. On the enlarged deterministic band [m/2,4m], the number of candidate events has mean O(√(ρm)). Except on an exponentially small Poisson tail it is at most a fixed multiple of that scale. Cauchy then bounds the squared difference by a constant times the sum of squared individual dimensionless discrepancies divided by √(ρm). In expectation the factor cancels by Poisson insertion. Conditional on one inserted event the preceding single-interval bounds apply. Band boundary strips of fractional width m^(−1/4) cost O(m^(−1/4) log²m). Elsewhere erroneous decisions are exponentially small in √m by Poisson concentration. The exceptional candidate-count tail costs o(1) by the Poisson fourth moment. Outside the enlarged band the probability for any erroneous admission is at most O(ρ exp(−c m)) for c>0 by insertion. The full compact source count's fourth moment and the cap again suffice for polynomial density growth, such as ρ proportional to m⁴. If W depends on the source, the band width estimates use smooth positive bounds and transverse radial crossing. Fix a positive lower separation from the tip throughout.

This is an analytical consistency and variance argument for the **direct distribution integrated against a fixed test** under regular geometric hypotheses. No norm limit for arbitrary fields, inverse, pointwise variance guarantee, path composition, finite-intensity recovery or backreaction follows. The [separate wave test](wave/README.md) measures the interior and remains essential.
