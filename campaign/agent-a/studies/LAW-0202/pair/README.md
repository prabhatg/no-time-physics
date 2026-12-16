# What happens if the neutral contact is held fixed?

**Certified exclusion under the walk reduction.** At every equal pitch a≤2⁻²⁰ the dimensionless averaged scalar bubble is below .096516 in absolute value for all momenta and |E|≤3. The earlier per-copy inverse costs .146049… and .153652… are both too large to yield a pole in this window. This includes P=0,1,2. Consequently neither charged-pair gap score exists here. A fit after recoil changes the conclusion.

[Forecast](plan.md) · [Lean](Prefix.lean) · [Enumeration](classes.py) · [Independent verifier](verify.py) · [Exact bounds](bounds.py) · [Results](bounds.log)

## One reference convention

Take unit-mass nearest-neighbor probes on the infinite isotropic lattice with the [same Gaussian field](../static/README.md) and C≥10⁻⁹, including both the atom and the positive vertex. In lattice units H=(8+a²−adjacency with phases)⁻¹. A local neutral source connects two distinguishable equal-charge flavors. Its zero-background continuum bubble would have the usual scalar-loop normalization. With the canonical lattice normalization the two factors a⁻² of the position-space propagator cancel the sum measure a⁴. The per-copy bubble after averaging a single pair is

    B(P,E)=Σₓ cos(a P·x_space) cosh(a E x₀) V(x),   V(x)=⟨|H(0,x)|²⟩.

Take the same source strength and dimensionless inverse contact B_old(−m²) as in [LAW-0201](../../LAW-0201/positive/calibrate.log), with m=1.50,1.99. The original form factor sets the bath and those costs. The new local vertex for a valence pair is an added matching hypothesis. It is not the old invariant form factor at arbitrary relative momentum. No rescaling, momentum-dependent matching or independent kinetic term is allowed in this test. The pole law is the zero of cost−B. Crossed correlations between successive bubbles and sea loops are absent.

## Exact finite reduction

Concatenate a walk to x with the reversed second walk. For length l there are l+1 split points. Ignoring mass killing, the walk pair contributes its uniform closed-walk probability times 1/64. The gauge average is positive, at most exp(−dΣJ²), d=C/(2a²)>500 for integer net flow J. Absolute values of the Fourier multiplier are at most exp(3a‖x‖∞).

* Far points r=‖x‖∞≥512 use the [previous switching estimate](../../LAW-0201/transfer/README.md), V≤(2/3)^floor(r/4). The shell has ≤80r³ points. Group four shells at a time. Successive majorants have ratio ≤3/4. The geometric sum is below 10⁻⁸.
* For r<512 remove the common bound exp(3a·512)≤1/(1−1536a). If l>2⁵⁰, one leg exceeds 2⁴⁹. The probability to hit any specified point after j≥512 steps is ≤2/j². The other free line has value ≤1. Summing over both choices and all sites costs ≤.000981 before the common bound.
* For even l through 512 calculate the free return probability pₗ exactly. Split the four directions into two planes. Each 2j-step planar return has binomial(2j,j)² words. Sum over all even splits with the interleaving multiplicity and divide by 8ˡ. Odd returns are absent.
* Improve this for l≥k using all k-step prefixes. For each endpoint u and **fixed suffix**, at most one class of prefix currents can exactly cancel the suffix. Every other prefix costs at most exp(−d)<10⁻¹⁰. If m(u) is the largest class size, set α=Σ m(u)/8ᵏ+10⁻¹⁰. For each u the probability of a returning suffix is at most pₗ₋ₖ by the Fourier absolute bound for even length. Hence the attenuated return probability is at most min(pₗ,α pₗ₋ₖ). Two independent algorithms count Σm(u)=40,1016,24976 at k=2,4,6. [Lean](Prefix.lean) proves the finite fiber cap and aggregation. The independently packed recursion uses base 17 for coordinates, so positions in [−6,6]⁴ do not alias.
* For 512<l≤2⁵⁰ use (l+1)pₗ₋ₖ ≤2.06/l. Each of 41 dyadic blocks contains only even l, with reciprocal sum ≤1/2. This gives the middle column of the final three [bound rows](bounds.log).

For the probability estimate, write P=Σ cos kᵢ/4. Bipartite symmetry and log P≤P−1 on the positive half give ∫|P|ʲ≤2[∫exp(−j(1−cos k)/4) dk/(2π)]⁴. On |k|≤1, 1−cos k≥11k²/24. Elsewhere use 11/24. The bracket is ≤√(24/(11πj))+exp(−11j/96)≤1/√j at j≥256. [SMT](bounds.py) checks the constants. The estimates of the two longest pieces use outward rational arithmetic. Rows in 10⁻⁸ ticks give short, intermediate, total upper and decision. Prefixes of lengths two and four fail to settle the gate. Six suffice. This bound needs the physical contact, unlike the charge floor for Maxwell alone.

## Controls

**Certified.** Without the field the zero-energy, zero-momentum bubble exceeds .169243657. Integrate inside the unit four-ball using the lower integrand (a²+|k|²)⁻²/(2π)⁴. The same two fixed costs therefore give an unstable saddle. Closing each charged walk by exactly retracing that walk likewise erases the electromagnetic test. [Recalibrating separately](../../LAW-0201/band.md) can make a mobile neutral pole even without a visible charged edge. The new comparison concerns the original two costs, not an exclusion of retuning or of binding in a chiral channel.
