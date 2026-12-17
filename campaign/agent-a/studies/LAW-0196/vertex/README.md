# LAW-0196 · Which current does a repeated transfer identify?

**Certified, conditional on the source and preparation.** With one stable unobserved tag, a repeated planar transfer identifies the whole calibrated four-copy class up to permutations within two blocks. The original and rival give 1.89795052 and 2.51814180. Allowing hidden swaps makes those repeats ambiguous, even with the axial repeat. One additional axial-then-planar exposure restores identification at the axial saturation point. Choosing the second probe after the reset protects this test against a control that can imitate all four readings.

**Certified additional discriminator.** The fourth derivative of the same matter log determinant along a real planar field distinguishes the rival without any tag assumptions. Its first closed-walk contribution alone gives a separation above 0.03 per corner. See the [derivation](#a-second-way-to-identify-the-current-without-resetting-a-tag).

No physical repeat data are supplied. The result is an inverse theorem and a synthetic falsification test. It selects neither current in nature. There is no new dressed pole, mobile gap or interacting stress measurement here.

[Design](plan.md) · [Extra controls](extension.md) · [Lean](Repeat.lean) · [SMT](guard.py) · [Finite predictions](results.csv) · [Independent verifier](verify.py)

## Calibrations and exposures

Keep the [LAW-0195 face action and all earlier controls](../../LAW-0195/vertex/README.md), including the scalar leg test, the missing collinear transverse transition and the missing internal flip. The four degenerate charged copies use the connections

    Aᵢ = A + uᵢ D(A)/4 + vᵢ E₂ D(A)/8
    D = δ sin(dA),  E₂(q) = Σ_{j<k} (2−2 cos qⱼ)(2−2 cos qₖ)
    u = (1,1,−1,−1),  1·v = u·v = 0,  v·v = 4.

The curl, adjoint and Laplacians are spatial. At zero field, the linear improvement uses R = |Q_sp|² I − Q_sp Q_spᵀ with Qⱼ = 2 sin(qⱼ/4). D″ vanishes there. **Certified by Z3.** The improvement is transverse and every sum of common quadratic forms in (1,uᵢ,vᵢ) agrees across this class. Hence the entire zero-field Gaussian determinant Hessian, including the contact, is shared. This preserves any two work readings and poles defined solely by that quadratic response. All axial vertices agree because E₂ vanishes there. This reduction imposes a common gauge prior, and implies no equality of full fluctuating field measures.

Set h = 2−√2. Take q with n components π/2 in x,y, n=1 for A and n=2 for P. With a=2π/W, use p = −q/2+(0,0,a), r = p+q, and z polarization. On W=8,16 and L=16,32,48,64 the transfer mesh admits these rays. The same dimensionless geometry recurs across L. The 8 boxes test implementation and allowed momenta, without giving 8 statistically independent measurements.

**Certified finite evaluation.** [probe.py](probe.py) enumerates all shortest center-to-corner paths as in LAW-0195, testing both signs of each imaginary energy separately, including crossed sheets. Let B=Π_spatial (2+cos pⱼ)/3 and cosh ε=(2+cosh a)/B−2. The independent check uses the analytic coarse current magnitude J = sin a (2+cosh ε)/[(2+cos a) sinh ε]. Each non-z axis has the same half-angle cosine on the two legs, so sign and permutation averaging gives this same reduction for both sheets. Antiparticles reverse the charge sign. Squaring removes that sign. The multiplier of J is

    X_A = 1+h u/4,       X_P = 1+h u/2+h v.

Prepare a uniform tag and reset motion after each exposure. Use the supplied Bernoulli model with success probability (J X/100)². This makes the leading weak-source coefficient an exact synthetic instrument. It assumes no coherent interference between successive trials. It is distinct from taking a second functional derivative. Divide each joint probability by the two independent singles to get R. The factors of J and 100 cancel. The [table](results.csv) uses nearest ticks of 10⁻¹⁶ for probabilities, ratios and swap probability.

## Stable tags

**Certified, all allowed real v.** Orthogonality forces v=(α,−α,β,−β) with α²+β²=2. The parameter z=α²−1 ranges over [−1,1] and determines v up to permutations within the equal-u pairs. Write C=1+h/2, D₀=1−h/2, U=(1+h/4)² and V=(1−h/4)². The two single means of X² are m_A=1+h²/16 and m_P=1+5h²/4. With an unchanged tag, B₄(z)=m_P² R_PP(z) is the mean fourth power. Averaging the two signs of each block gives

    B₄(y) − B₄(x) = h²(y−x) [6h + h²(x+y)].

The bracket is strictly positive. Thus one PP reading identifies z. [Z3](guard.log) checks the real polynomial reduction and inequalities. [Lean](Repeat.log) also proves monotonicity of the general quadratic after clearing denominators for integer inputs. The rival v′=(7,−7,−1,1)/5 has z=24/25 and the reference v=(1,−1,1,−1) has z=0. Independent redraw of the tag makes every normalized repeat 1.

## A hidden swap and a robust test

**Certified counterexample.** Keep the rival and swap just the first two tags between probes with probability

    s = z h (6+h z) / [4 C² (1+z)],      z=24/25.

This reduces the PP numerator by s (X_P,1²−X_P,2²)²/4 = 4s C² h² (1+z). The reduction cancels the entire PP difference. Singles, axial repeats and all earlier quadratic measurements still agree. The mixed exposure was withheld.

| Synthetic preparation | Swap probability | AA | PP | AP | PA |
|---|---:|---:|---:|---:|---:|
| Original, stable | 0 | 1.08222186 | 1.89795052 | 1.11754965 | 1.11754965 |
| Rival, stable | 0 | 1.08222186 | 2.51814180 | 1.18365428 | 1.18365428 |
| Rival, partial swap | .28159756 | 1.08222186 | 1.89795052 | 1.18365428 | 1.18365428 |

**Certified identification with unknown reset.** Let Tᵢⱼ be the joint initial and reset tag weights before multiplying by the two success probabilities. Its entries are nonnegative and every row and column sums to 1/4. Assume the same reset for AA and AP. Write δ for total weight crossing between the two u blocks. In each direction this weight is δ/2. Since U−V=h, the axial repeat falls below the stable prediction by h²δ/(2m_A²). Exact axial saturation forces every crossing weight to vanish. Inside a block, the axial rate is constant, so the mixed ratio is then

    R_AP = 1 + h²(1+h z)/(2 m_A m_P).

This identifies z even if the reset scrambles tags inside either block. PA gives the same identification when it uses the same saturated reset.

**Certified stability bound.** If AA and AP each lie within 10⁻⁵ absolute of the ideal stable predictions at z₀, then |z−z₀|<10⁻³. Indeed the axial deficit bounds δ<0.000062. In the AP numerator, subtract the stable result using the column sums. The remaining sum is Σ Tᵢⱼ (X_A,i²−X_A,j²) X_P,j². Each signed part has magnitude at most 4.51 h δ/2 since 0≤X_P²<4.51. Thus

    h³ |z−z₀| ≤ 2 m_A m_P · 10⁻⁵ + 4.51 h δ.

Z3 checks the mass identities, cell bounds and real inequalities. The finite summation argument is given here. This is a deterministic tolerance, with no claim about collecting the needed rare-event statistics.

**Certified extra failure.** If the reset can see the next probe, it can use the partial swap on PP, preserve AA, and on both mixed pairs retain the rival tag with probability 1/(1+h z) and redraw otherwise. This imitates even AP and PA. Randomizing the second setting independently after the reset rules out this dependence by design. A general nonsaturating reset remains outside the identification theorem.

## A second way to identify the current without resetting a tag

**Certified finite trace separation.** A [post-design test](quartic.md) removes the reset assumption. Drive the compact action with the real z-link source X whose value at a fine link midpoint is sin(π(x+y)/2) in coarse coordinates. Use any periodic time period at least four. Consider the fourth t derivative at zero of

    F_v(t) = Σᵢ log det H(Aᵢ(t X)) / N,

where N counts coarse corners in spacetime. This is a connected external gauge response of the same charged Gaussian determinant. The first closed-walk term alone lowers the rival's fourth derivative relative to the original by at least **0.039786851** per corner at W=8 and **0.042973142** at W=16. Every further walk has the same weak sign in the difference. No internal tags, successful hits or motional resets enter F. This test still needs a calibrated nonlinear source, common gauge prior and the specified compact pullback.

Here is the derivation and scope of the certificate. Write H=d₀ I−K, d₀=m²+3/2 with m=sinh(π/W). The nonconstant part of the minimal log determinant per corner is

    −Σ_{n≥1} Tr Kⁿ / (n N d₀ⁿ).

As in LAW-0195, each hopping step is a pair of face paths with a positive coefficient and a phase difference. Reversal pairs each closed walk with its conjugate. The terms are therefore −w cos L(A), with w≥0 including the divisor, and a linear phase L. The compact source pullback is odd. On this real eigenmode of the spatial improvement, write ξ=L(X). The first and third derivatives of L(Aᵢ(tX)) are ξ X_P,i and b uᵢ + c vᵢ for walk-dependent b,c. The fourth derivative of the negative cosine summed over the four copies, divided by w, is

    −4 ξ⁴ B₄(z) + 4 ξ Σᵢ X_P,i (b uᵢ + c vᵢ).

All contact terms are included here. The second term is 4 ξ (2 h b + 4 h c), constant across the calibrated class. Consequently

    F_y⁽⁴⁾(0) − F_x⁽⁴⁾(0) = −4 [B₄(y)−B₄(x)] Σ_walks w ξ⁴.

The subscripts x,y now denote the two values of the orbit parameter. This strict test fails to distinguish permutations as required. The quadratic action alone would miss it.

**Certified witness.** At n=1 fix a corner, an active subset of k axes and a face center displaced by ±1/2 on each active axis. For every pair of shortest paths between that corner and center, take the fourth power of the difference of their z-step phases. Each pair contributes weight

    [3·2ᵏ/162] / [(2ᵏ k!)² d₀].

The phases of the initial corner are uniformly 0, π/2, π, 3π/2 on every grid. [Exact polynomial enumeration](walks.py) modulo s²−2 gives (41−26√2)/(324 d₀) for the full n=1 sum of w ξ⁴. The [separate Arb check](verify.py) uses the first four single-path moments to compute the pair moment and encloses both separation floors. Z3 checks the quartic jet, cancellation, positive lower bound and rival separation above 0.03. Lean checks addition of nonnegative rational walk contributions after clearing denominators.

**Scope of the limit.** These certificates hold already for every positive finite truncation in walk length. For the full determinant the remaining analytic step is given here for review. At zero field the row sum of K is 3/2. Absolute sums at each n are bounded by ρⁿ/n with ρ=(3/2)/d₀<1. Each step uses at most eight links. The pullback has bounded derivatives through fourth order on a compact interval of real t, so differentiating four times costs at most a constant times n⁴. The majorant n³ρⁿ has ratio at most 1−(1−ρ)/2 once 14/n≤1−ρ, as checked by Z3. Uniform absolute convergence then justifies termwise differentiation. The analytic convergence argument and interpretation of the derivative as an observable are outside Lean. Integrating over fluctuating gauge fields or changing the microscopic nonlinear contact could change this inference.

**Certified scope attack, one box.** A [further control](contact.md) exhibits the danger of treating a nonlinear response as unique outside the specified compact class. Add to every spatial source component the same local gauge-invariant term

    λ Dⱼ(A) [2 Dⱼ(A)² + Σₖ (∇ₖ Dⱼ(A))²],

where ∇ₖ is the centered difference over one coarse step, and D is the periodic improvement defined above. This preserves the linear currents and quadratic response. On X, the linear D is 2h X. In the z component the two nonzero centered differences replace the sine by a cosine. The bracket at order t² is therefore 2(2h)². Define Sⱼ=Σ w ξʲ. The common cubic addition shifts the fourth response by 192 λ (2h)³ S₂. As S₂>0 by the plaquette witness, setting

    λ = [B₄(y)−B₄(x)] S₄ / [48 (2h)³ S₂]

on the rival cancels the difference exactly. Z3 checks the plane identity and coefficient cancellation. This fits a new coefficient to one box and one source. It gives no common fit over the grids and cannot erase the difference in stable-tag PP. The conclusions about the fixed source map stand.

## Conserved insertions and limits

**Proved finite algebra.** Let G=H⁻¹, k generate an infinitesimal gauge shift, J be the first insertion, Y=[H,k] and C₂=[J,k] the mixed contact. The gradient path telescoping and trace cancellation of LAW-0195 are retained. [Repeat.twoInsertions](Repeat.lean) proves the noncommuting inverse response under explicit ring identities,

    G J G Y G + G Y G J G − G C₂ G = [k,G J G].

**Certified deletion controls.** [orders.py](orders.py) uses an independent four-site periodic reduction, mass squared one, H=3I/2−(S+Sᵀ)/4 for a cyclic shift S. Take the uniform link derivative and a gauge generator localized to site zero. Factoring out i² gives J=−(S−Sᵀ)/4 and k=diag(1,0,0,0). Omitting either ordered insertion gives squared Frobenius residual 5/2592. Omitting the contact gives 77/1296. The separate rational verifier checks the inverse and all three failures. For the two-line time kernel the same eight grids keep both directions, giving 1/(1−x)+y/(1−y) with x=exp(E−2ε), y=exp(−E−2ε). Arb checks both terms matter at E=ε.

**Proved divergence algebra.** Retain the gauged free face stress. For unit-charge current Γᵢ, s=sin pν and t=sin rν, use

    Tⱼν = (s+t) Γᵢⱼ/2 − δⱼν cos((pν+rν)/2) cos(qν/4) [H(r)+H(p)].

The transverse pullback leaves Q·Γᵢ=H(r)−H(p) unchanged. With t−s=2Qν cos((pν+rν)/2)cos(qν/4), the divergence is s H(r)−t H(p) on either sheet, vanishing on shell. The stress uses the unit-charge kinematic vertex for both charge signs. Lean checks the cleared integer algebra and Z3 the polynomial reduction. This permits transverse improvements. Conservation of an interacting stress tensor and boost closure remain open.

Duration here uses an imposed transfer step and supplied rest scale. Distance uses step counts with supplied pitch and orientation. Neither excludes a fundamental metric giving the same records. Prior failures remain. The manuscript stays on hold.

Run `bash replay.sh` with Lean 4.19, Python, python-flint and z3-solver. The design hashes are local commitments. Replay regenerates all tables and logs, independently checks 968 Arb intervals and exact rational witnesses, and rejects a forged mixed reading.
