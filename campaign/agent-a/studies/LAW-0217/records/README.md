# A sixth-power clock and arm below the first non-null separation

[Freeze](plan.md) · [Lean](Tiny.lean) · [Scores and certificates](read.log) · [Onset extension](onset.md) · [Replay](replay.sh)

**Independent measurement audit.** In the proposed compact chart, a bounded flag can recover duration and arm ratios from different observations. Record whether an external open causal diamond contains at least two visible events. Below the model's gap, its probability is exactly proportional to the **sixth** power of the diamond's proper duration. This survives common independent loss. An incomparable pair gives a second, sharp threshold test. The analysis assumes the stationary Poincaré-invariant law, finite ordinary second moments and positive null-pair intensity established in the parent study. The numerical experiment samples conditional labels. It is neither a Haar sampler nor independent evidence for those assumptions.

## Why six?

Use the ambient integer form 2BC+y·y with y in signature (+---), and primitive null representatives b(1,x,−x²/2), 1≤b≤2. Let T be the proper duration of an open diamond, measured in the chart units. Order the times of two interior points as 0<t≤u<T. Their spatial distance d is strictly below t+T−u by the triangle inequality in the diamond rest frame. Thus |σ|=|(u−t)²−d²|<T². Their ambient inner product −bcσ/2 is an integer. Below T*=1/√2 this forces σ=0. The strict interior condition also works at equality. [Tiny.inside and null](Tiny.lean) verify the strict subgap implication. Two different primitive vectors with positive b cannot give the same event. Any three mutually null-separated points on Minkowski space lie on one null line by equality in the Euclidean triangle inequality. Hence every occupied diamond here contains a single chain.

Write ρ for ordinary visible intensity and C for the **unweighted** future-null coefficient in the visible Palm displacement measure, including all multiples, without the saturation restriction used for propagation. Then the ordinary count N obeys

    E N = ρ πT⁴/24,     E[N(N−1)] = ρ C π²T⁶/288.

Indeed, fixing the later point at chord τ from the bottom, integrate δ₊(σ) over its past inside the diamond. In the chord rest frame the radial integral is ∫₀^{τ/2}2πr dr=πτ²/4. For the later point use u=t−r and v=t+r. Volume is π(v−u)² du dv/2 with 0<u<v<T and τ²=uv. [Tiny.sheet](Tiny.lean) gives the polynomial integral T⁶/72. Double the future-pair answer to count both orders. In particular the tiny-diamond Fano factor is 1+πCT²/12−ρπT⁴/24. The conditional distribution below makes no Gaussian approximation to this count.

**Analytical scaling of a bounded statistic.** For each future-null pair X,Y mark the set of all real numbers z for which X+z(Y−X) is a visible site. This locally finite set contains 0 and 1, and is unchanged by Poincaré transformations. The stationary measure of pairs restricted to any measurable mark class is invariant and bounded by the finite-on-compacts unmarked pair measure. By transitivity on nonzero future-null displacements and uniqueness of invariant measure on this homogeneous space it is a constant times d⁴X δ₊((Y−X)²)d⁴Y. Thus a common probability on marks factors out of the joint pair measure. This does not assume independence of different pairs in the same sample.

Inside a tiny diamond all its points lie on this line. For each contributing pair, N can be read exactly from the mark and the segment of that line inside the diamond. Count each pair with weight 2/[N(N−1)]. Their sum equals 1 if N≥2, zero otherwise. When scaling the diamond, X,Y and the line segment together by T, the weight as a function of the mark is unchanged. The pair measure scales as T⁸/T². This proves

    Pr(N≥2) = c T⁶,     Pr(N=j) = c_j T⁶ for each j≥2.

Here insert the extra indicator N=j to obtain the second identity. Positive pair intensity implies c>0, and c≤8 by the threshold. The entire point process need not be scale invariant. Independent common point losses preserve the symmetry and positivity for nonzero efficiency. A conditioned site as the lower tag, a preferred detector frame in the losses, or sampling only a special intersection of lattice orientations would need fresh proofs.

**Different efficiencies.** For per-point efficiency p fixed by setting, the first moment scales by p and the second factorial moment by p². Hence (E N)²/E[N(N−1)]=ρ T²/(2C), using pre-loss coefficients on the right. This calibration cancels even different constant independent efficiencies across settings ([Tiny.thinning](Tiny.lean), [Z3](read.py)). It requires factorial counts and is costly. Infinite third moments make the usual empirical factorial average have infinite variance. The bounded flag avoids this difficulty, at the price of a common efficiency law. A hidden per-setting veto retaining 1/64 of the larger diamond's flags fakes equal flag probabilities at T and 2T below the gap. Z3 verifies this rival. A global rescaling of the chart length unit and apparatus together remains undetectable.

## Independent duration and arm trials

Take T₀=.5. Each tag displacement (time, signed arm displacement) is expressed in units of T₀. All other spatial coordinates vanish. The reader sees only the label and a single coincidence flag on each offered trial. The clock panel uses C=(.75,.25) and A=(1,0). The arm panel uses a fresh A and B=(1.2,0), U=(1.2,.7), V=(1,−.7). Tags are external, with common detection conditions. They can be tested in separate preparations. The apparatus supplies two parallel static stations, light speed one and endpoint identities. Their centers need not be synchronized. All five true chords lie strictly below the gap. No retained event is forced at a tag.

Independently choose each panel's offered labels uniformly. Use fresh independent preparations and include silence and singletons as zero flags. With common c the mean rates per offer are 9c/1024 and 497601c/25600000 respectively. For M flags the expected number of offers in each experiment is M divided by its rate. The coefficient c is not calibrated here. A single translation-mixing sample does not guarantee the independence of these trials at finite offsets. With a finite exposure budget, incomplete runs must be reported. No success guarantee by a fixed deadline follows.

The labels of successive successes are independent with probabilities proportional to Tᵢ⁶ under this sampling law. [read.py](read.py) samples exactly these model probabilities up to floating-point random generation. Estimate each chord by the sixth root of its accumulated flag count. With the same symbols now denoting estimates, read C/A for duration and independently read

    k=(A+B)/2,    Δ=(U²−V²)/(4k),    arm/k=√(k²+Δ²−(U²+V²)/2)/k.

This follows by U²=(k+Δ)²−arm² and V²=(k−Δ)²−arm². The arm uses neither clock C nor an atomic reference. The supplied Planck conversion never enters. A directly observed duration or length standard could normalize either panel but would supply the unit.

| Model conditional trial | C/A | Arm/k |
|---|---:|---:|
| Target | .707107 | .636364 |
| First 1000 flags per panel | .711693 | .646255 |
| First 1000000 flags per panel | .708049 | .636597 |
| Same large data, wrong fourth roots | .595793 | .727725 |
| Dilute ordinary Poisson coincidence prediction, sixth roots | .629961 | .701491 |

**Numerical and certified conditional checks.** Ordinary Poisson coincidence probabilities at small intensity scale as half the squared mean, giving eighth powers. For the proposed law the probability that any of the six label totals differs from its mean by more than 3% is at most Σᵢ 2 exp(−10⁶ pᵢ .03²/3) by the binomial multiplicative Chernoff bound. Arb gives <.000673. Propagating this entire simultaneous box bounds relative clock and arm errors by 1.01% and 2.58%, below the 5% criterion. This controls a bounded flag at a specified number of accepted draws. It does not require estimating the variance of the pair count.

## A threshold from incomparability alone

**Exploratory analytical result after the first scores.** The probability of a non-chain is zero through T* and strictly positive for every T>T*. For sufficiency take an equal-time spacelike pair of length √2/b<T with 1<b<2. Its lifts have inner product one. The primitive ambient pair e_B,e_C has the same Gram matrix. An isometry taking one pair to the other can be chosen in the identity component since the complement has both signs to adjust orientations. An open patch of lattice orientations preserves the strict inequalities and hence has positive Haar probability. In contrast ordinary Poisson samples allow incomparable pairs at every positive T.

A more precise prediction concerns the approach from above. Let D=T²−1/2. In a sufficiently narrow band above the threshold all ordered incomparable pairs have ambient inner product one. Write their invariant measure in the chart as

    K b³c³ db dc d⁴x d⁴y δ(−bcσ/2−1).

The factors b³ and c³ follow by integrating out the last coordinate using the respective ambient null equations. Uniqueness of the invariant measure for pairs with this Gram matrix gives K positive and finite by the ordinary second moment and the open patch. K includes all orbit multiplicities.

Center the diamond at zero. Set radii r=T/2−x₁ and q=T/2−x₂, times |t|<x₁ and |u|<x₂. Integrating the relative angular cosine leaves 8π² K b²c² r q times dx₁ dx₂ dt du db dc wherever 2/(bc)+(t−u)² lies between (r−q)² and (r+q)². In this narrow band x₁,x₂,β=2−b,γ=2−c are O(D), the lower bound is automatic, and the upper bound to leading order is

    √2 (x₁+x₂) + (β+γ)/4 ≤ D.

Rescale by D. The new domain is bounded, the limiting boundary has zero volume, and the density tends to 16π² K. The two time integrals give 4x₁x₂. The remaining β,γ area to leading order is 8[D−√2(x₁+x₂)]₊². By [Tiny.triangle](Tiny.lean) the unit triangle integral of xy(1−x−y)² is 1/360. The expected ordered incomparable count is therefore asymptotic to (16π² K/45)D⁶. This supplies an upper bound on non-chain probability by the first moment. A matching lower order follows by restricting the selected pair e_B,e_C to a compact small patch in the group around one limiting configuration. The orbit map to Gram-matched pairs is a smooth submersion, so that patch projects to a smooth density bounded below on a smaller neighborhood. Its projection to the lattice quotient can be taken injective by discreteness. Restricting the pair's first spatial direction to a fixed small angular patch still captures a positive fraction of the D⁶ volume, as the second direction approaches the antipode. The probability is consequently of order D⁶, without identifying its exact coefficient.

This threshold is a prediction in the specified model units. The ambient integer normalization, chart window, comparator geometry, physical mapping of the unit and independent preparations are supplied. A fundamental metric producing the same statistics remains allowed.

Run bash replay.sh in the root study's pinned Python, Lean and Mathlib environment. The four-dimensional geometry, invariant disintegration, threshold asymptotic and concentration argument are analytical. The five Lean theorems use Mathlib v4.19.0. No physical shots were taken.
