# Hidden acceleration under a finite recoil budget

[Protocol](plan.md) · [Calculation](score.py) · [Results](score.log) · [Second protocol](refine.md) · [Tighter certificate](refine.py) · [Results](refine.log) · [Replay](replay.sh)

An independent attack on [LAW-0227](../../LAW-0227/markers/README.md) replaces the unpriced bend with local elastic collisions. It uses the earlier reference construction and no earlier code. **Finite incident energy leaves a sharp ambiguity in both readings.** Intermediate tags and a certified energy budget make that ambiguity controllable. This is a collinear flat-space model with one moving marker and a resting reference. It does not transport the result to arbitrary supports or curved geometry.

## Local action and calibration

Use the 3+1 incoming panel with signature +−−−, c=1 and rest mass m=1. All energies and momenta refer to the rest frame picked by tags P at time zero and Q at time one on the resting reference. A positive-side marker coasts between instantaneous collisions. Require zero momentum before and after, total incident photon energy B≤3/2 including all kicks, and no other force. At a momentum jump Δp let ΔE be the change of E(p)=√(1+p²). Energy and momentum conservation with future causal flux give incident energy k≥(|Δp|+ΔE)/2. Equality uses an incident photon along the jump and an outgoing photon of energy (|Δp|−ΔE)/2 propagating oppositely. Both energies are positive for a nonzero jump since |dE/dp|<1. Thus the total variation of p including both ends is at most 2B=3. This bound charges repeated use on every incidence. A limit on initial stored energy alone need not imply it.

Take the two supplied events (t,x)=(3.5,1),(4.5,1). The rest history and either outward or inward tent agree on those records. For the outward tent the impulses realize p=0,3/4,−3/4,0 with energies 1,5/4,5/4,1. The three incident energies are 1/2,3/4,1/4 and the outgoing energies 1/4,3/4,1/2. Reflect directions for the inward tent. At rest let the energy pass unscattered. The incident packets can be put on the respective past null rays before departure. A timelike worldline meets each such ray only once. Transparent crossings elsewhere and the routing schedule are inputs. This is a local positive four-momentum ledger with finite packets, without dynamics for preparing the different correlated beams. The observer has equal total budgets and sees no directional stress. Resolving scattered packets at the collisions would challenge the degeneracy. No gravitational or medium signature of the packets is included.

## Exact endpoint obstruction

Let a=max p and b=−min p. Since the path starts and ends at rest, a+b≤3/2. At midpoint t=4, displacement magnitude d requires average speeds of magnitude 2d with opposite signs on the two halves. Thus both a and b must reach at least 2d/√(1−4d²). Hence d≤.3. Equal and opposite speeds ±.6 attain the limit. Spatial distance from the reference lies in [.7,1.3].

The marker's accumulated proper duration is the integral of √(1−v²). Its graph is concave and lies above the chord joining v=−b/E(b) to a/E(a). Mean velocity is zero. Evaluating the chord at zero gives

    τ ≥ (a+b)/(a E(b)+b E(a)) ≥ 1/√(1+ab) ≥ 4/5.

The middle step uses the weighted root mean square with weights a,b. At a=b=0 take τ=1. The tents attain .8 and rest attains 1. All intermediate durations follow by reducing speed. These are sharp marginal ranges. An order count in the whole endpoint interval reads the inertial chord, always 1 in these units.

Insert n−1 intermediate tags with n odd, equally spaced in evaluator time. A tent confined to the central gap h=1/n has the same budget and every tag identical to rest. The same proof rescaled gives sharp midpoint ambiguity ±.3h for these return tags. Proper time drops by .2h, a witness rather than a multi-gap optimum. The entire tagged Poisson order law is identical because only tag events enter it. Equal-prior testing error is 1/2 and Fisher information for hidden tent speed is zero. This holds even at unlimited density. In contrast a full-window outward tent changes the inner tags when n>1, yielding mean readings 1.3−.3h and .8+.2h. This separation uses supplied tag identities, no synchronised position measurements.

## Reader and bounds

Let λ denote expected PQ count. In this flat homogeneous Poisson model the expected counts for P and Q to flash i are λU², λV² where U=t²−x², V=(t−1)²−x². Use square roots of count ratios to PQ for U,V and recover

    t=(U+1−V)/2,     x=√(t²−U).

The positive ray and the resting continuation of the reference are physical priors. The reader uses x at the left central tag and sums √(Δt²−Δx²) over consecutive tags. No supplied grid time enters these estimates. Evaluator spacing and centering are design assumptions for their accuracy. For irregular tags use a certified maximum gap and distance in time to the selected tag. Reject missing tags, zero denominator, invalid roots or nonfuture chords. The coverage is per completely tagged preparation. No loss law was tested.

An independent uniform color per Poisson event among M=2n+3 channels permits independent counts by using one color for each region. With μ the unthinned means above including λ, the split Fisher matrix is Σ ∇μ ∇μᵀ/(M μ) in λ and all (t,x). It has full rank by the inverse formulas and bounds from below the information of the full event incidence record. It does not assume independent raw overlapping counts. Loss depending on direction, an unknown density gradient, transverse motion and drift of the reference are confounders.

**Motion.** Throughout, |p|≤3/2 so |v|≤β=3/√13. The spatial error before count noise is ≤βh/2. Write f(v)=1−√(1−v²), so f′=p. The proper duration lost relative to a chord over a gap equals the gap times the Jensen gap of f. The tangent inequality at each v bounds the Jensen gap above by Cov(p,v), averaging uniformly over that gap. Cauchy and the range bounds on variances give Cov(p,v)≤range(p) range(v)/4≤range(p)²/4 since |dv/dp|≤1. The sum of within-gap momentum ranges is ≤3 and each is ≤3/2. Thus total duration discrepancy is ≤9h/8.

**Sampling.** Every design mean is ≥λ. By Poisson Chernoff and a union bound all relative count errors are ≤ε=√(3 log(40M)/λ) with joint probability ≥.95 per case. Set r=ε/(1−ε). Square-root ratios have relative error ≤r. Using U≤20.25, V≤12.25 and x≥.7 yields absolute errors

    dt=16.25r,    s=(9+dt)dt+20.25r,    dx=s/(.7+√(.49−s)).

Spatial error adds dx. Set b*=(β+2n dx)/(1−2n dt), an upper speed bound throughout the chord perturbation. Leave uncertified cases open when roots or future timelike chords cannot be guaranteed. The primary duration bound adds 2n(dt+b* dx)/√(1−b*²). At 257 gaps and λ=10¹⁵ this gives .023662, **missing** the .01 gate. The original check expecting success was removed after this failure. The scores stand. During implementation Arb's power operation at a zero-crossing interval produced a nonfinite value, fixed by direct multiplication.

**Post-score improvement.** Freeze the same estimator with a tighter error proof. For a true chord the first derivatives in (Δt,Δx) are (E,−p) at its chord speed. Each chord momentum lies within the corresponding gap's momentum range, so their sequence with zero endpoints has variation ≤3. This follows by interpolating across jumps in order and selecting one representative per gap. The energy sequence with rest endpoints has variation ≤3 as well. Summing by parts bounds the first-order error by 5dt+3dx including the two unit endpoint energies. The absolute second directional derivative along perturbations (u,w) is γ³(w−vu)²/Δt. Taylor's remainder therefore adds at most

    2n²(dx+b* dt)² / [(1−2n dt)(1−b*²)^(3/2)].

| Gaps | Expected PQ count | Distance error ≤ | Duration error ≤ after tightening |
|---|---:|---:|---:|
| 65 | 10¹² | .007005 | .085500 |
| 65 | 10¹⁵ | .006420 | .017401 |
| 257 | 10¹² | .002269 | open |
| 257 | 10¹⁵ | .001640 | .004903 |

All entries are absolute in PQ units. More tags at fixed exposure can worsen a certificate because short chords are susceptible to count noise. These are analytical sufficient guarantees with Arb at 160 bits, without empirical trials. Six Z3 real algebra checks cover the minimum energy inequality for a positive jump, strict energy difference, weighted RMS bound, supporting tangent, midpoint exclusion and range square inequality. The integral and concentration arguments are analytical. Run `bash replay.sh` with python-flint 0.9.0 and z3-solver 4.15.4.

**Cost and emergence.** Each ideal tag can be represented kinematically by a pair of opposite equal-energy photons in the instantaneous rest frame relayed unchanged, total rest-frame energy e, zero four-momentum transfer, lab cost E(p)e≤√13 e/2 per tag. This additional budget is separate from the kick cap and must be monitored if real probes exchange momentum. Tag recognition, timing, detection, recoil noise and the power source for the reference remain supplied or unresolved. Simultaneously adding up to 258 tags is not a derivation of their operation. A powered return of the same photons or an unresolved external potential can defeat the assumed variation bound. Relative durations and lengths use counts given the frame, density law, flat Lorentz kinematics and independent recoil cap. Neither absolute scale nor a distinction from a fundamental metric follows.
