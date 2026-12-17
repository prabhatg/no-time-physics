# Can hub counts carry a leaf clock, a ruler and a photon?

[Agent B proposal](https://github.com/prabhatg/no-time-physics/pull/512) · [Protocol](plan.md) · [Exposure extension](extra.md) · [Correlation correction](tight.md) · [Checks](bridge.py) · [Log](bridge.log)

**Conditional success as a measurement rule, failure as the only causal order at the proposed cold center.** Hub counts resolve the order-one rate change. The event density stays free. If every local signal must propagate along a chain of the hub order, the visible photon cannot propagate at its assumed speed there.

## The proposed bridge and its cost

Extend the [LAW-0222 count model](../../LAW-0222/diamond.md) locally. The hub is a Poisson order in 3+1 dimensions with constant retained mean density ν per proper four-volume. The leaf is the visible metric. In a small aligned rest patch let dτ_h=a dτ_L, dℓ_h=b dℓ_L. Treat curvature, relative gradients, detector motion and boundary variation as negligible across each apparatus. For fixed labeled timelike tips the number of intervening events is Poisson with mean

    n=κν[(a Δτ_L)²−(b Δℓ_L)²]²,     κ=π/24.

Integrate the Euclidean ball of radius min(t,T−t) over the proper time T between tips at rest to obtain κT⁴. This inference assumes the local metric volume law. It does not apply the de Sitter inversion to the stellar geometry. All tags are planted independently of the random events and excluded from counts. The same law holds conditional on such fixed Palm tags. Grant access to complete intervening sets, a cross-sector matching of labels and an apparatus able to accumulate and read counts after delivery. Those capabilities have no derivation in the star action. Missing tips, lost segments and failed delivery are unresolved observations. No physical sampling or detection yield is reported.

**A causal restriction.** If the hub order is the only microscopic route for influence, concatenated future edges stay inside its cone by transitivity. Thus a visible rest-frame signal must satisfy v≤a/b in units of visible light speed. The [cold center](../../LAW-0237/center.md) at b=.99 has a=.5049009901, giving v≤.5100010001. A visible light ray has v=1. Its ends are hub spacelike, so no number of extra Poisson events can make the ray a hub chain. This also affects finite dense data with a<.63 and b=.99. If visible matter lives on the hub its photons use the hub cone instead. Any other faster physical signal still challenges the claim of one universal order. A multi-cone dynamics that treats hub counts only as records avoids this particular inference. No closed causal loop is demonstrated.

## Duration test

Compute the exact [parent](../../LAW-0237/exact.py) radiation endpoint a₀=1.0304109756 and cold limit a_c=.5049009901 at b=.99. They are local comparison data, without a matched stellar history. For two disjoint vertical diamonds prepared over equal leaf proper intervals, independent counts N_c and N₀ have ratio of means r=(a_c/a₀)⁴=.05764783. More generally

    Δτ_c / Δτ₀ = (n_c/n₀)^(1/4) a₀/a_c.

This is a duration ratio in count units if a₀/a_c comes from independent dynamics. With equal leaf intervals supplied instead, it estimates the lapse ratio .48999962. Those are opposite uses of one equation. In particular the two panels do not show that a local visible clock runs at half its normal rate relative to another co-located visible clock. The reading is relative to the hub. A counter that ends its gate at a fixed number of events would have a different likelihood.

For total n=N_c+N₀, the conditional law of N_c is binomial with success probability r/(1+r). Classify drift for 4N_c≤n. Allow each proper interval to differ from target by ±1%. Test the closest nuisance endpoints, since the lower-tail probability decreases with the binomial parameter. The [exact finite sums](bridge.log) yield the following worst-case probabilities conditional on n and complete tags.

| n | Claim drift at equal rates | Miss the calibrated drift |
|---:|---:|---:|
| 20 | .03131 | .000780 |
| 50 | .000430 | .00000451 |
| 100 | .00000200 | 9.52×10⁻¹¹ |

The classifier includes zero interior counts. The continuous ratio estimator is withheld when either count is zero. At n=100 and exact gate calibration the missing probability is .0036804. Conditional on both nonzero, the mean fourth-root ratio is .48214 and its standard deviation .05724. At n=20 the mean rises to .53439 and missing probability to .326. The conditional Fisher information for log(a_c/a₀) is 16nr/(1+r)², or 82.46 at 100. Unknown log gate ratio has the same score. The joint Fisher matrix has rank one. A location-dependent retention ratio of .05764783 can fake this clock signal without changing the lapse.

For a fixed exposure abstain at n<100. At a true total mean ≥200, abstention is bounded by exp(−25). For n≥100 the conditional errors are bounded by exp[−100 D(1/4 || q)] with q the worst-case binomial parameter and D the Bernoulli relative entropy. The bounds are 1.43×10⁻⁵ and 4.78×10⁻⁹. The design mean 200 corresponds to a reference hub duration 6.1651 ν^(−1/4) at nominal rates. Larger pooled counts can come from disjoint small patches. Without an event-density calibration there is no guaranteed window both sufficiently populated and small compared with curvature radii.

## Length test with separate labels

Use no count from the clock test. In each panel place vertical endpoints O,F at one comoving position separated by 2L in leaf time. Place P laterally at .4L and at their midpoint in time. This is a design choice. The reader needs only the tagged order. Let s=√(n_OP/n_OF) and j=√(n_PF/n_OF). From squared timelike intervals the fractional hub time and radius of P are

    t=(1+s−j)/2,      ξ²=t²−s,       n_OF^(1/4) ξ=(κν)^(1/4) b Δℓ_L.

In particular this reconstructs a spatial separation relative to the vertical geodesic even without declaring the probe time to the reader. It uses the rest line to define space. Divide these last outputs between two independent panels for a hub length ratio, then multiply by b_ref/b if comparing leaf lengths. At equal prepared leaf arm lengths, a unit-map reference and the core give b=.99. Changing a alone does not change this output at fixed arm. To infer absolute length, the rate ν and b are still needed. A preparation error in the arm or effective density can impersonate a change of b. For instance b=.99 and an arm longer by 1/.99 yield the unit-map spatial output. Under a common local density change, the clock and ruler both scale by the same fourth root. Their dimensionless relative anisotropy survives if the local gate and arm calibrations are trusted.

N_OP,N_PF are disjoint portions of N_OF. Their means in the nominal core are each .00925706 of n_OF. Avoid an independence assumption by a simultaneous union bound. For each mean μ use relative tolerance √(3 log(1800)/μ) when below one, with two-sided Poisson error at most 2/1800. Nine counts cover the reference and both alternative arm panels at ≥99%. Compare the reconstructed output to a rival b=1 with the same core lapse. This is a measurement rival, with no assertion it solves the same local field equations.

| Core mean n_OF | Enclosure for .99 | Enclosure for 1 |
|---:|---:|---:|
| 10⁴ | .68398–1.47322 | .69473–1.48445 |
| 10⁶ | .95446–1.02713 | .96448–1.03713 |
| 10⁸ | .98637–.99364 | .99637–1.00364 |

These are sufficient exposures, without a minimum claim. With ±.1% independent arm mismatch at 10⁸ the first bound overlapped. The revised enclosure reuses the correlated variables. In the interval square for s,j with |s−j|<1, ξ²=1/4−(s+j)/2+(s−j)²/4 decreases in each. Taking the true extreme corners yields .98613–.99388 versus .99611–1.00390. All numerical statements use exact rationals or Arb bounds under the Poisson assumptions. Curvature biases and delivery errors sit outside these intervals.

## What would identify an event rate?

Rescaling all durations and lengths by λ, frequencies and masses by 1/λ and ν by 1/λ⁴ preserves all order and count laws, including jointly nested diamonds. The dimensionless ratios a,b are unchanged. An independent calibrated mass, period or length could set the conversion or permit measurement of ν in external units. None is generated by the counting rule. Even with perfectly known a,b the equal-record fundamental metric remains allowed, as does the [nonstationary thinning rival](../../LAW-0222/records/README.md) when its extra apparatus is granted. No microscopic dynamics for the event rate or count-to-leaf couplings follows. In the strictly hub-local version, the cone obstruction precedes the question of rate.

Run **bash replay.sh** with the parent packages. [Z3](bridge.log) checks four reduced impossibilities and three nuisance witnesses. The Poisson likelihood, volume reduction, cone interpretation and observability assumptions are analytical. The [full parent limitations](../../LAW-0222/README.md) on wave propagation remain.
