# Three successive null steps at finite local second moment

[Initial challenge](plan.md) · [Shape extension](extension.md) · [Density extension](density.md) · [Sharp extension](sharp.md) · [Lean](Paths.lean) · [Exact controls](check.log) · [Replay](replay.sh)

**Independent analytical challenge.** A global random scale can recover the full joint three-step massless mean on the hard projected chart while keeping finite second moment of the total absolute signal in every bounded depth window. Restricting both turns to the unit product would miss a finite interval of shapes. The repair allows a large second product on the longer chord, in either path direction. This uses hidden arithmetic and geometric information, a register carrying the earlier edges, and sampling over the shared scale. It does not give an ergodic process, a scalar matrix power, or composability to fourth order.

## Setup and conditioning

Use the [hard LAW-0217 chart](../../LAW-0217/chart.md) with lift heights in [1,2], Z=15/4, and physical displacement obtained by multiplying the chart displacement by r. Conditional on r, independently retain sites with probability h(r). Assume **Palm** scale density p(r) at retained sites, with p comparable to r^α and h comparable to r near zero, 2<α<3. Both have positive lower bounds on compact subintervals of (0,∞), and the ordinary mixing law proportional to p(r)r⁴/h(r) is normalizable. All estimates concern a bounded observation in one supplied frame. Take each physical null depth ≤T, and work conditional on r with chart depth bound R=max(1,T/r).

A saturated arrow between two primitive lifts spans a primitive lattice plane. A unit turn means adjacent saturated arrows with endpoint lift product −1. The unscaled squared chord between its endpoints is 2/(ac) for endpoint heights a,c. At any site two saturated neighbors on the same side in distinct directions have squared separation of magnitude ≥1/2 by integer pairing. On one ray at most two such lifts occur because the root has height ≥1 and the band has width one. All are present before thinning. Big-O constants below can depend on T but are independent of small r.

## Can an extremely short first step spoil the second moment?

**Analytical packing bound.** At a fixed unthinned root there are O(1+u²) saturated neighbors of depths in [u,2u] on one side. Indeed the Euclidean chord distance of their unit spatial directions is ≥1/(2√2 u) for distinct directions, and the area of a spherical cap of chord radius d≤2 is πd².

For any fixed first arrow of depth u, count permitted partners at its middle site, whether the root was the middle or an end. Let v be the partner depth. If θ is the angle between the future increments, then 2uv(1−cos θ)=2/(ac). Thus uv≥1/8. For v in [b,2b] the admissible directions lie in a cap of chord radius ≤√(2/(ub)). Packing with separation ≥1/(2√2 b) gives O(1+b/u) choices. In particular if b is very small the number is bounded. Summing over dyadic b up to R gives O(1+R/u) because u≤R and the number of occupied octaves is at most O(1+log(8Ru)). For u large this last crude log estimate needs a refinement. For b<u, **all** partners of depths ≤u lie in the same angular configuration relative to the fixed arrow. In fact at most O(1) partners lie below a sufficiently small fraction of u. To see this, let two of them have depths v,w≤u/32. Their directions differ by at most √(2/(uv))+√(2/(uw)). Their separation has magnitude of squared interval at most

    vw (√(2/(uv))+√(2/(uw)))² ≤ 4(v+w)/u ≤ 1/4.

Distinct directions require ≥1/2, so only one ray can occur. The remaining octaves start at u/32 and their constant terms are absorbed by the b/u sum. This establishes the O(1+R/u) bound uniformly.

Summing the first-arrow count times this partner bound over u in dyadic shells from 1/(8R) to R gives O(R²) paths deterministically. To count path pairs sharing a first arrow, average the squared partner bound against the mean saturated depth density const·u du. This gives O(R²(1+log R)). At a middle root, sharing the other arrow gives the same bound. At an end root, paths sharing the far endpoint have O(1) middles, by going to the chord rest frame. There both null depths equal half the invariant duration, ≤√2/2, so the same packing applies. A far endpoint, being timelike from the root, cannot be another path's intermediate null site.

Let N₂ be the thinned path count at a retained root in any of these positions. Remaining sites survive independently. Diagonal, shared-vertex and disjoint pairs therefore give

    E[N₂² | r] ≤ const · (h² R² + h³ R²(1+log R) + h⁴ R⁴) = O(1) near zero.

No lower cutoff on either depth has been used. At the level of [the corrected unit-turn measure](../orbit/README.md), the hard chart has a relative density on the product of two forward sheets supported at chord square in [1/2,2] and strictly positive in the interior. Under dilation this gives the factor r⁻⁴, and thinning costs h². Integrating against p(r)dr gives a relative density comparable to A^((α−1)/2) at small physical chord square A. Hence the reciprocal weight squared, averaged including N₂², costs at most const·∫₀¹ r^(2−α) dr. Large physical scales cannot contribute since 2r²/(ac)≤4T².

## Three arrows, two possible directions of application

Let A,B be adjacent two-step squared chords, C the total squared chord, all in physical units. Almost every continuum triple satisfies A,B>0 and C>A+B. Initially take A≤B. Reverse the path and reflect spacetime for B<A. Always sum only paths passing the corresponding orientation test, so no factor of two. Saturated paths with endpoint products 02,13,03 equal to −1,−1,−3 have B/A in [1/4,4]. This excludes, e.g., A in [1,1.1] and B in [5,6], a gate with continuum support. [Z3](check.py) verifies that even freeing 03 leaves this failure.

**Extended rule.** Keep 02=−1 and choose 13=−k, 03=−m with k,m any positive integers. Label the four heights a,b,c,d. The first three primitive vectors span a hyperbolic plane (endpoints) plus a primitive null vector P₁ in the orthogonal I₁,₃. Write P₁=(1,1,0,0) in these transverse coordinates by the [integer chamber reduction](../../LAW-0215/variance/chamber.md). Take the fourth lift as

    P₃=m P₂+W,     W=−(s+k,s,u,v),     2ks=u²+v²−k².

Require s integral and gcd(k,s,u,v)=1. This makes W primitive, hence P₃ primitive and the pair P₂,P₃ saturated. The product with P₁ is −k. Each k=n² is possible by taking u=n and v=0 for n odd or v=n for n even. The resulting s is coprime to n. For example k=3 admits no such primitive lift. The [residue enumeration](check.log) checks every k through 160.

**Analytical orbit calculation.** For a fixed first triple apply the same conditional Haar unfolding as in [the orbit audit](../orbit/README.md). The stabilizer on the transverse Lorentz lattice fixes P₁. Its transverse shear parameter z translates (u,v) by ±kz up to an orthogonal transformation. The subgroup 2ℤ² of the integer shears suffices since the even-norm shear lattice contains it with finite index. Averaging on this translation cover is legitimate for the sum over all primitive W, which is invariant under the full integral stabilizer. Translations by 2kℤ² preserve integrality and primitivity. Let N(k) count good residues (u,v) modulo 2k. The conditional density is N(k)/(4k²) per unit transverse area, by tiling each residue class. The ambient reference measure enforcing the fourth null constraint and its three products by deltas gives area divided by 2k. Indeed the first and third lifts fix the coefficients in the hyperbolic plane with determinant one. P₁ fixes the transverse light coordinate, then integrating out s in the null equation gives that derivative. Thus the relative factor is

    ρ(k)=N(k)/(2k),      ρ(1)=1.

For the reference measure, transforming the fourth lift to its chart gives 4/(abc) times the third forward sheet and deltas on B,C as in [LAW-0217](../../LAW-0217/rare.md). Changing the Gram constants changes only the positions of those deltas. At fixed r,a the shape map is

    A=2r²/(ac),    B=2kr²/(bd),     C=2mr²/(ad),
    c=2r²/(Aa),    d=2mr²/(Ca),     b=kaC/(mB).

Its absolute Jacobian in c,d,b is ABC/(bcd), [checked symbolically](check.py). The three forward sheet measures transform with r⁻⁶, cancelling the r⁶ contributed by the inverse product of the three chart chord squares. Conditional root choice can be shifted between vertices for the path mean by translation invariance. Thus with the corrected F=2C₀ the relative density on the product of three physical forward sheets is

    D₃(A,B,C) = 4F/(Z A B C) Σ_{k,m≥1} ρ(k) ∫ p(r) h(r)³ dr ∫ b c d da,

where the integration retains only a,b,c,d in [1,2]. Every sum at a fixed shape is finite since b,d and a,c are bounded and r² lies between A/2 and 2A. This derivation assumes the invariant disintegration and the normalized two-arrow law. No priority or independent empirical claim is made.

## A uniform lower bound as the smaller chord vanishes

Set x=B/A≥1 and y=C/A>1+x. A suitable k satisfies η=k/x in [1/2,2]. Such a square always exists since [n²/2,2n²] cover [1,∞). For x≤3/2 use k=1, so 2/3≤η≤1. Choose μ=m/y in

    [max(1/2,η/2)+1/100, min(2,2η)−1/100].

By [Paths.clearance and openBand](Paths.lean) the interval for m has length ≥1+y/25, giving at least y/25 integers. Both d/c=μ and b/a=η/μ stay a fixed distance inside (1/2,2). Consequently one can vary a,c independently over intervals of uniformly positive length while all four heights stay in the band. Indeed for multiplier z in this compact range the allowed base interval is [1,2] intersected with [1/z,2/z], of strictly positive continuous length. Changing c to r=√(Aac/2) has derivative r/(2c). This supplies a region in a,r of area bounded below by const·√A.

For any ε>0 the sum of ρ(k) over the suitable k above is at least const(ε)·x^(1−2ε). For bounded x use the square construction. For large x consider k=n²+t² with n,t in [0.6√x,0.8√x], n odd, t even and coprime. The number of such pairs is bounded below by a positive multiple of x. Indeed, if L=.2√x, the parity requirements leave L²/4+O(L) pairs. Each odd common divisor j≥3 eliminates at most (L/(2j)+1)² pairs. Summing to .8√x loses at most (L²/4)Σ_{j≥3} j⁻²+O(√x log x), a strictly smaller leading coefficient. The number of representations of each k is O_ε(k^ε). A direct proof factors in the Gaussian integers, Euclidean by nearest-integer division. Each Gaussian integer of norm k divides k. For a rational prime power p^e its divisor choices are at most (2e+1)² since p has at most two Gaussian prime factors counted with multiplicity by the norm. For sufficiently large primes this is ≤p^(εe), and the finitely many remaining primes require only a constant multiplier each, by exponential growth. Include the four units. This gives at least const·x^(1−ε) distinct k, all odd.

For each such representation the transverse residue pair (jn,jt) modulo 2k is admissible for every j coprime to 2k. Indeed j is odd, s=(j²−k)/2 integral, and no prime dividing k can divide both transverse entries. Coprimality of n,t makes all these pairs distinct. Hence N(k)≥φ(k) and ρ(k)≥const·k^(−ε), using φ(k)/k=∏_{p|k}(1−1/p) and the same large-prime argument. This proves the sum bound without a prime distribution assumption.

**Sharper analytical extension.** The sum of ρ(k) is actually bounded below by const·x. Two ordered representations in the positive square above cannot supply the same transverse residue at one k. If they did, the coprime multipliers would force their determinant to be divisible by k. Both vectors have norm √k and strictly positive mutual dot product. [Paths.disjoint](Paths.lean) excludes a nonzero multiple of k. Thus the vectors are identical. [Exact enumeration](check.log) checks disjointness through k=160. We may count all coprime parity-restricted representations when summing φ(k)/(2k).

To bound that sum below, average H(k)=Σ_{p|k} 1/p over these representations. For each odd prime p≤2x and each n in the interval, at most two residue classes of t solve t²=−n² modulo p. Thus the total over all representations of H(k) is at most

    Σ_{3≤p≤2x} 2(L+1)(L/p+1)/p = O(x+√x log x)=O(x).

As at least const·x representations occur, at least half have H(k) bounded by a fixed constant. Each of these supplies φ(k)/k≥exp(−2H(k)) by log(1−u)≥−2u for 0≤u≤1/2, proving the stronger bound.

As r is comparable to √A, the density on any bounded depth window obeys the following bound, now allowing ε=0

    D₃ ≥ const(T,ε) A^((α+4)/2) x^(1−2ε) y / (ABC)
       ≥ const(T,ε) A^((α−2)/2+2ε).

The last step uses B≤4T². The constants can be small. Assign net weight 1/[(2π)³D₃] to each admitted path. This matches the full massless joint mean. The bound yields a pathwise weight cap const·r^(2−α−4ε). Weighting by any fixed moment coefficient or a unit-modulus transporter preserves the absolute bound. This does not establish the dynamics of that transporter.

## Noise after adding the third edge

To upper bound the number of thinned paths forget all restrictions after the smaller unit turn except saturation of the extra arrow. At a root in the unit turn, start with each pair of thinned two-step paths. Conditional on their survival and the unthinned configuration, they use at most five forced sites. Each extra arrow has at most D=O(R²) possible neighboring sites per path. The conditional mean of the product of two such extension counts is O((1+hD)²), by the second moment of a binomial plus five, even for coinciding neighbor sets by Cauchy. This costs at most O(r⁻²) on top of the bounded thinned second moment already proved.

If the root is instead the newly attached site z, consider the forward or reversed orientation in which z comes first. Bound the total by Σ_{x neighbor of z} N₂(x). Its square is at most deg(z) Σ_x N₂(x)² on retained sites. The Palm mass transport formula moves the root to x, giving E[N₂(x)² Σ_z deg(z)], with z ranging over first-step neighbors entering x. Expand N₂² into pairs of paths as before. Conditional on their survival, the sum of degrees has mean O((1+hD)²), since at most five z are forced, the others cost h each, and conditional on z surviving any degree has mean at most 6+hD. Thus the same bound holds. Reversal and the sum of both orientations cost only a constant.

The final squared-weight integral near zero is bounded by a constant times

    ∫₀¹ r^(α+2(2−α−4ε)−2) dr = ∫₀¹ r^(2−α−8ε) dr.

This is finite for ε=(3−α)/16 by [Paths.weightedPower](Paths.lean). At α=5/2 the initial exponent is −3/4. The sharper bound with ε=0 gives exponent 2−α=−1/2, by [Paths.sharpPower](Paths.lean). The large-scale part has compact support for the same reason as for two steps. The estimate concerns the absolute sum at each fixed path length through three.

**Implementation cost.** Decisions use the previous vertices, the supplied scale and the chosen transfer order. A prefix with nonunit first turn can later pass via the reversed rule. It must be retained in a register even if silent at the scalar two-step readout. One may store such prefixes with small nonzero amplitude, e.g. min(1,r⁴) per two-step path, cancelling that factor at the final readout. There are at most O(R⁴) candidate prefixes deterministically. This is a mathematical prescription with unbounded amplification and storage demands. It does not yield a passive stable apparatus or finite third counts. On a fixed realization the scale is shared. The four-hop [rational invariant obstruction](../../LAW-0217/turn/README.md) survives unchanged.

The proof of integrated noise and the Haar reduction are analytical outside Lean. The finite exact checks test particular algebra and the residue loop, with no numerical Haar sampler. Run bash replay.sh within the parent pinned environment.
