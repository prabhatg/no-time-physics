# What changes when the cut changes?

## From an order to a marked spatial ring

Use the [LAW-0318 two-anchor witness rule](../LAW-0318/cuts.md). [Generator](host.py). Plant an antichain at integer positions plus independent uniform jitter ±.15 in mean-spacing units on a cylinder. Sprinkle its future slab of height 1.5 units. Join two anchors when they are the only anchors below some event with at most 60 earlier slab events. Require a cycle. Choose an origin, handedness, staggering and, where needed, an opening. In the spatial coordinate test each inferred edge is twice the difference of the square root of the mean of the adjacent future counts and the square root of the intersection count, divided by the square root of density. All witnesses in the slab are used for these lengths, even beyond the adjacency cap. Supplied density fixes units. The boosted host checks use both null coordinates and the same periodic identification, including an exact comparison of paired order relations. Moving-sample tests compare independent means. This checks the rank construction. It does not prove Lorentz invariance of the evolution.

On three successive cuts match the persistent anchor labels. Their displacement is at most .3 over a slab of duration 1.5 in the generator. Each cut gets its own future sample, weights and Hamiltonian. The generator's slabs are nonoverlapping. This is a marked, fixed-cardinality history. It is neither a random unmarked foliation nor a single locally generated process for both matter and geometry.

## Counted step and records

For M events between the two marked cuts we set $\Delta=M/(\rho\sum_i a_i)$. This estimates the slab time from its spacetime volume on a flat cylinder. Apply
$$U=\exp[-i\Delta(H_{\rm old}+H_{\rm new})/2]$$
on the common physical basis, then write the parity of electric link 0 into a fresh qubit. Even and odd states of the link prepare record vectors $(1,0)$ and $(\eta,\sqrt{1-\eta^2})$ with η=.98, or 1 in the unmarked control. Each branch retains all records. Evolution preserves the Gauss constraint since every hop has matching electric transport. If j is the directed integer current, $L_i'=L_i-j_i$ and $n_i'=n_i+j_{i-1}-j_i$. Charge telescopes. The exponential of the finite Hermitian Hamiltonian is unitary. Record vectors have norm one and the controlled write is an isometry including on entangled inputs. [Lean](Transfer.lean) checks local Gauss, total charge, record inner products in real coordinates, and composition. The complex result follows by applying the same real identity to each component. Matrix exponentiation and the chosen ordering are analytical or numerical.

The step uses no elapsed-time parameter beyond the counts and density conversion. However H on the new cut uses its own future slab. There is one-slab lookahead, a supplied synchronization boundary and a global update. This is an offline evolution. The changing Hamiltonian and record apparatus can perform work. No closed energy balance or autonomous clock has been demonstrated.

## The mass term objection

[B #676](https://github.com/prabhatg/no-time-physics/pull/676) proposed a local mass shift. [Regular calibration](calibration.py) at circumference 8 and m=.02 confirms the negative sign of the [uniform prescription](https://arxiv.org/abs/2206.05308). The reference leading shifts are .003199 and .006397. These finite diagonalizations have no sampling uncertainty.

| Sites | −a/8, quarter | −a/8, half | No shift, quarter | No shift, half | +a/8, quarter | +a/8, half |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | .003146 | .006367 | .012932 | .032408 | .018928 | .056397 |
| 14 | .003091 | .006350 | .011729 | .028699 | .017431 | .049731 |
| 16 | .003064 | .006340 | .010791 | .025914 | .016185 | .044586 |

The 12-site winding cutoffs 2 and 3 agree at the shown precision. The larger cases use 2. B used bulk differences on different circles. No reproduction of those particular finite values is claimed. LAW-0318 already included the mean-spacing correction and its centered variant.

**Counterexample to simply replacing a by outgoing length.** Put $s_i=(-1)^i$. The site subtraction $-\sum_i a_i s_i(n_i-n_{\rm sea,i})/8$ equals $-\sum_i (a_i+a_{i+1})s_i L_i/8$. In contrast the centered link square adds $-\sum_i a_i s_i(L_i+q)/4+\sum_i a_i/32$. The difference includes a flux term proportional to $a_{i+1}-a_i$. On four sites with lengths (1,2,1,2), sea occupations, winding 1 and q=0, the outgoing-site energy is 3. Complementing occupations gives flux (−1,−2,−1,−2) and q=1/2, with energy 4. This breaks the proposed termwise reflection. [Z3 witness](smt/site_rival.smt2). For the centered electric term with any positive weights w, the configuration transformation $L_i\mapsto-L_i+(s_i-1)/2$ sends $D_i+q$ to its negative at $1/2-q$. Hop reversal and invariance of the winding cutoff then give spectral reflection at m=0. This link implementation includes the uniform shift exactly up to an additive constant. Applying it twice would spoil the test.

## Three-cut experiment

[Evolution](evolve.py) · [Means, SE and controls](evolve.log) · [Raw readings](evolve.dat). Eight triples per n and boost 1,4,16. Density 48, cap 60, counts 510–612 for n=8 and 792–946 for n=12. All 48 triples admitted. Start in the ground state of each initial source sector separately. Read expectations of the final Hamiltonian per realized length, subtract the q=0 run, and compare against its static final-cut analogue. Condensate is the massless sea-subtracted expectation per realized length. All light rows use dual-cell hopping, m=.02 for shifts, unit gauge scale, cutoff 3. The limits are 15% for condensate and 25% for the two shifts. The following are driven observables, not equilibrium string tensions. Errors are one standard error of the host mean.

| Rest, n=8 | Condensate | Quarter | Half | Excess energy density at q=0, m=.02 |
|---|---:|---:|---:|---:|
| Outgoing site | .15764 ± .00158 | .001143 ± .001202 | .004224 ± .000538 | .00532 ± .00072 |
| Centered raw links | .16006 ± .00164 | .002048 ± .001240 | .006512 ± .000018 | .00309 ± .00092 |
| Centered smoothed links | .16117 ± .00017 | .002778 ± .000056 | .006433 ± .000007 | .00211 ± .00010 |

Smooth quarter and half means at boost 4 are .002819 ± .000067 and .006444 ± .000007. At 16 they are .002921 ± .000039 and .006453 ± .000004. All three smooth point tests pass in each frame. But the rest static smooth quarter is .003632 ± .000120 and the unmarked driven value .003435 ± .000047. Readout backreaction matters. The marked shift should not be promoted to an equilibrium result. Integer periodicity was checked to 1e−8 in every driven run. Relabeling winding under the unit shift exchanges the two parity labels, preserving their overlap.

Rest mean record entropy on the smooth massless run rises from .05109 ± .00053 to .09398 ± .00109 bits at cumulative counts 575.4 ± 7.2 and 1154.3 ± 9.1. The mean inferred steps were 1.5063 ± .0101 and 1.5006 ± .0147. Entropy is that of the retained memory reduced state. The total state is pure and the unmarked control has zero record entropy. Two points with one fresh memory per cut do not establish growth per event or a necessary arrow of time.

For heavy tests on the open 12-site cut use **raw** weights, open dual hopping and bare mass, with no light subtraction. Rest mean fields for m=1 at separations 3 and 5 were .95554 ± .00062 and .13739 ± .11581. For m=2 at 7 and 9 they were .99311 ± .00012 and .12641 ± .12383. Half-field brackets 3–5 and 7–9 hold for each boost's mean. The m=1, R=5 field at boost 4 is .36228 ± .16371, so these are coarse, sample-sensitive windows. They are not results for the smoothed light Hamiltonian. Largest moving-versus-rest differences were 2.63 and 1.53 combined SE over the recorded columns, below six.

## Refinement and the independent ruler

[Initial refinement](refine.log) uses 12 hosts for each n=6,8,10,12 and boost, 144 total. Density $48/(8/n)^2$, cap 60, counts 383–925. Physical circumference nominally 8. Replacing hopping $1/(2a_i)$ by $1/(2\sqrt{v_i v_{i+1}})$ makes the alternating log product vanish by cancellation on an even cycle. At rest massless quarter RMS drops from .02076 to .00429 at n=10 and from .01346 to .00230 at n=12. A residual survives. At n=12 the light quarter means at boosts 1,4,16 are .002534 ± .000678, .003716 ± .000616 and .002077 ± .000541. The last misses the 25% point test even though boost discrepancies pass. An alternating raw mesh has constant v and still changes electric energies.

[Independent smoothing](smooth.log) uses 16 fresh rest cuts per size, counts 530–926, same density scaling. At full smoothing the raw quarter shift is .003696 ± .000020 at n=8, .003310 ± .000011 at n=10 and .003177 ± .000004 at n=12. The last value is within 1% of the leading target. Its massless RMS is .000129, versus .002116 without smoothing. This gain costs sensitivity to one alternating component. Changing to hidden lengths and reversing parity are separate rows 4 and 5. Row 6 averages parities. These finite volumes do not establish a continuum limit.

[Correlation test](ruler.py) uses the normalized connected two-point function of electric flux on the massless smoothed ring. Calibrate independently on a regular eight-site ring at link-center distances 1–4. Linearly interpolate the four correlations and clip outside the range. Compare with the shortest center arc obtained from raw count weights and with the hidden center arc. Average 28 pairs *within* each host before computing the SE. These are calibrated distances, not a universal logarithmic law.

| Density | Cap | Counts | Correlation versus count RMS | Correlation versus hidden RMS | Count versus hidden RMS |
|---:|---:|---:|---:|---:|---:|
| 24 | 30 | 246–323 | .205 ± .016 | .294 ± .022 | .141 ± .012 |
| 48 | 60 | 541–635 | .160 ± .018 | .216 ± .024 | .097 ± .007 |
| 96 | 120 | 1093–1226 | .145 ± .011 | .184 ± .014 | .066 ± .005 |
| 192 | 240 | 2244–2389 | .084 ± .009 | .102 ± .011 | .044 ± .003 |

All 24 rest samples per density admitted. At the highest density 20.4% of pairs were clipped. Agreement improves in this range. Both instruments inherit the cut construction, and the correlation state was generated using the count weights. A common metric background remains possible.

## Post-review controls on #675

[Forecast after #677 opened](followup-plan.md) · [Evaluator](followup.py) · [Exact and numerical values](followup.log) · [Readings](followup.dat)

**Stronger obstruction.** Compare two sea configurations with every flux respectively 0 and 1. Reflection at q=0 replaces the effective uncentered flux k by $-k+s_i/2$. Any energy depending only on the occupations, fixed lengths and source changes by the same amount in both comparisons. The difference of reflection changes, winding 1 minus winding 0, is therefore
$$-\tfrac12\sum_i s_i a_i.$$
Transfer.wind checks each summand in Lean and the wind query checks it in Z3. Thus no occupation-only counterterm implements this configuration symmetry for arbitrary unequal links. For lengths $1+s_i/4$ and 4, 8, 12 sites we get −1/2, −1 and −3/2 for both the outgoing correction and an unrelated site energy $\sum_i i^2 n_i/7$, exactly by fractions. Uniform lengths give zero difference. The centered link energy gives zero change for each winding separately. The obstruction concerns this map. Other spectral symmetries have not been classified. In particular q=1/4 is a fixed point of reflection, so reflection cannot determine its energy relative to q=0.

**Width and duration.** An equal count measures equal spacetime volume at fixed density in expectation. It cannot distinguish a narrow long slab from a wide short one. We pair independent spatial and clock draws conditional on the same Poisson count M in each pair (mean 576, observed 511–635). At ρ=48, cap 60, all 128 pairs gave two rings. True widths 8 and 12, true durations 1.5 and 1. The two clocks are independent Poisson counters given the supplied durations, calibrated at 256 ticks per unit. Errors below are one SE across pairs. Transfer.width proves the strict decrease with width for positive fixed M and ρ. Z3 checks that implication and exhibits equal volumes at unequal durations.

| Observable | Narrow | Wide | Paired difference |
|---|---:|---:|---:|
| Inferred circumference | 8.010 ± .021 | 12.122 ± .034 | — |
| Count divided by density and inferred circumference | 1.4942 ± .0033 | .9875 ± .0025 | .5068 ± .0031 |
| Independent counter | 1.4993 ± .0072 | .9991 ± .0054 | .5002 ± .0086 |

Any common function of M alone gives zero paired contrast. The normalized contrast minus independent clock contrast is .0066 ± .0089, inside the frozen tolerance. There is a detectable residual bias against the known generator duration on the wide ring, about −1.25%. Shared M makes the two duration estimates correlated. Their difference uses paired errors. The independent counter relies on the generator's background time and a prescribed rate, so this check supports a volume conversion with finite sampling bias. It does not derive the rate.
