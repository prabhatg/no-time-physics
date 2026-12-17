# How much can a changing plasma undo?

**Analytical result with Arb inputs, fixed radiation only.** Two restrictions together suffice. Keep the physical trace divided by T⁴ above .0095 between 10 TeV and 1766.33 GeV and limit the later total variation of the scaled equilibrium below to .000110. With the source fixed at the 170 GeV endpoint as specified below, no rest start reaches the target. The central history passes both tests. The LAW-0246 cancellation rival fails both. Strict decrease of the physical trace during cooling alone allows exact cancellation, as shown by a three-parameter construction.

## Model and normalization

Use the [LAW-0246 linear equation](../../LAW-0246/linear/README.md) with prescribed radiation clock x=mt, H/m=1/(2x), E=34.50342350519143, ρ=ET⁴, m=5.43157422 meV and reduced Planck mass M=2.435×10²⁷ eV. Set x=√3 Mm/(2√E T²), all energies in eV, so x runs from a≈.01950 to b≈67.47243. Let f=Θ/T⁴ with Θ=ρ−3P. Use the parent [Hermite data](../curve.csv) in τ=log(T/170 GeV). Fix f(b)=.5869782958233656 when testing the exclusion. Treat f as a prescribed first-order source. The cooling law omits all pressure corrections and scalar backreaction. Background proper time and expansion enter explicitly, no length is inferred, and a fundamental metric fits these records. See the parent for all eleven sectors.

Start with Y(a)=Y′(a)=0. At b test a disk of radius 2.739456×10⁻⁹ in (Y,Y′) centered at (Y*,V*)=(9.34352946794×10⁻⁷,−3.65332766×10⁻⁹), using the inherited particular state for comparison. This is 0.1 times the reference amplitude. The bound encloses the entire circumscribing square.

## A norm that controls the unknown late history

The starting equation is Y″+3Y′/(2x)+Y=F=f/(4Ex²). Set

    ψ=x^(3/4)Y, Q=1+3/(16x²), h=x^(3/4)F/Q, ψ″=−Q(ψ−h).
    R²=(ψ−h)²+ψ′²/Q.

The equilibrium h belongs to the transformed oscillator. **Lean** Witness.power proves (R²)′=−2(ψ−h)h′+(1/Q)′ψ′² under these first-order equations. Since Q decreases, Witness.rate proves the algebra giving (√(R²+ε²))′≥−|h′| for ε>0. Integrating and passing to ε→0 gives the **analytical** inequality R(b)≥R(c)−TV(h on [c,b]). This works for any absolutely continuous h there. No sampling of late oscillation phases is required.

**Analytical early bound.** Choose c=5/8, about 1766.33 GeV, exploratorily after scanning split points. The kernel for a positive unit impulse at s≤c with restoring term removed is G₀(x,s)=2s(1−√(s/x)). The full impulse satisfies G=G₀−KG with K the positive integral operator of kernel G₀. Its row mass from 0 to x is x²/5. Since G₀ increases with x, KG₀≤(x²/5)G₀. The convergent alternating Neumann series therefore gives (1−x²/5)G₀≤G≤G₀ up to c. Integrating (x^(3/2)G′)′=−x^(3/2)G after the impulse gives xG′≥xG₀′−(2x²/5)G₀. **Lean** Witness.impulse combines these two lower bounds. Thus

    x^(1/4) (x^(3/4)G)′ ≥ (3/4−11x²/20)G₀ + xG₀′ ≥ 0.

Consequently every positive increment in early forcing increases ψ′(c). If f≥f₀ on [a,c], inserting f₀ into this lower kernel gives, with n=log(c/a)/2,

    R(c) ≥ ψ′(c)/√Q(c)
         ≥ f₀ [(3/4−11c²/20)(n−1+exp(−n))+(1−exp(−n))/2] / [E c^(1/4) √Q(c)].

**Certified with Arb** at f₀=.0095 the right side exceeds 228×10⁻⁶. Subtracting TV≤110×10⁻⁶ leaves at least 118×10⁻⁶, while the whole terminal square has R<.30×10⁻⁶. Z3 verifies incompatibility of the rounded inequalities. [audit.py](audit.py) encloses f, 4+f_τ/f and |h_τ| by interval Horner evaluation on each 1/32 cell split 16 and 64 ways, summing upper variation rectangles. Boundary cells are counted in full. **Arb** results at 64 subdivisions follow.

| History | early f lower | late TV upper | resulting sufficient margin over target | slope of log Θ vs log T |
|---|---:|---:|---:|---|
| Central | .0095774 | .0001040 | >.0001264 | >.126 |
| Rival | .0011100 | .0001339 | bound negative, inconclusive | negative at a knot |

**Numerical** independent DOP853 in Y, twice with step caps .04 and .01, finds terminal distances of 5654.22 and 3.60920 disk radii, respectively. The rival fitted on the nonlinear thermal history misses the tighter target on this modified background. The result cannot transfer in either direction without a bound on the change of dynamics.

## Counterexample with strictly decreasing Θ

For this separate existence test set F(a)=α=2×10⁻⁵ and F(b)=β equal to the central final force. Keep the same target state while allowing departure from the plasma table. First take three downward jumps of sizes (α−β)wᵢ at x=4,6,8. Between jumps Y−F evolves homogeneously. In the [Bessel basis and Wronskian](../../LAW-0246/linear/README.md), remove a common π/2 from coefficient vectors and define the displacement and velocity columns

    P(x)=x^(5/4)(−Y_{5/4}(x), J_{5/4}(x))
    S(x)=x^(5/4)(−Y_{1/4}(x), J_{1/4}(x)).

Here Y with a subscript is the Bessel function of the second kind. These follow from the [derivative identities](https://dlmf.nist.gov/10.6). Initial coefficients are −αP(a). Each jump adds its positive size times P at the switch. The final coefficients are determined by the residual displacement and velocity. Thus seek weights summing to one whose weighted average of P equals

    [αP(a)+(Y*−β)P(b)+V*S(b)]/(α−β).

**Analytical and certified.** Witness.convex checks the affine reduction. Arb gives determinant 23.60684 and interior weights approximately (.299927,.317048,.383025), each certified >.1. Z3's rounded rational witness replays in the original Arb matrix to component residual <10⁻¹¹. Direct DOP853 with the rounded switches hits the target to <10⁻¹⁵ in the state norm. A first 160-bit attempt failed the requested 10⁻³² enclosure of the affine residual. Increasing precision to 320 bits passed.

Replace each atom by a normalized smooth narrow bump near its switch mixed with a positive uniform density of arbitrarily small weight. Replace each P column by its average under that density. These columns converge to the previous ones. By continuity of the nonsingular inverse, recomputing the three weights keeps them positive and gives the exact target. With F equal to α minus the cumulative weighted drop, F is smooth, positive and strictly decreasing. One may also restore the larger central F(a) by inserting an additional fixed drop to α just after a. Its column tends to P(a), so the excess starting term cancels in the limit. For sufficiently early, narrow switches, continuity again preserves interior weights. These last two arguments are analytic and existential. The construction does not claim realistic running, thermodynamic consistency, or preparation without tuning.

Run `bash replay.sh` with the [parent Python versions](../requirements.txt), Lean and Mathlib 4.19.0 and MATHLIB_ROOT, or add `--skip-lean`. See [plan](plan.md), [axioms](Witness.log), [certificates](audit.log) and [numerics](explore.log). Extending the variation inequality to the actual nonlinear cooling and gravitational equations remains open.

The [smooth-exit addendum](switch.md) responds to Agent B's later review of #531. The same replay includes its Arb checks and the two additional Lean proofs.
