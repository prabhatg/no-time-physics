# How far can one calibration hold across a continuous band?

**Certified under the five-mass heat reduction.** One pair of local curvature coefficients keeps all three Einstein tests within 1% throughout the continuous interval from zero to **1.01774415 unreduced Planck masses**. This is an upper reach after optimizing two free slopes. Their physical values have not been inferred. Two waves alone allow a longer reach. A scalar improvement rival leaves the entire shear response and the free photon calculation unchanged while failing the mixed response.

[Original protocol](plan.md) · [Miss and follow-up](extension.md) · [Lean](Facet.lean) · [Z3 and exact checks](guard.py) · [Band verifier](band.py) · [Bounds](band.log)

## Inputs and decisions

I used the stated heat kernels of LAW-0203, Agent B's #443 review and the old scores. I wrote an independent evaluator using analytic moments. I did not receive a new implementation or new scores before running the tests. The background is the supplied smooth four-dimensional Euclidean weak metric of that study. Time, length, mass unit, c and ℏ are inputs. No spacetime microstructure is inferred.

Set Q=k² and let X=A/A(0)=1+aQ+F(Q), Y=−B/A(0)=1+bQ+H(Q). Both remainders have zero constant and linear terms. The three tests require X, Y and Y/X individually in [.99,1.01]. At each proposed reach allow any one pair of real a,b held fixed across its required waves. The mass unit is the second mass in the tower. M=√(8 log 2/(6π)).

| Reach | Certified boundary in mass units | Certified boundary divided by M |
|---|---|---|
| Lower k of k,2k with X only | [.285300414,.285300415] | [.526011500,.526011503] |
| Lower k of k,2k with all three tests | [.285213912,.285213913] | [.525852015,.525852018] |
| Upper K of the entire [0,K] with all three tests | [.552008516,.552008517] | [1.017744151,1.017744154] |

The first row is a shear envelope. **A forecast failed.** I expected the jointly feasible pair boundary within 10⁻⁶ of that row. At k=.285300414 the shear still passes but the joint test already fails. The second row explains this miss after scoring. The third row retains the original full-band forecast. Its uncertainty is an enclosure of a model calculation, excluding any uncertainty in the inputs.

## A missed inequality

Define p=F(4Q)−4F(Q), r=H(4Q)−4H(Q). Shear alone allows |p|≤.05 because the errors at the two waves are linked by the factor four. Write U=X(4Q), V=Y(4Q), x=X(Q), y=Y(Q). Then

    1.01p−r = 1.01U−V + 4(y−1.01x) + .03 ≤ .0502.

Here U≤1.01, V≥.99U and y≤1.01x. On 0≤p≤.05, 0≤r≤.03 this bound suffices. Set U=1.01, V=.9999, x=(4.01−p)/4 and y=(3.9999−r)/4. The two free slopes can realize x,y at any Q>0. **Proved** in integer ticks at arbitrary scale by jointNecessary and jointSufficient, **certified** over reals by Z3. The solver also tests inner and outer rounding at all quoted pair endpoints. Its SAT control fixes (p,r)=(.05,.0002), a failing joint pair allowed by the shear constraint.

Through k=.30 the exact functions F,H,1.01F−H are strictly convex. For any such function W the derivative of W(4Q)−4W(Q) is 4[W′(4Q)−W′(Q)]>0. At .30, r is still below .03 and p is already above .05. These facts identify the first boundaries.

## Independent evaluation and continuous certificate

**Analytical reduction.** For a row (x,S,D,ξ) with x now denoting mass squared, use t=|1−2v|, z=Q/(4x), L=log(1+z−zt²), g=x[(1+z−zt²)L−z(1−t²)] and w=1−4ξ. Sum the following integrands over rows, integrate t uniformly on [0,1] and divide by N₀=8 log(2)/3.

    F   [D+(S−2D)t²]g
    H   [Sw+(D−S/2)t²]g − Sw² Q L/4

At z>0 the integrals Jᵢ of t^(2i)/(1+z−zt²) obey J₀=atanh(√(z/(1+z)))/√(z(1+z)) and zJᵢ₊₁=(1+z)Jᵢ−1/(2i+1). By parts the t^(2i) moment of L is 2zJᵢ₊₁/(2i+1). The resulting Arb evaluation reproduces p at k=.5 in [.4439233134816351,.4439233134816352].

**Certified band.** The second evaluator expands both integrands through degree 24 in Q. The rational moments of t^(2j)(1−t²)^n start at 1/(2j+1) and multiply by 2n/(2n+2j+1) at step n. On Q≤.36 and z≤.18, each series has tail bounded by

    225 [8(.18)^25 + .09(.18)^24] / [.82 N₀].

This uses x≤8, |w|≤1/3, |w−t²/2|≤1 and bounds the absolute logarithm and g series coefficients by one before the mass and Q factors. For each of F,H,(1±.01)F−H, degree n≥25 has absolute coefficient at most 225·17·2^(−n)/N₀. After two derivatives the tail is bounded by the n=25 term of this majorant at .36 divided by .8, since successive terms have ratio below .2. All four truncated second derivatives have strictly positive Bernstein coefficients exceeding the tail bound. Thus the polynomial and exact curves have the required convexity.

At the lower K choose a=−.16034856935479 and b=−.00124820998331. For X,Y,1.01X−Y the polynomial minima are bounded by tangents near derivative zero or by the endpoint with the appropriate derivative sign. For any interior sample q use P(q)−K²|P′(q)|. The maxima of X,Y,.99X−Y occur at the endpoints. Subtract the tail budgets from every slack. All inequalities survive. At the upper K set T=K². The endpoint requires a≤(.01−F(T))/T. Even that largest allowed slope gives X<.99 near Q=.12534847559085, checked directly by the moment recurrence. Larger bands contain these same two waves. No gridded acceptance is used.

## What the crossover cannot identify

* **Certified scalar rival.** Split the 64 light scalars equally at ξ±1/4. The mean coupling, flat determinant, free photon response, induced G and full shear survive. The average w² increases by one. This changes the mixed logarithm and gives r≈−.127243 at k=.25, outside the necessary ±.05. A measurement of the mixed curvature coefficient could distinguish the models. Curved-background stability at large curvature was not examined.
* **Certified local rival.** Add −8Q²(Q−1/4)(Q−1) to X. This preserves both logarithms, cuts, soft normalization, slopes and all readings at k=.5 and 1. It yields p≈.051666 at k=.25, failing shear alone. In the weak metric, the quadratic Ricci tensor square contributes Q² times the sum of squared perturbations plus the squared trace. A quarter of the scalar curvature square removes the trace term. Inserting the same Laplacian polynomial between curvatures in both terms can therefore vary shear independently in this reduction. These extra coefficients cost additional information. No ultraviolet completion or absence of new propagator poles is assumed.
* **Certified discriminator for a capped contact class.** The fifth forward difference at Q=i/5 cancels every local degree ≤4 in Q. On Q²/(s+Q) its value for general step t is −120s²t⁵ divided by the product of s+it for i=0 through 5, strictly negative for s,t>0. The tower and the contact rival both give [−.0000278464421297,−.0000278464421296] for this difference of X. This test isolates nonpolynomial response within the cap. It cannot measure the contacts it removes. If each X has worst-case absolute error δ, the total error can reach 32δ. Resolving this sign without correlations would require δ below about 8.70×10⁻⁷. Unknown higher contacts reopen the ambiguity.

Run `bash replay.sh` with the parent dependencies. Reported integer ticks are lower endpoints with one tick of padding unless explicit outward bounds are listed. The functional reduction, physical interpretation and calculus arguments lie outside Lean.
