# Correlating the two outer points defeats the universal tile bound

[Review test](plan.md) · [Counterexample plan](frame.md) · [Overlap extension](overlap.md) · [Lean](Tile.lean) · [Checks](check.py) · [Results](check.log) · [Replay](replay.sh)

**Analytical counterexample subject to the inherited chart and orbit calculations.** A mixing order of finite intensity and finite ordinary second moments can have **divergent** Σ ν(Iⱼ)/sⱼ³. The mechanism is a random pair of marked residues with prescribed mutual pairing. It increases the chance that two high outer points support a small timelike chord, while keeping the total cost in ordinary pair counts summable. This resolves the proposed expectation inequality in [Agent B's review](https://github.com/prabhatg/no-time-physics/blob/main/campaign/agent-b/handoff/review-pr475-2026-12-16.md) in the negative under those assumptions. The last section controls overlap for a more demanding noise test.

A marks analytical steps, P identifies Lean-proved reductions and C finite checks. The construction takes Minkowski geometry, chart heights and arithmetic marks as inputs. Duration and length gates are external. A fundamental metric remains allowed.

## Disintegration including infinite expectations

**A/P.** Use the [incoming-edge Palm decomposition](../../LAW-0219/limits.md) with incoming null coefficient c₀>0 in units of δ₊(x²) d⁴x, per typical middle event. Fix the incoming increment in its standard frame as (1,0,0,1). Write A>0 for the squared chord of the turn. The outgoing increment is

    q = A(1+|z|²,2z,|z|²−1)/4,   z∈ℝ².

Under the incoming-edge law the little-group translations of z preserve the measure. Thus the expected count measure of outgoing points has form d²z ν(dA), with ν defined by one unit square. For example, average translated test functions over shifts in a unit square, partition the plane into its integer translates and apply Tonelli, as in the [preceding tile test](../../LAW-0220/marks/README.md). This argument on nonnegative functions permits infinite means.

In the lab frame of incoming time depth u∈[1,2] the outgoing depth is A(u|z|²+1/u)/4. For 0<A≤1 the annulus of outgoing depths [1,2] has squared radii (4/A−1/u)/u and (8/A−1/u)/u. Its area times 2πc₀u integrates in u to 8π²c₀/A. [Tile.annulus, lower, orbit and relation](Tile.lean) prove the window, exact integral and nonnegative integral against an arbitrary measure ν, including infinite values. For any measurable I⊂(0,1] the number N(I) of turns at a typical middle in these depth bands satisfies

    E N(I) = 8π² c₀ ∫_I ν(dA)/A.

Consequently for Iⱼ=(sⱼ/2,sⱼ], sⱼ=2^(−j−1), the two series Σ E N(Iⱼ)/sⱼ² and Σ ν(Iⱼ)/sⱼ³ stand or fall together. This is a mean identity. Inferring a hit probability from it without further control would be invalid.

## A finite frame in each component

**A/C.** Use the [primitive chart](../../LAW-0217/chart.md) with form 2BC+y², signature (+−−−) on y. For each sufficiently large odd prime p in a geometric subsequence, prepare one independent Haar lattice in its own copy of the same spacetime. In integral coordinates choose uniformly an ordered pair of nonzero null vectors (R,S) over the field of p elements with R·S=−1. Both signs of the residue order will be allowed at the endpoints. The number Vₚ of possible first vectors is Θ(p⁵). Indeed B≠0 gives (p−1)p⁴ possibilities, B=0 permits at most 2p⁴ by solving the transverse norm equation for one coordinate and allowing every C.

To check transitivity under the integral stabilizer, use the shears fixing the B coordinate, sending y to y+Bz and C to C−y·z−Bz²/2, and their B,C exchanged versions. Every residue z lifts to an integral vector of even norm because p is odd. These shears are in the identity component over the reals. On a nonzero null vector we can arrange C≠0 by the first shear since the polynomial in z is nonconstant unless B=y=0. With C fixed and nonzero choose any y of norm −2C to make B=1. The difference of two squares represents every residue here. With B fixed at one set y=0, giving R=e_B. The companion now has C=−1, arbitrary transverse part and determined B. A shear fixing the B-axis vector sets that transverse part to zero. Hence there are exactly p⁴ companions and just one ordered orbit. [Enumeration](check.log) verifies the elementary moves and counts up to p=7.

The marked ensemble is thus Haar measure on a single finite-index cover of the same lattice quotient. The translation mixing argument of [LAW-0217](../../LAW-0217/chart.md) applies on that cover. The frame is specified relative to a changing lattice basis. There is no invariant random choice between disconnected universes. Product mixing follows by approximating observables by finite-coordinate observables. Independent retention preserves mixing by conditioning on disjoint translated windows.

Use two disjoint height bands in each component.

* Low lifts with b∈[1,2] are independently kept with probability r=p^(−α).
* High lifts with a∈[H,2H] are kept exactly when their integral residues equal R or S, with H comparable to p^(6/5). Fixed positive comparison factors, including factors up to eight, change only constants.

Take α=1/4 in the initial expectation test. The [overlap extension](overlap.md) uses α=1/16. The low lifts supply a positive incoming coefficient. Different components have no exact null cross-edges by independent diffuse intensities and countable exhaustion. The full causal order can of course contain cross-component timelike comparisons. For the simple expectation example take pⱼ>2ʲ with increasing j. More generally ∑ pⱼ^(−ε)<∞ for every ε>0 suffices. Additional finitely many components never change divergence or finiteness here.

## Finite ordinary count variance

**A/P/C.** Fix any compact spacetime box. Constants below may depend on it. The mean high count is O(H⁴ p⁻⁵)=O(p^(−1/5)), since a given primitive residue has probability 2/Vₚ. The low count has second moment O(r) by independent thinning of the finite-second-moment [hard chart](../../LAW-0217/cusp/README.md). It suffices to bound ordered high pairs.

Use the [root unfolding and non-null sheet calculation](../../LAW-0217/intensity.md). Root height b and partner height c both lie in [H,2H]. Root intensity before marks is λ b³ db, λ=16 Catalan/(π³ζ(4)). In the integral coordinates at the primitive root a partner has integers (j,v,n), v a transverse four-vector, 2jn+v²=0, with ambient product n. The sheet for displacement x has x²=−2n/(bc). Its integral against a bounded-box indicator is uniformly bounded, including n=0, by integrating the spatial radius first. Thus only |n|≤C H² occurs.

For n≠0 drop partner primitivity for upper bounds. In the shear average the transverse coordinates before dividing by c are Λ(v+n z), with z uniform on [0,2)⁴ and Λ Lorentz. If the allowed v have period 2|n| and lattice fraction f then summing and integrating gives ordinary transverse density f by tiling. Solving for c using the null relation contributes sheet prefactor 2|n| f c²/b. Integrating λ b³ db times c² dc/b produces O(H⁶). Without congruences 2|n| f=D_|n|≤1+log |n| by the [divisor formula](../../LAW-0217/intensity.md). In taking these upper bounds, first bound the frame probability on original primitive pairs, then enlarge the set of partners.

1. **Opposite marked residues.** Necessarily n≡−1 mod p. The joint retention probability is exactly 2/(Vₚ p⁴). Summing the permitted sheets costs O(H⁶ p⁻⁹ (1+H²/p) log H).
2. **Equal marked residues, n≠0.** Their retention probability is 2/Vₚ. In root coordinates v=pw, j≡1 mod p and n≡0 mod p. In fact p² divides n by the null relation. Put n=p²m. The remaining condition is w²≡−2m mod 2|m|p, verified in one direction by [Tile.diagonal](Tile.lean) and reversed by solving for j. Here |m|≤C H²/p²<p for large p. The ordinary fraction of w with w²≡0 mod 2|m| is D_|m|/(2|m|). The extra condition modulo p costs at most 2/p by solving for one coordinate, independently by the Chinese remainder theorem. The fraction of allowed v therefore has the additional factor p⁻⁴ for v=pw. Multiplying by 2|n| gives O(p⁻³ log H), since the full period in v divides 2|n|. The total is O(H⁸ p⁻¹⁰ log H). [Exact residues](check.py) test both signs for all 0<|m|<p through p=13.
3. **Null pairs.** Equal residues are necessary. Distinct primitive positive lifts cannot have v=0. Write v=d v₀ with v₀ primitive null. Then p divides d and j≡1 mod p. The shear phase d z·v₀ modulo p is uniform since d/p is an integer and z uniform on [0,2)⁴. Dropping coprimality, summing permitted j and averaging gives dc/(bp). The primitive transverse sheet scales by (c/d)². Summing d⁻² over multiples of p costs O(p⁻²). Thus after the 2/Vₚ frame factor the contribution is O(H⁶ p⁻⁸).

The two non-null bounds are O(p^(−2/5) log p) and the null bound is O(p^(−4/5)). All count L² norms are summable across components, including the diagonal and low terms. This proves local finiteness, finite positive intensity ρ and finite ordinary second moments of the union without a hypothesis on third moments. The incoming coefficient is finite by the bounded pair expectation. These are properties of the event set before transfer weights.

## Divergence in the tile experiment

**A.** Keep only turns with a low middle and two high endpoints of integral product −1. In [the corrected orbit calculation](../../LAW-0218/orbit/README.md) the two primitive transverse arrows have future vectors v,u with v·u=1. In the lift basis of the middle the incoming outer vector has transverse part −v and the outgoing one +u. Write a,c for the two high heights and b for the low height. The squared chord of this turn is A=2/(ac), between 1/(2H²) and 2/H². Whatever the lattice coordinates and shear, the endpoint residues form an allowed pair. The probability of keeping this triple is exactly 2r/(Vₚ p⁴).

The unmarked orbit coefficient per spacetime volume relative to two future null sheets is λ F a b c da db dc δ(A−2/(ac)), F=2C₀. The sheets in depth bands [1,2] have joint angular density π² dA there. Multiply by the retention probability and integrate heights. The selected mean turn count per spacetime volume from this component is exactly

    λ π² F (3/2)³ H⁴ · 2r/(Vₚ p⁴).

The first-moment result uses the full high and low bands and assumes 2/H²≤1/2. To pass to the union's typical middle divide the volume sum by the single finite number ρ. Every such turn contributes at least H⁴/16 to the octave sum weighted by sⱼ⁻². Hence each component contributes at least a constant times

    H⁸ p⁻⁹ r ≍ p^(3/5−α).

This grows even for the initial α=1/4. Tonelli and the tile identity give divergence of Σ ν(Iⱼ)/sⱼ³. Independent retention of the same high marginal would have cost Θ(p⁻¹⁰) for the pair in place of Θ(p⁻⁹), losing this effect. The earlier [two-column congruence bound](../../LAW-0220/marks/README.md) treats a different orbit constraint.

## Shared middle and conditional rotations

**A/P, follow-up.** Fix depth bounds [0,T] for each leg, with any finite T. Let N be the number of selected turns through one retained low middle in a component. The following bound is uniform for large p, in ordinary spacetime-volume units,

    E Σ_{low middles in a unit box} N² ≤ C_T r H⁴ p⁻⁹ (H/p)².

No independence of turns sharing a middle or of their endpoints is assumed. We prove the bound by summing over a first eligible ordered turn and counting other eligible turns through that middle. Separate the two assignments of R,S to the incoming and outgoing legs using (x+y)²≤2x²+2y². Within one assignment, write X=v+u for the first future transverse pair and Y=v′+u′ for a second. Both norms squared are 2. The sign convention −v,+u gives v′≡v and u′≡u mod p. Thus Y≡X mod p. This last implication would fail without specifying the assignment.

For each candidate pair of transverse directions there are O((1+H/p)²) lift pairs: each longitudinal integer j lies in one specified residue class and its height b(j−z·v_lift) is in [H,2H], with b≥1. [Tile.liftHeight](Tile.lean) proves the spacing bound. Since H/p grows, this costs O((H/p)²). It remains to bound the number of possible Y in the observer's boosted frame, averaged over the first pair. Any Y has at most a fixed number of integral null splittings by the [unit-pair orbit](../../LAW-0218/orbit/README.md). Equivalently the summands have product one and their plane is unimodular with negative square complement, so every such pair can be moved to the same integral representative, and the stabilizer of their timelike sum is finite.

**Order of averaging.** Discard all second-pair gates except these necessary congruences, multiplicity bound and the lab energy of Y at most K=4HT. They no longer depend on the shear or the chosen frame residues. Average the frame mark on the first pair, giving 1/(Vₚp⁴) in this assignment. For the first two noncollinear transverse vectors, the two shear phases are independent uniforms modulo one by the [torus calculation](../../LAW-0217/chart.md). Summing longitudinal choices therefore gives ≤H²/b². Enlarge the first-pair support to the sole constraint E=lab energy of X≤K. Discarding both individual depths **before** the rotation argument matters. Holding them fixed would bias the conditional solid angle. Unfold the first transverse pair as in the [orbit audit](../../LAW-0218/orbit/README.md). Its observer has invariant hyperboloid volume, radial factor proportional to √(E²−2)dE, and uniform rest-frame direction. Finite stabilizers leave this integral unchanged up to constants. The radial integral costs O_T(H²).

For the angular bound put L=X·Y. In the rest frame of X the detector's Y energy is

    (E L − √(E²−2) √(L²−4) cos θ)/2.

Necessarily L≤2EK by the lab frame and [Tile.ceiling](Tile.lean). The case L=2 means X=Y and has bounded splitting multiplicity. Otherwise write Y=X+pW. Then 2 X·W=−p W² and p odd imply X·W=pm for a positive integer m. Thus W²=−2m and L=2+p²m, with m≤2EK/p². If E<2 no such m exists for large p. For E≥2 both square roots exceed half the corresponding unrooted variables E,L. Hence 1−cos θ≤8K/(EL) by [Tile.cap](Tile.lean). The allowed fraction of solid angle is O(K/(E p²m)).

Move X by an integral isometry to (2,1,1,0), and write W=(a,b,c,d). The two equations for W imply

    2(a−b−c)² + (b−c)² + 2d² = (pm)² + 4m.

[Tile.norm and three](Tile.lean) verify the reductions. These three coordinates together with 2a−b−c=pm determine W uniquely. There are O(pm) choices of b−c. For each choice the remaining sum of two squares has O((pm)^(1/4)) solutions. Indeed the zero case has one, and for n>0 the [two-square divisor formula](../../LAW-0218/orbit/README.md) gives at most 4τ(n). The bound τ(n)≤C n^(1/8) follows by bounding e+1≤q^(e/8) for prime q≥256 and taking finite suprema of (e+1)/q^(e/8) for the finitely many smaller primes. Thus the angular-mean number of candidates with m>0 is at most

    C Σ_{m≤2EK/p²} (pm)^(5/4) K/(E p²m)
    ≤ C K²/p³ · (1+2K²/p)^(1/4) = O_T(p^(−1/4)).

Adding X=Y gives an O_T(1) bound uniformly in E. Multiplying the first-pair radial cost, shear count, frame probability, second-pair longitudinal multiplicity and low density proves the stated square estimate. It remains valid if turns are further restricted to a detector aperture or a narrower octave. For α=1/16 the exponent 3/5−α−2/5=11/80 remains positive after paying the longitudinal multiplicity. The exact continuum weighting of these events requires a separate calibration and noise argument.

**Audit.** Ten Lean declarations use Mathlib 4.19.0. Little-group disintegration, mixing, the finite-group proof, unfolding, asymptotic estimates and interpretation are analytical outside Lean. The first angular consistency query allowed a spatial norm larger than its energy, producing a spurious Z3 witness. The check now imposes both timelike inequalities. Lean required an explicit measurable-set premise for the restricted integral and a product-zero rewrite. No physical data or numerical sampling were used.
