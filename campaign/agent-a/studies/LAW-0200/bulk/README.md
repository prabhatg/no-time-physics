# Two paths, one determinant and a frequency test

[Initial design](plan.md) · [Larger box](size.md) · [Same grid](same.md) · [Diagonal rays](rays.md) · [Residue](obstruction.md) · [Invariant test](invariant.md) · [Density](potential.md) · [Integer work](copies.md) · [Mixed response](rotation.md) · [Discriminator](difference.md)

## Model and assumptions

Take the [LAW-0199 oscillator](../../LAW-0199/bulk/README.md) at η=0. Lengths use cubic links of pitch a=2π/W. A periodic cube has L sites on each side. Canonical time and the vacuum are inputs. Take unit mass and a complex field. Tᵢ shifts by one link with a compact phase. Add to the positive spatial operator

    β/a² Σ_{i<j} [Tᵢ,Tⱼ]† [Tᵢ,Tⱼ].

The two paths have identical endpoints, so each commutator transforms covariantly. The squared difference is a diagonal weight translated by one plaquette corner. One can average the four incident corners to impose reflection symmetry. We take this symmetric convention. Neither choice changes the quadratic vacuum calculation. The weight is 2−2 cos Φ, Φ the oriented flux. Thus it vanishes through first order on flat links. There is no pure field term in the action. Its second derivative acts like a freely adjustable magnetic term once the matter fluctuates. This is an extra coupling. [Rivals](../vertex/README.md) show the ambiguity.

At zero field the free frequency x satisfies

    x²=1+Σ f(apᵢ),    f(t)=acosh²[3(2+cosh a)/(2+cos t)−2]/a²−1.

Write dᵢ=∂f/∂pᵢ, brackets for the mode sum per physical volume. Variation of the vacuum energy Tr √(x²+δK) gives Tr(δK/(2x)) to first order in δK. For link phases a Aᵢ and midpoint lattice momentum kᵢ=2sin(aPᵢ/2)/a the added inverse photon response is

    β A (k²I−kkᵀ),   A=a²⟨1/x⟩.

It affects neither density nor the linear current at zero field. The soft electric and original magnetic coefficients for distinct axes are K=⟨d₁²/(16x⁵)⟩ and H₀=⟨5d₁²d₂²/(64x⁷)⟩. Use H=H₀+βA. At W=16,L=64 only, round (K−H₀)/A to nearest 10⁻⁸. **Certified** β=.00235164. No other fit of this coupling. [Z3](guards.log) also permits a common β within the 1% soft gate. The finite-volume uniform twist is subtracted in gradient readings, retained in cert.csv and bounded below .001 of the axial magnetic response in magnitude. The old flat-holonomy failures survive.

## A global charged group-speed bound

**Proved finite reduction and certified intervals.** At fixed momentum |∇x|² is the weighted mean of dᵢ²/[4(fᵢ+1/3)] with weights fᵢ+1/3. The one-dimensional supremum is attained in three dimensions by taking all components equal. [Lean](Cone.lean) checks the sum after clearing denominators. Set u=1−cos t, z=3(2+cosh a)/(3−u), h=acosh(z−2). The diagonal ratio is

    h² z² u(2−u) / [(3−u)² (z−1)(z−3) (h²−2a²/3)].

[Arb subdivision](speed.py) covers [0,2] and checks a witness below the upper endpoint. [Results](speed.log) give W, lower and upper speed in 10⁻⁴ and nodes visited. Every upper endpoint lies below one and below √(H/K) on the primary boxes. W=64 gives .9974 to .9976. Finite-momentum phase speeds can be smaller. This bound cannot by itself exclude radiation or a precursor.

## Pole and binding tests

At transfer P, y=x(p+P), s=x+y. On an axial ray with transverse polarization d, R=d²/(2xys), C=⟨d²(x⁻³+y⁻³)/8⟩+βAk², M=C−⟨R⟩. Find the first root in z below min s² of

    Π(z)=M−z⟨R/(s²−z)⟩,    D(z)=−Π′(z)=⟨R s²/(s²−z)²⟩,
    Z_L=⟨(x−y)²/(2xys k²)⟩.

The two orders, seagull and original stability estimates are as in LAW-0199. For mixed directions use Jᵢ=(fᵢ′−fᵢ)/kᵢ, where the prime denotes a shift by P. For kᵢ=0 take dᵢ. The diagonal contact before curvature is ⟨Jᵢ(1/x−1/y)/(2kᵢ)⟩ at nonzero component and the subtracted axial C without curvature otherwise. Then J·k=y²−x² gives the static Ward identity. Test the transverse vector (1,−1,0)/√2, plus the third axis on face diagonals. Reflection and permutation symmetry decouple them. [Six W=32 readings](rays.csv) pass 1% speed and static gates, while Z_L/D misses throughout. Full nonzero momentum matrix signs on smaller cubes are [checked separately](../pair/README.md).

Mix two equal-charge flavors by a local auxiliary h with |h|≤.1 and bare cost g⁻¹|h|². The determinant curvature at zero mixing uses B(z)=⟨s/(2xy(s²−z))⟩. Fix g⁻¹=B(E₀²,0) separately for E₀=1.50 and 1.99 at each cutoff and size. Require .99g⁻¹>B(0,0) for the flat-field stability bound and solve B(E²,P)=g⁻¹. The photon and both neutral probes use the same charged modes. The two binding contacts are alternatives. The pair gap score is

    S=(min s−E)/(√(4+P²)−√(E₀²+P²)),    κℓ=√(1−E₀²/4) La.

**Certified.** At W=64, L=1024, P=2, S lies in [1.0025339,1.0025340] and [1.0094360,1.0094371] with κℓ above 66 and 10 respectively. All three dispersion speeds pass together on the same grid. The main L=256 weak score .87181 fails localization. At odd sharing P=.25 on L=256 even the deep ratio 1.03078 fails 1%. The auxiliary mode has no bare kinetic term. Its binding is independently calibrated. A fluctuating gauge field and finite-copy recoil are outside this saddle.

## What the residue measures

**Proved algebra and certified ratios.** At a simple root z, the static inverse response 1/M has contact fraction M/C and pole fraction M/(zD). The remainder is nonnegative. With r=⟨R⟩, b=⟨R/(s²−z)⟩ and c=⟨R/(s²−z)²⟩, the remaining fraction times CD equals z(rc−b²), a weighted variance. At W=64, L=256, P=2, [the split](weight.csv) is about .00483, .94417 and .05100. Thus a single propagating oscillator changes static exchange.

For any new z′≥1.98², with the same current spectrum below threshold, the slope cannot fall below D(z)[(T²−z)/(T²−1.98²)]² when z≥1.98² and T=min s. Compare terms using the lowest s, then add. At fixed Z_L, arbitrary static additions and independent positive spectral additions to the inverse kernel cannot reach Z_L/D≥.99 in any of the eleven P=2 boxes with W≥16. The [largest upper bound](guards.log) is .979864. This excludes the unit target and hence also the stricter rounded-wire ratio at P=2, where rounded ω² exceeds k². It does not require an interacting theory to satisfy that wire condition.

## Same invariant, different readings

**Exploratory controls, certified inequalities.** A static electric estimate at spatial momentum P probes spacelike Q²=P². A light pole near unit speed probes Q² near zero. Test K/D against one at the latter. This passes at W≥32 and P≤2. The distinction matters because a covariant interacting model can have a running electric response.

Use continuum scalar vacuum polarization as an explicit rival. With unit mass the two scalar lines combine under Feynman parameter u to denominator (l²+1+u(1−u)Q²)² after translating the loop variable. The momentum tensor term has weight (1−2u)² and the seagull restores transversality. Subtract at zero before radial integration. The four-dimensional radial measure is t dt/(16π²), t=l². Integrating the difference gives

    Δ(Q²)= ∫₀¹(1−2u)² log(1+u(1−u)Q²) du /(16π²).
    Δ = 2[atanh(r)/r³−1/r²−1/3]/(48π²),   r²=Q²/(4+Q²).

This follows by integrating by parts in 1−2u. For background see [Watari's scalar-loop exercise](https://member.ipmu.jp/taizan.watari/Lectures/12s-UTgrad-TEP/12s-TEP-hw-08.pdf). The finite comparison uses the expression above and checks its low-Q positive series with a geometric remainder. The continuum reference is assumed. No continuum-limit theorem is claimed.

1. [First subtraction](running.csv). At W=64, P=2, (K−Z_L)/Δ=.95101. It fails 1%.
2. [Potential response](potential.log). A continuum A₀ measurement uses the density inverse k²Z_L divided by P². The ratio (K−k²Z_L/P²)/Δ becomes 1.00504. The difference from P=1 to 2 removes K and gives 1.00535 of the predicted change. This second normalization was introduced after the first failed. It changes which work is compared. The original result stays.
3. [Finite work](copies.log). For N two-flavor copies set N=round(4/K) once per pitch. The external density has mean square one. Compare 1/(4N k²Z_L) with 1/[2P²(8−2NΔ)]. All three work rows pass at each W≥16. The required N changes from 643 at W=16 to 334 at W=64. Z3 excludes even one real count keeping both soft strengths within 1% of 1/8. The work is quadratic, with no estimate of finite-N corrections.
4. [Mixed readings](comparison.csv). At u=Q²=P²+ν², test F_T=[M+(u−P²)A(u)]/u with A(u)=⟨R/(s²+u−P²)⟩. Here A(u) denotes a frequency function separate from the curvature coefficient above. The density F_L=⟨(x²−y²)²/[2xys(s²+u−P²)P²]⟩ uses the same state. The ten W=64 comparisons to K−Δ at u=1,4 all pass 1%. Yet the running part (K−F_T)/Δ reaches 1.59437 at P=2,u=1. Removing the measured soft anisotropy gives 1.13512. A large common constant can hide the error.
5. [Discriminator](difference.log). At P=2 define I(u)=u[K−Δ(u)]+(4−u)A(u). Agreement on the running term to 1% requires M within .01uΔ of I(u). The two held-out u=1/16,1/4 give disjoint intervals even after outward rounding. On W=64 the first requires M≥.04525983663 and the second M≤.04525956809. The first lies above the second on all seven pitches. A frequency-independent term cannot do this. An additional inverse response nondecreasing in u cannot either. For example an independent positive oscillator with no intervening pole contributes a derivative proportional to 1/(s²+u−4)² with positive sign. This stronger monotonicity test was added after seeing the interval ordering. Changing the current, K, or the continuum reference could evade it. The 1% tolerance is on a small subtracted quantity, not on the full propagator.

## Verification

[Replay](replay.sh) checks hashes of staged protocols, Lean identities and Z3 signs. The protocols specify the order of tests, with no claim of externally timestamped registration. Numerical candidates use double precision. Independent C++ sign brackets use Arb meshes of radius 10⁻¹², scaled volume, adjacent binary64 endpoints after operations including square roots, no fast math or fused contraction. Positive denominators and monotonicity justify each first-root bracket. All three indices are included with symmetry factors. At L=1024 this is 1,073,741,824 modes. The verifier rejects a displaced root. A first numerical proposal omitted the new contact from C, and the original bracket was too wide for a weight output. Both checks failed before correction. The 10⁻⁸ squared-frequency proposals now use ±3 axial ticks and ±20 diagonal ticks. The same-box check uses ±30. Big neutral proposals use ±20 at 10⁻⁹.

In cert.csv keys W,L,1,q precede endpoint pairs in 10⁻¹⁰ for z,Z_L,M,T²,C,twist,K,H,sampled axial maximum,Z_L/D,k²Z_L/M,A,β required for exact soft matching, contact fraction and pole fraction. Neutral rows add B(0,0) and two triples of z, inverse coupling and derivative. big.csv gives W, T² and two neutral z intervals. full.csv gives W, light and charged speed, static ratio and Z_L/D. rays.csv gives W, dimension of ray, momentum per active axis, polarization, light speed, light/charge, static ratio and Z_L/D. rotate.csv and near.csv give two pairs A(u),F_L (placeholder zero at P=0). These use 10⁻¹⁰ too. Processed tables use 10⁻⁷, except difference.log at 10⁻¹¹. Tables with pass flags use 1 for success. Analytical reductions are stated assumptions of the certificates.
