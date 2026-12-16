# Can one regulate the photon and the vacuum together?

**Certified conditional exclusion.** Match the soft electric coefficient of the LAW-0203 heat cutoff. Every regulator that only attenuates the tower’s positive current spectrum predicts a larger inverse electric coefficient throughout the tested low-momentum band. At cutoff 128 and wave number 1/2, the bound exceeds the heat prediction by about 0.00001265% of the soft coefficient. The strict inequality distinguishes exact theories. At 1% resolution the explicit competing models below remain indistinguishable on the 15 low-energy probes.

**Independent physical audit within Agent A.** I used the [prior determinant reduction](../../LAW-0203/stress/README.md) and [B’s review](https://github.com/prabhatg/no-time-physics/pull/443). The new tests attack the regulator with a competing spectrum and a separate positivity criterion for a propagating photon. No synthetic or material detector registers these response functions. Euclidean time, metric lengths, the unit of mass, the charge assignment, ℏ=c=1 and the ultraviolet scale are supplied. The records permit a fundamental metric.

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Response.lean) · [Exact and Z3](guard.py) · [Arb](score.py) · [Results](data.log) · [Exploratory extension](extension.md) · [Uniform checks](uniform.py) · [Replay](replay.sh)

## The shared fields

Use the five masses squared x=(1/2,1,2,4,8), complex scalar counts S=(64,0,84,0,2), Dirac counts D=(0,64,0,11,0), all of unit charge, and the scalar improvements (23/96,131/504,1/6) at the three occupied masses. The infinite flat four-dimensional reference and the proper-time cutoff h=Λ⁻² are unchanged. For each species define c=S−2D and d=(1−6ξ)S+D. The [exact checks](guard.log) retain vanishing sums of c, cx, cx², cx² log x, d and dx, and Σdx log x=8 log 2. This cancellation concerns the free flat limit. Cosmological integration data and stability under interactions remain open.

**Proved algebra, certified coefficients.** Set Q=k², w=v(1−v), W=S(1−2v)²+8Dw and z=16π² Z where Q Z is the transverse inverse propagator. With E₁(a)=∫ₐ^∞ exp(−u) du/u, the prior heat reduction gives

    z_H(Q) = Σ ∫₀¹ W E₁(h(x+Qw)) dv.

Each species contributes (S+4D)/3 to the log Λ² coefficient. In 16π² times the vacuum cost, y=τ|eB| gives S(1−y/sinh y)+2D(y coth y−1) under the integral against exp(−τx)dτ/τ³. Its quadratic coefficient (S+4D)/6 gives half the transverse log, as required by the Maxwell energy. The shear log in 8π² A per Q is −(S+3D)/30. Therefore **Σc=0 alone fixes the magnetic log to six times the magnitude of the shear log** in these conventions and with equal unit charge magnitudes. The totals are 75 and −25/2. Reversing a charge cannot help. Neutral fields or unequal charge magnitudes break the ratio, and vanishing charges remove the magnetic effect. These are coefficients in a free determinant model, with no claim that a symmetry protects the equality in an interacting theory.

## A necessary inequality below the cutoff

**Analytical reduction with certified pointwise algebra.** At squared timelike energy s the full free current density in z units is

    ρ(s) = Σ_{s≥4x} [S β³ + 2D β(3−β²)]/3,     β=√(1−4x/s).

Integrating W over v with x≤sw gives exactly this expression. The identity directly relates the heat weights to the cut and includes both spin contributions. Give the rival an arbitrary retained fraction 0≤f(s)≤1 of this density and an arbitrary nonnegative local Maxwell coefficient a. Require only a finite matched soft coefficient,

    z_R(Q)=a+∫ f(s)ρ(s) ds/(s+Q),       z_R(0)=z_H(0).

For T=4Λ², λ=Q/(T+Q) define

    B_T=∫₀ᵀ ρ(s) Q(T−s) ds / [(T+Q)s(s+Q)],
    L_T=(1−λ)z_H(0)−B_T.

Then z_R(Q)≥L_T. Indeed (1−λ)z_R(0)−z_R(Q) has local term −λa and its kernel changes sign at T. Filling all positive terms and omitting every negative one gives B_T. This relaxed bound needs no assumption of a sharp cutoff, no fixed number of poles and no fit of T. An enhanced current spectral weight, extra charged channels or local derivative terms could evade it.

**Certified panel.** Arb encloses the v integrals and evaluates B_T independently in β, with s=4x/(1−β²). At Λ=4,8,16,64,128 and k=1/4,1/2,1 all 15 values of L_T−z_H are positive. At Λ=128 and k=1/2 the difference is between 0.000169833458 and 0.000169833459. The largest excess divided by z_H(0) is below 0.001906. At no probe does the explicit alternative below differ by as much as 1% of z_H(0).

### Uniform version after the panel

**Exploratory analytical bound with [certified inequalities](uniform.log).** For all Λ≥4 and 0<Q≤1,

    z_R(Q)−z_H(Q) ≥ L_T−z_H(Q) > 13 Q/(4Λ²+Q).

To see this let D be the full subtracted drop ∫ρ Q ds/[s(s+Q)]. Interchanging the positive integrals gives D=Σ∫W log(1+Qw/x)dv. Write D_T for its part below T and C_T=∫₀ᵀρ ds/s. The excess equals

    [z_H(0)−z_H(Q)−D] + [D−D_T] − λ[z_H(0)−C_T].

The first bracket removes proper times 0 to h. Since 1−exp(−u)≤u it is at least −hQΣ∫Ww=−25hQ. The second is at least λρ(T) because each density increases and log(1+Q/T)≥λ. With aₓ=4x/T, β³≥1−3aₓ/2 and β(1+aₓ/2)≥1−aₓ give ρ(T)≥150−252h. Finally C_T=Σ∫W max(0,log(Tw/x))dv. The identity E₁(y)=−γ−log y+∫₀ʸ(1−exp(−u))du/u bounds it against the heat value. Using Σ∫W=150, Σ∫W log w=−300 and Σ∫Wx=216 gives z_H(0)−C_T≤150(2−γ−log 4)+216h. Adding yields a lower bound of

    λ [150(γ+log 4−1)−100−468h−25hQ] > 13λ.

This separates a regulator artifact at finite Λ from a universal logarithm. The margin vanishes at fixed Q as Λ tends to infinity.

## A stronger class tested at high frequency

**Certified finite counterexample under a propagator assumption.** Suppose the actual transverse Euclidean photon D(Q)=1/[Q(z(Q)+a)] is a nonnegative constant plus a Stieltjes integral of positive weights over 1/(s+Q), including a possible massless pole. Then its reciprocal must be concave. For spacing b and center Q the required inequality is 2 D₋D₊−D₀(D₋+D₊)≥0. For each pair of denominators x=Q+s, y=Q+t the sum over both orders has numerator 2b²(x−y)² over xy(x²−b²)(y²−b²). Cross terms with a constant in D are proportional to 2b²/[x(x²−b²)]. The signs hold at Q>b>0 and integration preserves them. The Maxwell shift a in the inverse is affine in Q and drops out.

Let F(r)=r z(rΛ²). At r=32,64,96 the heat second difference F(32)+F(96)−2F(64) is **positive at all five cutoffs**, about +4.24456 at 128. Thus no Maxwell shift repairs this all-scale photon test. It samples well beyond the cutoff, so it makes no exclusion of a low-energy effective theory. It does not assume the free-cut cap used above.

## A rival with the same soft response

**Constructive analytical alternative, certified probes.** Put Y=x exp(E₁(hx))>x separately for each species and replace E₁(h(x+Qw)) in the integral by log((Y+Qw)/(x+Qw)). This preserves every species’ z(0). The replacement is ∫ from x/w to Y/w of ds/(s+Q), hence gives a positive cut bounded by the original free one. It obeys both necessary tests above. At Λ=128 its second difference is about −50.8072. For a discrete positive cut, Qz is increasing between negative poles with simple interlacing zeros and positive derivative there, so its reciprocal has positive residues and a nonnegative constant at infinity. The cut version can be approximated by such discrete spectra. This construction addresses the quadratic response alone.

Extending the subtraction to the full heavy determinants adds opposite multiplicities at squared masses Y. Their sum of c still vanishes, but ΣcY<0, ΣcY²>0 and ΣcY² log Y>0 at every sampled cutoff. Thus the combined finite-cutoff spectrum fails the prior flat moment conditions for removing an additional proper-time regulator. Those inequalities do not rule out simultaneous limits or a different regulator. An ordinary spectrum of extra positive fields with a shared microscopic gauge and gravity action remains to be constructed.

## Scope of verification

Run `bash replay.sh` with the parent dependencies. Data after the integer labels are lower endpoint ticks of 10⁻¹² with one tick of width. The scores use 148-bit Arb integration with positive-real branch guards. The exact formulas are checked before quadrature. [Lean](lean.log) checks cleared integer inequalities and identities, [Z3 and SymPy](guard.py) cover real polynomial bounds, cut integration and reciprocal concavity algebra. [Panel checks](post.py) use the outward ticks. Neither the continuum integral reductions nor the existence of a physical positive photon in the full theory are kernel proofs. No formal or numerical exceptions were discarded.
