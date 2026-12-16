# How noisy is an actual light-cone estimator?

[Frozen controls](plan.md) · [Extension](follow.md) · [Events](panel.py) · [Empty links](links.cpp) · [Counts](panel.csv) · [Intervals](bound.log) · [Z3](null.log) · [Scores](score.log) · [Replay](replay.sh)

**Analytical, with Arb coefficients.** Let M count links into a specified top in a 3+1 flat Poisson diamond of expected interior size λ. For λ≥100,

    1.259 √λ < Var M < 547 √λ.

Thus its fractional standard deviation is of order λ^(−1/4). This includes the effects of overlapping link intervals. The constants are loose. A unit-source integral at the three tested densities still misses its continuum mean by more than 1%. This calculation concerns a finite diamond, a given endpoint and a constant source. It does not bound the error of a full retarded inverse or guarantee that a high-momentum limit commutes with increasing density.

## The mean and its bias

Prescribe top and bottom tags a proper time T apart. Only interior events emit. A link into the top requires a strict empty intervening interval. The flat Poisson intensity n gives λ=πnT⁴/24. Use the massless link prescription M/(2π√(6n)). An event at chord τ contributes with probability exp(−πnτ⁴/24), since the intervening interval lies inside the diamond. The continuum unit-source integral is T²/8 by integrating δ(t²−r²)/(2π) in the past cone with 0≤r≤T/2 on its boundary, with the full retarded shell weight.

Put x=(t−r)/T, y=(t+r)/T for past time t and radius r relative to the top. In 0≤x≤y≤1 the intensity is dν=12λ(y−x)² dx dy times uniform solid-angle probability. The expected number between this point and the top is a=λx²y². At u=xy integrate y from √u to 1 to obtain

    μ=E M=6λ∫₀¹(1−u²+2u log u) exp(−λu²) du
         =3√(πλ)(1−1/(2λ)) erf(√λ) + 3[exp(−λ)−γ−log λ+Ei(−λ)].

The last term follows by substituting λu² and integrating the logarithm by parts. The continuum link count equivalent is 3√(πλ). The ratio approaches one from below. Increasing T at fixed density adds predecessors but never alters the void test in the original diamond. This coupling gives strict increase of μ with λ, hence a unique inversion of the mean.

## Correlations and variance

For any integrable sum over Poisson points, average the summand with the named point inserted and integrate against dν. For an ordered distinct pair, insert both and use dν twice. These identities follow here by conditioning on the Poisson number and using k Pr(N=k)=λ Pr(N=k−1) once or twice, since the conditional positions are iid. All moments needed exist by M≤N.

**Lower bound.** For region S with count K, the insertion identity gives

    Cov(M,K)=∫_S D(z)dν(z),
    D(z)=exp(−a_z)−∫_{u≺z} exp(−a_u)dν(u).

The second term counts earlier links destroyed by an insertion, not all its predecessors. For a predecessor with coordinates X,Y one must have X≥x,Y≥y. The fraction of solid angle allowed is bounded by

    (X−x)(Y−y)/[(Y−X)(y−x)],

by the timelike inequality [checked in Z3](null.py). Bound Y−X≤Y, X−x≤X and extend the resulting X integral to infinity. The loss is at most

    6/(y−x) ∫_y¹ (Y−y)/Y exp(−λx²Y²) dY
    ≤ exp(−a_z) 3(1−y)²/[y(y−x)].

On the frozen rim y≥.8, x≤.5/√λ, the looser bound replacing the loss exponential by one gives D≥.5788, and ν(S)≥.675√λ. Cauchy–Schwarz yields Var M≥Cov(M,K)²/ν(S)>.226√λ. For the exploratory improvement, partition .6≤y≤1 and 0≤x√λ≤2 into .01 by .01 cells in these variables. Use the unshortened exponential in the last bound. The centered cell counts normalized by √ν(cell) are orthonormal. Summing squared projections of the centered M gives a lower bound. [Arb](bound.py) sums the squared positive lower bounds on D times lower cell intensities (using y−x≥y_low−(x√λ)_high/10), giving 1.259√λ. These are integration cells only. The order has no spatial grid.

**Upper bound, exploratory.** Let b be the intensity of the intersection of the two intervening intervals. The joint link probability vanishes for comparable points. Otherwise it is exp(−a₁−a₂+b). Thus the off-diagonal excess over the product of the means is at most b exp(−(a₁+a₂)/2), since 1−exp(−b)≤b and b≤min(a₁,a₂). Write b as a third-point integral over z and interchange positive integrals. This gives

    Var M ≤ μ + ∫[∫_{u≺z} exp(−a_u/2)dν(u)]² dν(z).

As above the inner integral is at most

    12/(y−x) ∫_y¹ (U−y)/U exp(−λx²U²/2) dU.

Squaring cancels the radial factor in dν(z). Denote the two outer null coordinates of the predecessors by U,V. Extending x to infinity gives at most √(π/(2λ))/max(U,V). Integrating the two linear factors over 0≤y≤min(U,V) gives at most min(U,V)/2 by dropping the factor for the larger bound. The integral of min(U,V)/(2 max(U,V)) over the unit square is 1/4. Finally μ≤3√(πλ). Hence the coefficient of √λ is bounded by 3√π+432√(π/2)<547. This and the projected lower bound use analytical integration, with the numerical constants checked in Arb.

## Empirical noise and a detector challenge

**Numerical.** The generator samples a uniform Poisson diamond directly. A half-slice radius has density proportional to its cube and each point is uniform in the slice ball. [C++](links.cpp) sorts by past time and retains the nearer points which link the top. A prospective link fails if any retained point lies between it and the top. This is exact by transitivity since every intervening chain reaches one of these retained points. Sorting only supplies a topological traversal. On the first trial a brute-force incidence matrix checks the count and is unchanged after a coupled speed 3/5 boost. Floating-point cone tests have no rigorously certified boundary tolerance.

| λ | Repeats | Mean M observed | Exact mean rounded | Mean bias vs continuum | Variance estimate | Fano estimate | Relative SD |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 256 | 4096 | 66.51 | 66.54 | −21.78% | 137.1 | 2.06 | 17.61% |
| 4096 | 2048 | 312.98 | 313.58 | −7.85% | 1086.3 | 3.47 | 10.53% |
| 65536 | 256 | 1319.06 | 1326.23 | −2.57% | 4842.5 | 3.67 | 5.28% |

All means are within 1.66 empirical standard errors. The estimated Fano errors from the spread over 16 blocks divided by four are .057, .185, .351 respectively. Neither these error estimates nor the simulation certify the asymptotic constant. The Fano excess arises here without paired fundamental events, through overlap and suppression of link candidates. It cannot by itself diagnose the microscopic counting rule. At λ=4096 an independent prior herald kept 1661 blocks with mean 312.63. Keeping the same number by discarding the largest counts instead gives 302.45, or −3.55% relative to the exact finite-density mean. This second device requires buffering, cross-block ranking and hidden access to all outcomes. A prior veto tag rules that particular procedure out. Repeated independent blocks also require fresh preparations. A thermal reset cost would require the entropy of the actually stored record and the available side information.

## Duration and arm controls

Apply the [LAW-0214 unsynchronized construction](../../LAW-0214/records/README.md) with the same external atomic reference. Each tagged pair now uses 128 fresh homogeneous diamonds so no other inserted tags destroy links. This costs reproducibility of all endpoint configurations. Write f for the inferred chord from a sample average. Compare f=mean(N)^(1/4), f=√mean(M), and f=μ⁻¹(mean(M))^(1/4), where the last expression takes the fourth root after inversion. Divide all six readings by the reference chord. The clock uses only its own inertial diamond and the reference. For the arm let k be the mean of the two station chord estimates and v,w the squares of the two oppositely directed cross chords. Infer d=(v−w)/(4k), L=√(k²+d²−(v+w)/2). The time estimate never enters this calculation.

| Readout | Clock | Center offset | Arm |
|---|---:|---:|---:|
| Target | .707107 | .100000 | .700000 |
| Counts | .706936 | .099794 | .700134 |
| Raw continuum link ratios | .691170 | .104662 | .739560 |
| Void-law inversion | .712073 | .099474 | .716840 |

Both corrected panel estimates pass 10%. Mean inversion does not remove finite-sample bias in general. The apparatus supplies stationary parallel paths, endpoint labels, the homogeneous visible density assumption and the atomic unit. Assignment of physical coordinates, diamond volumes and c=1 are background inputs to the generator and inference model. Relative duration and arm are extracted separately from order records. Unknown visibility can mimic a scale change since (5/4)⁴ times .4 equals 125/128. For an arm-only rescaling, scale its hidden local gate widths and offset together with the arm. An excursion of either worldline between tags leaves every observable here unchanged. A fundamental metric with the same statistics remains allowed.

Run bash replay.sh with the parent Python environment and g++ (tested 14.2.0). The driver compares the full numerical table, Z3 tests and interval and analysis logs. No event coordinates need be retained beyond the seeded replay.
