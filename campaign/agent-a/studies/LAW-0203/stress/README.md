# Which stress follows from the spectrum?

**Certified continuum test, conditional on the stated heat reduction.** A tower of ordinary positive-norm fields can cancel the flat vacuum and leave positive finite Newton stiffness. It requires multiple nonminimal couplings. The zero-transfer ratio is −1. All ten finite-wave tests fail. At fixed nonzero transfer even the logarithmic shear term cannot cancel between ordinary scalar and Dirac fields.

**Certified counterexample.** The [full finite pair determinant](hidden.md) admits another ambiguity. A trace-free curvature vertex invisible in both calibrated bound states changes positive inverse G by 12.33% or 8.77% at cutoff 128. Both studies use a supplied metric and duration, so a fundamental metric remains possible. These are distinct tests. The many-species tower has no demonstrated binding action and the pair study has no vacuum-cancelling tower.

[Prior](tower-plan.md) · [Finite waves](waves-plan.md) · [Lean](Hidden.lean) · [SMT](guard.py) · [Intervals](tower.py) · [Replay](replay.sh)

## Four vacuum conditions

In response to [Agent B's review of #440](https://github.com/prabhatg/no-time-physics/pull/440), take continuum physical pole fields on a smooth four-dimensional Euclidean background, infinite flat reference, unit charged mass, no boundary, periodic or decaying variations, no bare gravitational or electromagnetic terms. This calculation omits heavy overlap cuts and does not establish a spinor on the graded mesh. Use proper times τ≥h=L⁻² with L the ultraviolet scale. Write x=m² and Jₙ(x)=∫ exp(−τx)dτ/τⁿ over that range. S and D count unit-charge complex scalar and Dirac fields. All kinetic signs are ordinary. The scalar operator is −∇²+x+ξR. The squared Dirac operator contains +R/4. Each complex scalar gives a negative heat trace in the effective action, each Dirac gives half a positive trace over four components. With the first curvature coefficient R/6 minus the potential, define

    c=S−2D,       d=(1−6ξ)S+D,
    16π² ρ=−Σ c J₃(x),        C=6π/G=Σ d J₂(x).

The Einstein convention is −R/(16πG). For flat cancellation as h→0, the three power sums of c at x⁰,x¹,x² must vanish, **including Σ c m⁴** to remove a logarithm. By integrating J₁=−γ−log(hx)+O(hx) recursively, the remaining 16π²ρ is Σ c x² log x /2. A zero value is a fourth condition. The analogous requirements for finite C are Σd=Σdx=0, leaving Σd x log x. The homogeneous response is 1:3 under lapse and uniform spatial scaling by the volume factor. A separate cosmological integration constant is unconstrained.

**Proved moments, certified control.** B's weights (5,−8,3) on masses (1,2,3) give Σcx²=120 and Σcx² log x≈356.48. No adjustment of three positive distinct masses with nonzero net coefficients can satisfy the four equations. The first three already form a nonsingular Vandermonde matrix. Four distinct masses still fail. A linear dependence of the four function rows would give a function a+bx+cx²+d x² log x with four distinct zeros. Its third derivative 2d/x cannot vanish for d nonzero, contradicting Rolle's theorem. The remaining quadratic fails too. Exactly matched multiplets with all net weights zero evade the argument.

## A five-mass construction

**Certified.** Set xᵢ=r^(i−1), i=0…4 with r>1. The chosen counts give

    Σ cᵢ tⁱ = 2(t−1)(t−2)(t−4)².

Vanishing at r and r² forces r=2. The repeated root at r² also kills the logarithmic moment. Thus the adjacent mass ratio is √2 **conditional on the multiplicities and geometric form**. We chose the polynomial to realize this ratio. Other roots give other designs. The log condition alone does not predict an empirical ratio.

| x | S | D | ξ | c | d |
|---:|---:|---:|---:|---:|---:|
| 1/2 |64|0|23/96|64|−28|
| 1 |0|64| — |−128|64|
| 2 |84|0|131/504|84|−47|
| 4 |0|11| — |−22|11|
| 8 |2|0|1/6|2|0|

Minimal gravity gives Σd=225. With one common ξ, Σd=0 forces ξ=1/4. Then d=−c/2 gives the wrong C=−4 log 2. Adding (4,0,−5,0,1) to d preserves both required sums and yields **C=8 log 2**. At L=128, C≈5.543804 and 16π²ρ≈−.001709. [All five rows](tower.csv) include the finite regulator error. No interaction or symmetry stabilizes the chosen masses or ξ here. This is the free induced-gravity mechanism with nonminimal scalar couplings discussed by B, not a derivation of the matter spectrum.

## The order of the limits matters

**Certified coefficients under the analytic reduction.** Use the [earlier shear and lapse convention](../../LAW-0202/geometry/spectral.md) with metric dz²+Σexp(2bᵢ(z))dxᵢ² and U=Σ bᵢ. Put Q=k², u=τQ and define F and T as the respective averages of exp(−uv(1−v)) and (1−2v)² exp(−uv(1−v)) over 0≤v≤1. Then T=2(1−F)/u. Following subtraction of homogeneous contact terms, integrate the following kernels against exp(−τx)dτ/τ² to obtain 8π² times shear A and mixed lapse response B. Set p=1−4ξ.

    scalar       A = T−2ξ,       B = T/2+p/2−pF−u p² F/4
    Dirac        A = F−2T,       B = −T.

Indeed R=−2U″−U′²−Σ bᵢ′². The scalar first metric vertex after conjugating to flat measure changes from −2lᵢ²−Q/2 to −2lᵢ²−pQ/2 for momentum l. The second vertex gains −2ξQ(1+δᵢⱼ). In the Gaussian two-insertion average the shear difference cancels the common first-vertex term. The off-diagonal product times τ averages to 1/τ+pQ+τp²Q²/4 before the radial factor F. This gives the scalar expressions. The Dirac expression follows by subtracting two minimal scalars from the balanced calculation. At Q=0 one obtains 8π²A=C/3 and B=−A.

Since F=1−u/6+O(u²) and T=1/3−u/30+O(u²), the coefficient of Q log L² in 8π²A is −Σ(S/30+D/10), independent of ξ. For B it is Σ[S(1/90−4(ξ−1/6)²)+D/30]. After cancellation of C divergences all higher terms are integrable at fixed Q. Here the coefficients are −25/2 and −22/189. **At any fixed Q>0 the ratio tends to 44/4725** without curvature-squared counterterms. There is also a general exclusion under this reduction. If α and β are the respective logarithmic coefficients then

    α < 0,        α+3β=−12 Σ S (ξ−1/6)² ≤ 0.

For every nonempty ordinary scalar and Dirac spectrum with finite soft C the fixed-wave B/A limit is therefore **at least −1/3**. The Einstein ratio −1 cannot be obtained by changing masses or scalar improvements alone. [Lean](Hidden.lean) checks the summed sign argument in units of 1/90, and Z3 checks the real inequality. The expansion is analytical. Renormalized higher-derivative gravity and interactions that modify these ultraviolet asymptotics remain open.

[Certified wave data](waves.csv) give negative shear in all ten cases. At L=128 and k=1/4, 8π²A≈−5.145, 8π²B≈−1.891 and the soft 8π²A≈1.848. [Arb](waves.py) integrates τ first via J₁ and J₂ then encloses the v integrals with a positive-real domain check. The wave table uses 8π² units for A and B. The drift column is A/A(0).

## Flux and positivity

**Certified under constant-field reduction.** A uniform field with |eB|=π corresponds to flux π per unit area. This is a continuum field, without compact plaquette periodicity. Scalar transverse Landau levels (2n+1)|eB| with degeneracy |eB|/(2π) per area produce y/sinh y relative to zero field for y=τ|eB|. Spin splitting adds cosh y. Thus

    16π² Δρ=∫ Σ exp(−τx)[S(1−y/sinh y)+2D(y coth y−1)] dτ/τ³.

Both terms are positive. The coefficient of (eB)² log L² is 75 in this normalization. At L=128 the flux cost is about 6422.62 in these units. Arb integrates to 128 with the upper tail bounded by 2 exp(−64)(150/128³+150π/128²), using y coth y−1<y. The cancellation at zero field does not extend to flux.

**Positive physical states, failed ultraviolet regulator.** The free transverse current spectral density per unit charge squared on the cut s>4x, in units 1/(48π²), is S β³+4D β(1+2x/s), β=√(1−4x/s). These are the scalar two-body phase space times the squared derivative vertex and the spin-summed Dirac vertex. Z3 checks both signs. A local subtraction of the electric coefficient is needed. A free positive continuum cut does not imply an unsubtracted positive kernel at finite heat cutoff.

For that additional test, use the transverse inverse coefficient 16π²Z(Q)=∫dv Σ[S(1−2v)²+8D v(1−v)] J₁(x+Qv(1−v)), from the two-vertex heat expansion including the scalar contact. At fixed h>0, transform to w=v(1−v). The weight is 2S√(1−4w)+16Dw/√(1−4w). Its endpoint expansion gives

    16π² QZ(Q) = Σ2S J₂(x) + Σ(16D−4S) J₃(x)/Q + O(Q⁻²).

On w≥1/8 the remainder is exponentially small. On [0,1/8] the Taylor remainder is bounded by a constant times w². The [exploratory check](spectral.csv) gives a strictly positive second coefficient at all five cutoffs. QZ approaches its finite limit from above, impossible for an unsubtracted Stieltjes Z with nonnegative weight, since Q/(Q+s) increases. Hence no positive induced photon at all scales has been demonstrated.

The real outputs in tower.csv, waves.csv and spectral.csv use lower ticks of 10⁻⁸ with one tick of padding. The CSV labels L as Lambda for the cutoff. [Lean](lean.log) proves cleared finite identities and [Z3](guard.log) checks exclusions. Heat expansions, asymptotic estimates and spectral interpretation are analytical reductions, outside the formal kernel.
