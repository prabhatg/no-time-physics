# A signed detector test of minimal coupling

[Primary plan](plan.md) · [Additional controls](contrast-plan.md) · [Action](field.md) · [Lean](Cone.lean) · [Interval code](magnet.py) · [Log](magnet.log)

**A/P.** Use the notation of the action. Compute the interior F independently of the path prescription. With x=bs define

    H(s,z)=(x/sinh x) exp[−ts−zb(coth x−1/x)/4] = Σ h_n(z) sⁿ,
    F(σ,z) = −Σ_{i≥0} h_{i+1}(z) (σ/4)ⁱ/i!.

Indeed q=b coth(bs)−1/s obeys q′=b²−q²−2q/s. Substitution gives

    s H_s + 2z H_z + s[(t+3az)H − 4(H_z+zH_zz)] = 0.

[Cone.riccati, transport and recurrence](Cone.lean) prove the reductions. Since h₀=1, h₁=−t−az this gives both the requisite characteristic value and the interior wave equation coefficient by coefficient. For example, at z=0 the linear term in σ is −t²/8+b²/24. Local analytic bounds on H in s uniform on any compact z set and the extra factorial give termwise differentiation on compact sets of both variables. The retarded solution is unique by the inverse construction in [field.md](field.md), or by pairing the difference with advanced solutions on a compact causal diamond. At b=0 the free response follows by taking H=exp(−ts).

## A finite aperture

**A/C.** Reference the received amplitude to a straight return path. Let J_b denote the timelike interior of the retarded kernel averaged with dν, after removing that straight phase. This J_b differs from the Laplace transform appearing in the gravity hypothesis. The measured quantity is D=(J₀−Re J_b)/|J₀|=F_b/F₀−1, with F here integrated over the spectrum. J₀ is negative. D is a ratio of signed amplitudes and need not be bounded by one. Keep the [parent aperture](../LAW-0219/probe/README.md) of invariant duration .99 to 1.01 and sinh rapidity at most .01 relative to the magnetic lab. Hence σ∈[.9801,1.0201], z∈[0,.00010201]. A common nonzero positive collection measure gives a weighted average of pointwise ratios because F₀≥M₃−1.0201 M₄/8>0. No gain drift or field-dependent reweighting is permitted.

The norm summing absolute x coefficients weighted by 2 to their degree is submultiplicative. Write S=sinh(x)/x. Geometric inversion gives ‖1/S‖≤I=1/(2−sinh(2)/2). Since 1/x−coth x=(S−cosh x)/(x S), its norm is bounded by C=(cosh(2)−sinh(2)/2) I/2. Put m=2/b, w=z_max b C/4, Y=b σ_max/8. For positive b keep h through degree N=168, and mass and z powers separately below R=28. By the exponential tail inequality and the ratio of successive omitted terms the error is bounded by

    M₂ (b/2) I exp(m+w) [Y^N/N!/(1−Y/(N+1)) + exp(Y) (m^R+w^R)/R!].

The [Arb calculation](magnet.py) bounds this below 10⁻¹⁴ for all three fields. For b=0 the alternating first omitted term is below 10⁻⁵⁰. Use the inherited [moment recurrence](../LAW-0218/spectrum/README.md), recenter the σ polynomials at 1, then evaluate 256 closed subintervals with the full transverse interval. An independent center calculation uses only the wave recurrence, starting at f₀₀=t and f₀₁=a, all other f₀ⱼ zero,

    4(i+1)(i+2+2j) f_{i+1,j} =
        4(j+1)² f_{i,j+1} − t f_{i,j} − 3a f_{i,j−1}.

Out-of-range negative indices vanish. Both calculations use the same spectrum and truncation. Their center intervals overlap at each field.

| b | D at rest at unit duration, rounded | Certified full aperture enclosure |
|---:|---:|---:|
| 0 | 0 | [0,0] |
| 20, additional test | 13.38373 | [13.258,13.483] |
| 40 | −17.15550 | [−19.618,−14.709] |
| 240 | 121.90719 | [−.454,235.895] |

The broad b=240 box alone does not certify a sign. The compressed Wilson loss has magnitude ≤2. For resolved transport, bound the real phase change on each path by 2. At S₀=1.0201, summing the absolute free series gives a cap

    2 [M₃+M₄ S₀/8+M₅ S₀²/(192(1−S₀/48))]/[M₃−M₄ S₀/8] < 2.458.

**C.** D(40)−D(240)/36 lies in [−26.171,−14.697]. This cancels any common additive multiple of b² in D, including one separately chosen by a rival. Either Wilson rule has absolute contrast below 3. Independent ±.001 errors per reading preserve separation, also checked with relaxed bounds in Z3. For the additional b=20 test let w₀=1/4, u=w₀(36−w₀)/35, v=w₀(w₀−1)/(36·35). Then D(20)−u D(40)−v D(240) cancels b² and b⁴, gives [17.014,18.528] and has Wilson bound below 4. This extension was chosen after seeing the primary response. A freely fitted b⁶ term together with b² and b⁴ interpolates all three fields. A general endpoint kernel can match every field.

**A.** For an external traceless diagonal color direction giving fundamental charges (+q,−q,0), conjugation leaves the reference real part invariant. The coherent normalized trace therefore multiplies D and both contrasts by 2/3. Using the same charge magnitude on all three colors would fail that check. This has no noncommuting gluon dynamics or nuclear binding.
