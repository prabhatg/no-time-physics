# Which scale does the causal order select?

[Forecast](plan.md) · [Paired extension](paired.md) · [Scale intervals](scale.log) · [Control sample](panel.log) · [Algebra](control.log) · [Replay](replay.sh)

**The inferred momentum depends on what is called a crossing.** The inherited conversion .0652038379215 is the 1% rise of a particular spacelike propagator. The gravity side instead uses a .05 paired difference of a normalized inverse. Applying that second diagnostic to the causal operator itself gives **.156785293497**, a factor **2.40454** higher. In fact, for either response used on *both* sides, the two crossings must be at least 29.74% apart. The primary comparison between *different* responses is still a meaningful conditional target. It requires a physical reason to equate these two diagnostics.

## From Poisson layers to a momentum

Use a 3+1 flat Minkowski causal diamond, homogeneous Poisson intensity n per four-volume, (+−−−) for proper intervals. Take the scalar retarded four-layer Benincasa–Dowker operator in the sign convention of the [prior wave test](../../LAW-0204/wave/README.md) and [Aslanbeigi, Saravani and Sorkin, section 2](https://arxiv.org/pdf/1403.1622#page=7). With a retained top event, let mᵢ be the number of strict intervening events from predecessor i to top. Use its conditional average under independent thinning, probability ε, with L=(nε)^(−1/4), h=4/√6 and c=(1,−9,16,−8).

    L² Bφ/h = −φ(top) + ε Σᵢ φᵢ Σⱼ₌₀³ cⱼ binom(mᵢ,j) εʲ (1−ε)^(mᵢ−j).

Terms j>mᵢ vanish. This operator uses order and labels. There is no grid, frame-dependent neighbor radius or simultaneous update rule. For interval volume V the original count has Poisson mean a=nV. [Count.layer](Order.lean) sums the infinite series of probabilities for j retained points over all possible extra points and obtains exp(−aε)(aε)ʲ/j!. The usual Poisson insertion identity between two prescribed endpoints is assumed in passing to this count law. The expected kernel uses exp(−u)(1−9u+8u²−4u³/3) with u=nεV. Statistical Lorentz symmetry follows because boosts preserve the order, the spacetime volume and the joint Poisson intensities in disjoint regions. A finite window and probe preparation must transform with the sample.

**Analytical representation.** Take the *unbounded ensemble mean* operator, not the inverse of a finite random matrix. Write Z=L²Q for spacelike squared momentum Q, D=−L²g for the dimensionless inverse symbol, F=Z/D and X=D/Z. The [positive integral reduction](../../LAW-0204/boost/README.md) follows by inserting the Bessel K₁ integral and integrating the third derivative of w³ exp(−w²) by parts. For independent w,y with densities 2w exp(−w²), y exp(−y) on (0,∞), let R=w/(4√(π/24)y). Then

    D(Z) = h E[1−exp(−ZR)],    h E[R]=1,
    X(Z) = h E[∫₀ᴿ exp(−Zt) dt].

The second equality uses [Paired.weight](Paired.lean). Equivalently X is a Laplace mixture with positive probability measure h Pr(R>t) dt on t>0. Thus F increases strictly from one and X decreases. [Count.grows and Count.monotone](Order.lean) prove strict increase of the paired statistic integrated against any such probability measure, since its integrand is 3−4exp(−Zt)+exp(−4Zt). [Paired.kernel](Paired.lean) verifies the exponent rewrite. Continuity by domination, the Bessel reduction and the representation of the mixture are analytical.

**Certified fixed-model results.** [Arb brackets](scale.py) use the [inherited coefficients and tail majorant](mean.py), the first 160 terms j=2…161 of the log-power expansion and the [previous analytical tail estimate](../../LAW-0204/wave/README.md). Both roots have opposite signs at bracket endpoints. Independent numerical integration first averages over y using 2b K₂(2√b) with b=Zw/(4√(π/24)), then integrates over w through 12. It agrees within 10⁻¹⁰. This last check has no rigorous quadrature error estimate.

| kL | F | F(4Z)−4F(Z)+3 | X(4Z)−4X(Z)+3 |
|---:|---:|---:|---:|
| .065203837921548 | 1.010000 | −.00848624 | +.00905298 |
| .13040767584310 | 1.031514 | −.03065904 | +.03511580 |
| .15678529349682 | 1.042461 | −.04254211 | +.05000000 |

Each dimensionful k is the tabulated number times (nε)^(1/4). **Only if** intensity n is the first stress moment ρ, ε=1 and the same mass-to-length conversion holds does this recover the old .0652038379215 ρ^(1/4) rule. This derives the dimensionless decimal under the wave convention. No action derives the intensity identification here. With the [six-group coincidence](../../LAW-0212/gravity/README.md) and the original rate map, switching to the paired inverse convention alone changes the causal/gravity ratio to 2.40454. Retention 1/4 gives 1.70027. Thinning changes the nonlocality length at fixed microscopic density and is distinct from changing the physical event rate.

## A universal check on the proposed equality

**Exploratory theorem after the two roots.** Let X be a normalized inverse and U=1−X. Both the Laplace mixture above and the separate gravity kernel X_g=∫t/(t+Q) dS/B have U nondecreasing and U(Q)/Q nonincreasing for positive Q with no zero-mass atom. [Shape.laplacePoint, shearPoint and mixed](Shape.lean) prove these inequalities at the component level and integrate the decisive bound for an arbitrary positive measure under integrability. For a *single* response let F(x)=1/X(x)=1.01 and X(4y)−4X(y)+3=.05. Then

    U(x)=1/101,     1/20=4U(y)−U(4y) ≤ 3U(y).
    y>x,            y/x ≥ U(y)/U(x) ≥ 101/60.

Hence k_pair/k_one≥√(101/60). [Shape.obstruction](Shape.lean) proves the cross-multiplied conclusion. This rules out reading the two old thresholds as the same scale of one shared response. Different response functions can still cross at a common k, but numerical agreement would then express an extra relationship between sectors. The matter-filter calculation uses that latter hypothesis.

## Relative lapse and the two controls

In the right wedge consider a supported boost orbit t=r sinh u, x=r cosh u. Its radius is unknown to the reader. [Count.lapse](Order.lean) differentiates both coordinates and integrates the proper-time integrand, obtaining Δτ=r Δu. Equivalently dt²−dx²=r²du²−dr². For endpoints at ±u the timelike chord is S=2r sinh u. Let S₂ be the chord at ±2u. Then [Count.infer](Order.lean) proves

    r² = S⁴/(S₂²−4S²).

In 3+1 dimensions the volume is πS⁴/24, obtained by integrating two light-cone halves of spatial radius S/2−|t|. For mean near, far and doubled-near cardinalities N,Fₙ,D, the lapse ratio is (Fₙ/N)^(1/4), and S/r=√(√(D/N)−4). The dimensionless boost half-span follows by asinh(S/(2r)). This inference uses common boost spans, without clock synchronization in a lab time coordinate. Fixed radial null rays have x+t=r exp u constant in one direction, or x−t=r exp(−u) in the other. Two tags relayed along a fixed radial direction therefore preserve rapidity width [Paired.echo](Paired.lean). Consecutive returns to a station via a stationary mirror give equal boost increments by the same identity. The synthetic test directly inserts the tags on symmetric windows, equivalent in each marginal mean by boost stationarity. It does not implement that echo apparatus or assume identical finite fluctuations under relabeling.

**One independent arm control.** A transverse displacement d of the near future endpoint at fixed boost reduces the chord squared by d². With mean count Xₙ in that diamond, d/r=(S/r)√(1−√(Xₙ/N)). This requires simultaneous endpoint control in boost coordinates and an independent transverse direction. It uses no far count. The shared near diamond correlates uncertainty in the two estimates.

**Numerical, no repeated success claim.** [One Poisson sprinkling](panel.py) with seed 213903 and [frozen protocol](plan.md) yields 197283 points. Near and far radii 1,2, half-boost log(3/2), offset 2/3 and n=8192 are hidden generator inputs. Counts N,Fₙ,D,Xₙ are 535,8184,11494,78. Replacing means by counts gives lapse ratio **1.977666** and transverse length ratio **.626576**, within 10% for each. [Arb](control.log) checks the fixed-count decisions. The single radius estimate in count units is 5.46% high. Coupled 3/5 boosts preserve every diamond incidence and all 12692 strict near relations. At ε=1 and 1/4 the normalized operator L²B/h on a unit field inside the near diamond and its top reads −28 and +15.74038 respectively. The operator is boost invariant on the transformed sample but sensitive to smoothing. A single realization with a boundary is no measurement of the unbounded mean symbol.

## Thermal transfer and assumptions

For stationary propagation the conserved boost frequency for a local gap g is rg by the phase law g Δτ. Equilibrium with one inverse boost temperature b gives β_local=br and T_local r=1/b, a Tolman ratio derived from orbit kinematics. For the uniformly accelerated detector the flat vacuum benchmark has invariant interval 4r² sinh²(Δu/2). With the vacuum analytic boundary prescription the imaginary boost strip of width 2π gives b=2π, hence T=1/(2πr). This step assumes the stationary Minkowski state, common boost flow, ℏ=c=k_B=1 and weak detector coupling. See [Louko and Satz](https://arxiv.org/pdf/gr-qc/0611117#page=2). An imaginary period alone does not specify a state. [Count.balance](Order.lean) verifies the conditional exponent and redshift identities. The control gives T_far/T_near=.505647 and the [listed excitation to de-excitation ratios](control.log) for g r_near=1,2,3. There are no simulated detector clicks. No derivation of a quantum thermal state of the nonlocal operator, nonlinear gravitational lapse, support work or finite-aperture averaging is claimed. The [prior aperture failure](../../LAW-0206/unruh/README.md) remains.

[Z3](control.py) checks boost, scale and thermal relations. Without tagged equal spans a doubled sinh half-span hides a halved radius at one chord. Without the arm endpoint rule, an offset of 1 and temporal chord √5/2 reproduces the original cross chord. A uniform rescaling of all lengths and durations by s with n→n/s⁴ preserves all order statistics. Temperature calibration changes inversely. Durations and lengths here are ratios from order counts conditional on supplied geometry and apparatus. A fundamental metric with those same records survives. Replay with the parent's pinned Python, LEAN_PATH and Lean via bash replay.sh.
