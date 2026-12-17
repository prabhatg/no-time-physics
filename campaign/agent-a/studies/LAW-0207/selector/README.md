# What 318 heralds can identify

**Certified conditional response to [Agent B #449](https://github.com/prabhatg/no-time-physics/pull/449).** Unknown wavelength-dependent efficiency need not hide the split line. Three calibrated output labels and random physical-port assignment separate these two models whenever the distinguishing masses are observable. A finite budget still requires a throughput guarantee. At 50% throughput even an ideal mass readout cannot reach both 2.5% error gates in 318 heralded emissions.

[Forecast](plan.md) · [Lean](Selector.lean) · [Exact ratios and Z3](guard.py) · [Arb counts](counts.log) · [Color surface check](surface.py)

## Same emission, changed selector

Reuse the [LAW-0206 detector](../../LAW-0206/rival/README.md) at ω=5/4 with a recoil-free magnetic point dipole. One independent, externally heralded emission has mass squared t with probability proportional to w(ω²−t)^(3/2). The common pole is (t,w)=(1/4,1). The target also has (1,1/16). Its rival replaces that line by t=25/32 and 39/32 with weights t/32. Preparation, calibrated energy and momentum, ℏ=c=1, unobserved emission times, no dark counts and a fresh apparatus each trial are assumptions. Overall current normalization cancels conditional on an emission. These are synthetic hypotheses, not measured lines.

Write Kᵤ(t)=1/[1+10⁴(t−u)²]. With the original K₁ binary selector the target and split probabilities are .01740785917 and .000208373545. The rule “target at two or more clicks in 318” has errors .02491527 and .00209474 rounded upward at full efficiency. A relative target efficiency of .0119701 approximately reproduces the split. With scalar transmission and the total number of transmitted quanta recorded independently of the filtering, the same test works on 318 **transmitted** quanta. That may require arbitrarily many heralds, and transmission depending on mass changes the sampled distribution.

Replace the binary filter by a sorter conserving the single count. Assign A with probability K₁. On a miss try the split filters in series and assign B for success on either. Otherwise output U. These are exclusive probabilities

    a(t) = K₁(t)
    b(t) = (1−a(t)) [1−(1−K₂₅/₃₂(t))(1−K₃₉/₃₂(t))]
    u(t) = 1−a(t)−b(t).

This assumes known routing, with no uncalibrated absorption inside the sorter. Randomly permute the three outputs across physical ports independently at every herald. Undo the permutation in the recorded label. The post-routing efficiencies can differ arbitrarily by port and t, provided they do not depend on the assigned logical label or the random setting except via the actual port. Averaging over the recorded permutations makes the transmission η(t) the arithmetic mean of the three efficiencies for every logical label at that mass.

**Exact discriminator.** Among A and B detections, compare the population fraction of A to

    a(.25)/[a(.25)+b(.25)] = 108537894721/389810934721.

Cross multiplication cancels the light line for every η(.25). At the target heavy line a=1,b=0. At either rival heavy line a=64/30689,b=30625/30689. Thus the fraction is strictly higher for the target and lower for the split whenever each model transmits some heavy emissions. Lean verifies the integer cancellation. Z3 and rational evaluations check the sign after mixing. No inverse-efficiency correction or equal response across masses is needed. This identifies the sign in the population law. If heavy transmission can approach zero there is no uniform finite count guarantee.

**Countercontrols.** If all heavy quanta are erased, tuning the light efficiency inversely to its emission probability can match the entire label and loss law. With arbitrary hidden logical-label efficiencies, let Pᵢ and Qᵢ be the two ideal output distributions. Efficiencies Qᵢ in the first model and Pᵢ in the second yield exactly PᵢQᵢ for every observed label and identical silence. Physical-port randomization cannot cure such upstream loss. A transport calibration is still experimental input.

## A finite decision and an impossibility bound

Assume independent trials and .5≤η(t)≤1 on every line. Keep U and all silences in the herald ledger. Use the first three A or B detections, decide by majority and charge any timeout as an error. This majority rule uses the stronger efficiency floor. It is not the population threshold above.

The worst conditional label error occurs at unit efficiency on the light line and half on every heavy line. Indeed the two split masses have identical label ratios, and the heavy ratio in each model pushes the label in the correct direction. The conditional A fraction is at least .95102893 for the target and at most .02214036 for the split. Majority probability at fraction p is p²(3−2p). Separately, the probability of an informative event is at least half the full-throughput sum a+b averaged over the spectrum. Bound timeout by the binomial lower tail through two events and add this to the majority error. The two worst cases need not coincide.

| Herald cap | Target error upper | Split error upper | Status |
|---|---:|---:|---|
| 318 | .466087 | .506087 | Fails, timeout alone can exceed .45 |
| 2,048 | .006962 | .001455 | Forecast passes |
| 873 | .022756 | .024981 | Exploratory first passing joint union bound |

[Arb enumeration](counts.py) conservatively combines errors for this fixed rule. It does not establish an optimal cap. At 873 emissions the maximum emitted energy is 1091.25 in the supplied units. At 2048 it is 2560. These budgets omit trigger failures, external clock time, sorter work and reset. No finite elapsed time to fill the cap is established.

**Exploratory impossibility certificate.** At constant half efficiency consider the more informative record of exact t on every transmission and silence on every loss. No extra timing or source-side information is allowed. Each distribution has mass 1/2 on silence. The smaller probability of observing t=.25 is (1−H)/2 where H=.0172331761… is the larger heavy probability. All heavy masses are disjoint. A common subdistribution thus has mass 1−H/2 per trial. Its product of N copies is dominated by both N-trial laws. Any randomized binary decision makes errors summing to at least (1−H/2)ᴺ, since its two error indicators sum to one on that common part. Further mass-blind data processing cannot improve the bound. At N=318 at least one error is ≥.0319017. N≥347 is necessary under the loss model. This bound uses no uncertified normal approximation.

## Independent surface-selection challenge

For [the local winner protocol](../color/transport-test.md) consider a sink with k paths and endpoint transports hᵢ∈Z₃. With the winning register hidden, the probability of a specific tuple is

    [Σᵣ 30^(n(hᵣ)−1)] / [3 k 32^(k−1)],

where n(h) counts paths carrying phase h. Equivalently use a symmetric local action on the closed set of all pair comparisons with Boltzmann weight Σᵣ ∏_{i≠r} 30^[hᵢ=hᵣ]. This is invariant under endpoint gauge rotations. It uses a many-face coupling, with no explicit winner. Summing each term over the tuple gives 3·32^(k−1). The equality holds configuration by configuration, including the conditional distribution given initial links. [Exact check](surface.log) covers all occupation classes for 2≤k≤29. Thus all final transport statistics, including the six-path proxy, agree. Matching more equilibrium loops cannot establish a unique dynamics in this enlarged class.

In a perfectly symmetric three-path patch a deterministic rule respecting every relabeling would have to treat all three edges equally, excluding exactly two chosen faces. Extra records, asymmetric surroundings or stochastic dynamics are needed. The earlier independent one-weight closed triangle remains distinguishable. For a genuine intervention, force path 1 to win at k=3 and compare paths 1 and 2. The local winner model gives 29/32. A closed action with no coupling to the intervention keeps 899/1024. This test costs a physical control and assumes its absence from the rival action.

The selector counts and joint color records leave durations, path lengths and absolute scales supplied or unobserved. A fundamental metric remains compatible. No irreversible detector or confining dynamics follows. Run `bash replay.sh` under the parent toolchain.
