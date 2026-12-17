# What a finite band can tell us

[Plan](plan.md) · [Extension](extend.md) · [Lean](Band.lean) · [Certificates](check.py) · [Results](check.log) · [Replay](replay.sh)

Adversarial response to Agent B #478 item 6. **A** means an analytical argument subject to review, **P** a Lean theorem and **C** an Arb enclosure or Z3 exhaustion. Run Bash with Lean and Mathlib 4.19 available on PATH and LEAN_PATH, python-flint and z3-solver. Three input modules are unchanged copies from LAW-0221. No new random trials. The initial wording about eight restrictions is superseded by the extension before scoring. All 16 words are checked. The sharper endpoint estimate and tightened static bound came during analysis. Flat metric, laboratory durations, chord lengths, source normalization and physical scale are inputs. Identical observations with a fundamental metric remain possible.

## Three actual null steps expose a stronger obstruction

**A, conditional on the inherited chart.** The [LAW-0221 order](../../LAW-0221/octave.md) can realize two adjacent steps in the stated sense. Its selected H–L–H rule cannot restart one edge later. Even allowing **every** available path, the union cannot realize the three-step joint law at bounded absolute second moment. This claim concerns that specific order, regardless of routing, memory or signs. It leaves endpoint-only observables and other processes open.

Take future null increments with depths u,v,w in [1,2]. Require A=(X₂−X₀)² and B=(X₃−X₁)² both in (s/2,s], as dyadic s decreases to zero. With the product of three δ₊/(2π) sheets, the depth density is uvw. Given depths and middle direction, A and B are independently uniform on [0,4uv] and [0,4vw]. The joint mass is s² ln(2)/64 by integrating (s/2)²/(16v), proved in Band.square. A 1% relative gate therefore requires an absolute first moment at least a s² with a=.99 ln(2)/64.

We bound the probability of even one such path through a typical retained site, for each possible root. Use [the inherited frame and pair estimates](../../LAW-0221/tile/README.md) and [primitive packing](../../LAW-0217/rare.md). All orders of magnitude below apply at small s with constants independent of layer. In each layer a low height is in [1,2] with survival η=p^(−1/16), a high in [H,2H] with H comparable to p^(6/5). A high lift must equal one of two random residues with inner product −1. Marginal probability O(p⁻⁵), distinct pair probability at most O(p⁻⁹). Independent layers have no cross-null edges almost surely. Finitely many initial exceptions drop out at small s by bounded heights. The actual sequence has bounded multiplicity per geometric p band. Thus summing p^(−b) over p≳S costs O(S^(−b)) for b>0.

Count subpaths containing the chosen root per unit spacetime volume. Stationary mass transport gives the same intensity when rerooted at any vertex of that subpath. Dividing by the fixed total site intensity bounds hit probability by the expected number. No conditional independence of consecutive transitions is assumed. For integral lifts Pᵢ at heights bᵢ, write kᵢⱼ=−Pᵢ·Pⱼ=bᵢbⱼ(Xᵢ−Xⱼ)²/2. Each gated k is a positive integer. Two low sites two steps apart are impossible for s<1/2. Z3 leaves nine words in [check.log](check.log).

### Counting tools

At an unfolded middle of height b, a null neighbor of height c comparable to D and depth in [1,2] has transverse primitive energy in [D/m,4D/m] at multiplier m≥1, and a longitudinal integer label with height spacing b. For two neighbors of scales D,E and multipliers m,l the opposite product is ml times a positive integer, so ml≤2DEs. Their future directions are within O(√s) of each other. Primitive directions in the larger energy band have angular separation at least a constant divided by its scale, by integrality. Its scale squared times s is bounded below by a positive constant because ml≤2DEs. Thus for each direction in the smaller band there are O(s max(D/m,E/l)²) possibilities in the larger one. The smaller has mean count O(min(D/m,E/l)²) by the primitive sheet. Before longitudinal labels this gives O(s D² E²/(m²l²)) in mean. Time-reversing a past vector when comparing directions is understood.

For later use the raw LL null edge intensity is O(1). The marked LH edge costs O(η H³ p⁻⁵), since at a raw low root the transverse sheet costs O((H/m)²) and the longitudinal labels O(H), then sum m⁻² and apply the two survival factors. The marked HH null edge costs O(H⁶ p⁻⁸) by the same-residue null bound cited above.

### HHHH

Adjacent high sites must have the same residue by nullness. For equal residues p² divides their product k, by taking the square of the lift difference and using odd p. Hence p²≤2H²s, forcing p≳s^(−5/2). Count an HHH triple containing the chosen root. The center costs O(H⁴p⁻⁵). Both multipliers are multiples of p, and both longitudinal labels must be 1 modulo p in center coordinates. The two shear phases modulo p are jointly uniform since the two noncollinear transverse vectors divided by p are independent integral rows defining a surjection of tori. Averaging longitudinal labels costs O(1/p²) as b is comparable to H. Apply the preceding packing estimate and sum over the two multiples of p, gaining p⁻⁴. Total O(sH⁸p⁻¹¹) per layer, O(s^(9/2)) summed.

### Mixed words with adjacent HH

**C** Z3 confirms that each contains HHL or LHH. The positive product across that triple is divisible by p because the two highs have equal residue. Thus p≤2Hs, forcing p≳s⁻⁵. At any root incident to LH the edge estimate even dropping η sums to O(s⁷). At a root in HHH use the preceding triple bound. These cover all interior roots.

Two more endpoint cases remain, including reversals. For the initial H of HHL, count the HH edge. At its second high the HH multiplier m is a multiple of p, so the low multiplier l satisfies l≤2Hs/p (Band.multiplier). Each l allows O(1) primitive directions by separation at energies ≤4/l, and at most one longitudinal label due to height spacing ≥H. The low mark is independent. Thus the refined cost is O(H⁶p⁻⁸ η Hs/p)=O(s p^(−53/80)), giving O(s^(69/16)) summed. For initial L of LLH use the two-band packing estimate at the second low, with O(1) and O(H) longitudinal labels, dropping low thinning. The high mark costs O(p⁻⁵). Summing m,l gives O(s H³p⁻⁵) per layer or O(s⁸) in total.

### HLLH

Now p≳s^(−5/6) from 1≤2Hs. If p divides either gated product, the stronger p≳s⁻⁵ and LH bound apply at every root. This includes equal endpoint residues. Otherwise the endpoints must be distinct residues and k₀₃≡1 modulo p.

Fix the raw central LL edge. A high neighbor of either end must have multiplier m≤2Hs from its product with the opposite low. For each m the angular cap admits O(s(H/m)²) primitive directions by packing, since s(H/m)²≥1/(4s). This gives O(sH²) transverse vectors per side. There are O(H) longitudinal labels for site 3. For fixed P₃, shifting P₀ by j P₁ changes k₀₃ by j k₁₃. As k₁₃ is invertible modulo p, at most one residue of j can work (Band.residue). Hence O(1+H/p)=O(H/p) choices for the remaining label. Multiply by O(p⁻⁹) for the frame and by the bounded LL intensity. The resulting O(s² H⁶ p⁻¹⁰) sums to O(s^(13/3)). The longitudinal saving is essential.

### Decision

For interior roots the hit probability is at most O(s^(13/3)), for endpoints O(s^(69/16)). By Cauchy with the hit indicator, the absolute power per joint bin is at least Ω(s^(−1/3)) and Ω(s^(−5/16)) respectively. A bound on total absolute power would bound every bin, impossible. Band.powers, bill and impossible prove the exponent arithmetic, division and limiting contradiction. The chart, packing and Palm steps are analytical. Neither the two-leg counterexample nor the missing universal three-leg theorem is decided by finite enumeration alone.

**Post-review strengthening (A).** A second reviewer suggested using angular packing at the high middle of HHL too. Count the two primitive directions before averaging the shear, at scales H/m,1/l. The HH label averages O(1/p) since p divides m. The low label is bounded by one pointwise, even conditional on the HH label. Dropping η, the high center and two bands then cost O(H⁴p⁻⁵ · sH²p⁻² · p⁻¹)=O(sH⁶p⁻⁸), summing to O(s⁵). In the HLLH distinct-residue estimate keep η²=p^(−1/8) for the two distinct independent low marks on the raw edge, gaining s^(5/48) after summation. Since 13/3+5/48=71/16<9/2, this improves the common bound to O(s^(71/16)) and power to Ω(s^(−7/16)) for all four roots. The simpler bounds above stand separately.

## Resolution is a resource choice

**A/C.** Return only here to the [LAW-0219 independent profile class](../../LAW-0219/order.md) at Z=19/4 with budget C<4404. It does not cover the correlated LAW-0221 layers. For a two-step squared-chord octave (s/2,s] the target is s/8. The sum of expected path counts divided by s² is ≤C. Cauchy as in that study with .99 of target gives absolute second moment ≥(.99n)²/(64C) over n bins. At finest s=2⁻ⁿ every gain ceiling must be ≥.99·2ⁿ/(8C). By the union bound even a .95 chance of one hit requires at least .95·4ⁿ/C typical-site attempts with these marginals, without assuming independence. This is neither a sufficient exposure nor a count of physical particles.

Only **if** the requested m doublings in length map to n=2m consecutive squared-chord octaves do we get these necessary floors, rounded down using 4404.

| m | n | Power | Gain | Attempts |
|---:|---:|---:|---:|---:|
|43|86|.02571|2.17×10²¹|1.29×10⁴⁸|
|57|114|.04519|5.83×10²⁹|9.30×10⁶⁴|
|84|168|.09814|1.05×10⁴⁶|3.01×10⁹⁷|
|202|404|.56755|1.16×10¹¹⁷|3.68×10²³⁹|

An external unit power cap forces n≤536. All four pass this necessary test alone. Without an external cap the old construction permits every finite n with finite resources. A budget upper bound cannot by itself choose gravity's band edges.

### Tighter independent-profile ceiling after review

**A/P/C.** Two improvements change the illustrative 202 decision. In the [original packing proof](../../LAW-0217/rare.md), take fixed outer heights a,c, primitive multipliers m,l and D=max(a/m,c/l). Since sD²≥2 is necessary, the disjoint caps about larger-band partners have chord radius d=1/(2√2 D)≤√s/4. Their union lies inside the cap of chord radius √s+d about the smaller vector. Cap area is π times squared chord radius, by integrating in cosine. Thus the packing count is bounded by (√s+d)²/d²≤(25/2)sD², replacing 32sD² (Band.cap). This sharpening was suggested by a second reviewer.

Before summing over m,l retain the exact threshold ac≥2ml/s. For fixed heights and multipliers the sum of 1/s over admissible dyadic bins is ≤ac/(ml), by summing the geometric progression. Tonelli therefore replaces the multiplier factor Σ(ml)⁻² by Σ(ml)⁻³. Explicitly, with W₀=∫ b w(b)db and C₀ the inherited primitive sheet normalization,

    Σ E Nⱼ/sⱼ² ≤ (25/2)·3π C₀ (W₀/Z) ∫∫ a³c³ w(a)w(c) da dc · ζ(3)²
                ≤ C′ = C (25/64) (ζ(3)/ζ(2))² ≈ 918.615637462,

using W₀≤√Z and the unrounded original C. This is still an upper bound on the budget, not a claim of optimality.

| m | Power floor | Gain floor | Attempts floor | Unit-power test |
|---:|---:|---:|---:|---|
|43|.12329|1.04×10²²|6.19×10⁴⁸|Open|
|57|.21665|2.79×10³⁰|4.46×10⁶⁵|Open|
|84|.47051|5.04×10⁴⁶|1.44×10⁹⁸|Open|
|202|2.72094|5.56×10¹¹⁷|1.76×10²⁴⁰|Excluded|

Unit power now requires n≤244 or at most 122 length doublings under the proposed identification. The power cap and identification remain additional assumptions.

### Final bound for this checkpoint

**A/P/C.** A second review refinement uses the cumulative turn count and primitive longitudinal multiplicities. Extend dyadic s to both directions without truncating. For each path with positive A let Sₐ be its smallest dyadic upper edge. Its weight in the octave sum is 1/Sₐ². Equivalently charge 3/(4s²) at every dyadic s≥A (Band.cumulative). The unrestricted positive sum dominates any original prefix. This avoids losing a boundary term when counting cumulative caps.

At fixed a,c,m,l let S be the smallest dyadic with S≥2ml/(ac). At small-band depth u, the larger partner lies within chord radius √(s/u) since its own depth is ≥1. The cap count for 0<A≤s is bounded by

    (1+√(s/u)/d)² = 8D²s/u + 4√2 D√(s/u) + 1.

For a covering cap larger than the sphere, π times squared chord radius still bounds its area from above. If d>2 the separation allows at most one partner, so the same inequality holds. Sum the three terms divided by s² for s=S,2S,… . Before the 3/4 factor they give

    16D²/(Su) + 4√2 D/(S^(3/2) √u (1−2^(−3/2))) + 4/(3S²).

Divide by D²ac/(ml) and use S ac/(ml)≥2 and D²S≥2. The ratio is at most 8/u + 2/(√u (1−2^(−3/2))) + 1/3. The primitive smaller sheet's depth density after normalization is 2u/3 on [1,2]. Averaging and reinstating 3/4 gives

    α=(3/4)[16/3 + 8(2√2−1)/(9(1−2^(−3/2))) + 1/3] ≈ 6.13561808.

Finally keep the [primitive longitudinal factors](../../LAW-0217/chart.md) φ(m)/m and φ(l)/l from simultaneous shear averaging. The primitive rows are independent over the reals for a positive turn, so their phases modulo one are jointly uniform. In each longitudinal period of m labels exactly φ(m) are coprime to m. Thus each multiplier sum is Σφ(m)/m⁴=ζ(3)/ζ(4), by summing Σ_{d|m} φ(d)=m with weights m⁻⁴. This gives

    C″=C (α/32) [ζ(3)/(ζ(2)ζ(4))]² ≈ 384.917961508.

| m | Power floor | Gain floor | Attempts floor | Unit-power test |
|---:|---:|---:|---:|---|
|43|.29425|2.48×10²²|1.47×10⁴⁹|Open|
|57|.51704|6.67×10³⁰|1.06×10⁶⁶|Open|
|84|1.12289|1.20×10⁴⁷|3.45×10⁹⁸|Excluded|
|202|6.49359|1.32×10¹¹⁸|4.21×10²⁴⁰|Excluded|

The resulting necessary ceiling is n≤158 or m≤79 with the two extra assumptions. This final table supersedes the preceding estimates for the same profile class. No cap, scale choice or mapping to a physical force follows from the inequalities.

### Time axis

For a distinct **time-axis** ensemble response, take [LAW-0219](../../LAW-0219/signal.md) unchanged, Q=k², ℓ=2^(−n−1), T(x)=exp(−x)(1+x+x²/2+x³/6). The normalized R error is ≤Qℓ/4+T(√(Q/2)). For 20≤k≤20·2ᵐ, taking n=2m+13 gives a uniform error <.006527. Each finite design fails at the withheld Q=400/ℓ because exact R/M₃≥Q/(Q+1) and retained magnitude ≤T(20), giving error >.999996 in all four cases. This tests a time-axis inverse term. It supplies no spatial force measurement.

## A conditional inverse-square test in real space

**A.** Adopt a separate hypothesis. Continue the [positive tower inverse](../../LAW-0218/response.md) to the static scalar exchange H(Q)=M₁−J(Q)=Q∫ t/(Q+t) dμ at Q=|p|² in 3D space, with Mⱼ=∫tʲ dμ, unit total measure, no atom at zero, 0≤t≤1. Use point sources with constant coupling and the full reciprocal response. These are external inputs, including tower units and the inherited Planck convention. The actual marked-order routing has not been shown to provide this continuation. A tensor projector, source form factor, nonlinear coupling and absolute calibration could change the inference.

There is a finite positive measure σ on (0,1] such that

    1/H(Q) = 1/M₁ + 1/Q + ∫ dσ(t)/(Q+t).
    W = ∫ dσ = M₂/M₁² − 1.
    Z₁ = ∫ t dσ = M₃/M₁² − M₂²/M₁³.

Indeed discretize μ by positive atoms away from zero. H has positive derivative between negative poles, one simple zero between successive poles and a simple zero at zero with slope one. These exhaust the numerator degree. Partial fractions give positive residues at the zeros and the displayed constant at infinity. Comparing the first two inverse powers at infinity gives W and Z₁. Weak compactness on [0,1] with bounded W gives a subsequential limit representing the same reciprocal for every Q>0. As Q decreases to zero, Q/H tends to one by dominated convergence, so σ has no atom at zero.

Outside contact the 3D Green function for each denominator is exp(−r√t)/(4πr), obtained by solving the radial equation with unit flux at zero. Integrating and differentiating at r>0 gives the fractional force excess over the long-range inverse-square law

    Δ(r) = ∫ (1+r√t) exp(−r√t) dσ(t).

It decreases strictly from W to zero. **P** Band.lower, tangent and upper bound f(x)=(1+x)exp(−x) below by 1−x²/2 and by (1+a−(x²−a²)/2)exp(−a), above by 3/(1+x²). The supporting tangent, suggested in review after the basic bound proved inconclusive at 10, gives Δ≥W f(r√(Z₁/W)) by averaging. For Q=1/r² and L=∫dμ/(Q+t), H=Q(1−QL), hence

    Δ ≤ 3Q ( L/(1−QL) − 1/M₁ ).

For an upper bound on L use the tower's constant part P log(1+1/Q) and bound each row's (1−a/t)^(3/2) by 1−a/t on [a,U]. Integrating against 1/(Q+t) gives (1+a/Q) log((Q+U)/(Q+a)) − (a/Q) log(U/a). Sum with row weights and divide by B. Substitute only if Q times the upper bound is below one, otherwise use W. The code retains the looser initial bounds too.

**C** Arb gives W≈2.003614232 and Z₁≈.776022406. At r=1 and 10 the excess exceeds 1.7445 and .0286916. At 100 and 1000 it is below .008207 and .000132689. Thus a unique 1% crossing lies in (10,100) in tower length units, and the conditional scalar model has **no infrared endpoint**. This is a result for that assumed reciprocal. It does not identify this length with an order cutoff, establish a universal gravity law or derive time or distance from records.
