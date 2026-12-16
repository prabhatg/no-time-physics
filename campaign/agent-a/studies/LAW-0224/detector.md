# What a finite reader would have to measure

[Design and bounds](score.py) · [Ideal records](score.log) · [All 20 designs](scores.csv) · [Follow-up protocol](extensions.md) · [Instrument](instruments.py) · [Scores](instruments.log) · [Raw simulated counts](draws.csv)

## Observables, loss and inversion

Use a fresh matched preparation per probe. Take Y=d/2, timelike separation σ=2dY=d², and zero transverse offset. One gate integrates the direct sheet at the same x endpoints on the cone. The other two read the signed interior with matched neutral and charged scalar probes in separate preparations. Remove the known Green function constants and reverse the interior sign. From [the parent retarded solution](../LAW-0223/matter/README.md) the stipulated binary means are

    μa = 1/[2(1−t)],    μi = f(Di,σ)/[2(1−t)],
    f(D,σ)=2√(D/σ) J₁(√(Dσ)),      i=0,q.

Assume a phase-sensitive, calibrated linear transducer with P(+)= (1+μ)/2. This is a detection law, not a derivation of a detector from the action. In particular a finite sheet gate must remove its tail contamination. No bandwidth or phase error is included. Separate gauge-closed references and charge reservoirs avoid any assumed rotation between different charge sectors.

Randomly interchange the two analyzer ports on each attempt with a fair private bit. Loss acts on the routed port with probabilities of retention .8 and .6. Undo the bit on the detected sign and score silence as zero. For η=.7, the decoded score X has mean ημ. The estimate is the sum of X divided by Nη, including missing shots. Clip μa to [1/2,2/3] and the two other estimates to [0,1]. Compute tₐ=1−1/(2μa), invert f on D∈[0,2] after clipping 2(1−tₐ)μi to its attainable range, and subtract the two inferred D values. This branch includes all tested D. The derivative ∂f/∂D=J₀(√(Dσ))≥1−Dσ/4≥7/8 follows from its alternating series. The [Arb comparison](score.py) checks the response against rational partial sums through order 21.

For the order-based numerator, separately use t from the inverse pair deficit. For the direct-only numerator, use tₐ. Both use tₐ to normalize the measured tails. Thus the order test is partially redundant, and an observed disagreement could flag visibility or source mismatch. A nonpositive denominator or inadequate count is a failure. These tests require a completed diamond and a fixed attempt budget. They supply no autonomous stopping rule.

## A simultaneous error budget

All probabilities below refer to one chosen design with all its settings and widths, at most four cells. Inputs are fixed at the values in [the protocol](plan.md). The result bounds repeated-sample error at those inputs. It is not a confidence interval simultaneously covering all possible field programs.

* For independent X∈[−1,1], exponential concentration gives |δμ|≤e=4/(η√N) except with probability 2 exp(−8) per channel. The direct t error is at most 2e. Normalizing either tail costs at most 2(e+2e), hence |δV|≤E=32(e+2e)/7.
* With ρ=10⁴ N and mean occupancy λ=ρπd⁴W/24, gate at m=floor(3ρd⁴(3/4)⁴/48)≤λ/2. The Poisson lower tail costs at most exp(−m/4). Every tested m is at least 188. Conditional on the total M≥m the points are iid. The all-pair fraction is the conditional average of the means from uniformly random disjoint matchings of floor(M/2) pairs. Jensen's inequality bounds its exponential moment by that for one such matching. The independent-pair Hoeffding bound therefore applies with floor(m/2) trials. This gives |δc|≤2/√floor(m/2) except with probability 2 exp(−8). Multiply by 525/4 for the order t error. Counting every pair as independent would badly understate the cost.
* The union bound costs at most 32 exp(−8)+4 exp(−188/4)<.011, allowing three amplitude channels plus one order statistic per cell. No independence between the two readers is required. Each concentration argument still requires its own within-channel assumptions. The optional 2q control is outside the reported precision budget.
* Let eₜ bound the selected t error at full width. The switched numerator and denominator errors are at most 14eₜ/15 and 2E. For the high setting with two widths they are eₜ/10 and 5E. For the difference of 16w−V they are 2eₜ and 34E. These use the sensitivity of P and t²/5 on [0,1/4]. If the respective errors are A,B and the true positive denominator is y>B, the relative bound is (A/K+B)/(y−B). Otherwise [the table](scores.csv) says open. Table entries are fractions, rounded for display. The 1% decisions use interval comparisons.

| Width d | First tested N with ≤1% order + pulse | Direct only | Order + two widths | Direct + two widths | Difference of 16w−V with order |
|---|---:|---:|---:|---:|---:|
| 1/2 | 10¹² | 10¹² | 10¹⁵ | 10¹⁵ | 10¹⁵ |
| 1/4 | 10¹⁵ | 10¹⁵ | 10¹⁸ | 10¹⁸ | 10¹⁵ |
| 1/8 | 10¹⁸ | 10¹⁵ | none | none | 10¹⁸ |
| 1/16 | 10¹⁸ | 10¹⁵ | none | none | 10¹⁸ |

N is per channel, per setting and per width. A two-setting, one-width experiment costs 6N amplitude attempts. It also needs two order samples if order is used. At d=1/2 and N=10¹² the conservative minimum is 12,359,619,140,625 events in each. The formal all-pairs statistic requires an enormous comparison budget. No hardware implementation is claimed. The 10¹² result cannot be compared as a direct efficiency improvement over [LAW-0223](../LAW-0223/exposure.md), which used a different profile, risk metric, sample size and noiseless contrast.

## Loss that depends on the signal

At ideal positive probability p, retention probabilities ηr/p and η(1−r)/(1−p) reproduce the full three-outcome law of a detector with positive probability r and uniform retention η whenever both are feasible. Even the no-click count then matches. The Z3 witness uses p=.60, r=.61, η=.7. A private swap suppresses fixed port bias after routing. It cannot prevent loss that knows the true sign before routing. For spatial visibility, thinning the low setting with probability [(1−s_high x²)/(1−s_low x²)]⁴ yields the high setting's complete Poisson order. The minimum retention at d=1/2 is .564168. The direct mean still differs by .082051, so the same thinning alone fails a joint test. This attack needs the profile and a coordinate-dependent selector.

The exploratory [simulation](instruments.log) uses 1,024 synthetic repetitions per mode at d=1/2 and N=10¹², with a multinomial draw for aggregate positive, negative and missing counts. A separate quadrature computes the field means. The reader uses measured signs and known efficiencies. Channels 0,1,2 in [the data](draws.csv) are direct, neutral and charged. The two methods share a high-setting observation. The ordinary direct estimator has relative RMSE .00807% and zero failures. The two-width estimate has RMSE .172% and zero failures, despite its loose 6.061% bound. Changing the high charged probability by .01 via selective loss before the swap gives a mean single-width estimate .591412 and 1,024 failures for each method. All two-width denominators in that attack fail. With those efficiencies acting only on the randomly chosen ports and independently calibrated average efficiency, both methods pass every draw. This does not exclude leakage of the private bit. The separate order check inverts rounded means numerically. No quadrillion-event sample is simulated.

## Aperture and backreaction

The conformal diamond fits in transverse radius √σ/2=d/2 by maximizing min(2xy,2(d−x)(Y−y)). The beam must also control boundary data throughout the patch. At the common entrance the inertial radiation density is |B′|²/2 in the selected field units with m=q=1. The initial visible squared derivative changes by 2. Take the reference energy of a uniform entrance contrast across area A and null width d to be 2Ad/√2. As a screening assumption require simultaneous probe energy ≤1% of this amount. At d=1/2 the minimum geometric disk gives only .139 reference energy, whereas one on-shell probe costs at least one mass unit. Even one such probe requires A≥141.42, radius ≥6.709 under this screen. Sequential on-shell shots would cost ≥6×10¹² mass units for a single-width N=10¹² program if every attempt consumes a new probe. This is conditional on that implementation, with no pump, reference, reset or support work included. Passing this integrated screen would still leave local currents, stress, localization and the Einstein boundary problem unresolved. The calculation establishes a statistical requirement within a test-field model. It does not establish feasibility.
