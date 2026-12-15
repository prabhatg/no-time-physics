# A finite static force with divergent charged recoil

**Certified conditional obstruction.** The induced photon retains a positive contact at high Euclidean frequency. Under the LAW-0199 prescription for charge dressing, positive oscillator completions approaching that response drive the required mass counterterm past the stability limit. Even a formal mass subtraction leaves divergent charged dispersion. This applies on the wire and to a charged line in the same bulk band as the inducing matter. A pure low-frequency effective theory remains possible.

[Protocol](plan.md) · [Bulk extension](bulk.md) · [Lean](Spectral.lean) · [Arb and Z3](check.py) · [Bounds](check.log) · [Numerical reduction](poles.py) · [Results](levels.log)

This independent physical audit received the parent matter law, the rounded soft calibration β=.00235164 and the earlier [wire](../../LAW-0199/pair/README.md). I use all three spatial components of the polarization including their mixing. The pair calculation reuses the analytical projection and adapts the earlier numerical algorithm. The bounds use a different evaluator and need no pole positions. The time coordinate, pitch, volume, tags, vacuum, work reference and temporal regulator are supplied. A fundamental metric is allowed.

## The finite current matrix

Use L=W periodic cubes of side 2π, pitch a=2π/W and volume V. Omit the global photon mode. For angular index j write t=aj, k=2 sin(t/2)/a and

    w(j)=acosh[3(2+cosh a)/(2+cos t)−2]/a,     f(j)=w(j)²−1.

At spatial transfer q write x=√(1+Σ f(pᵢ)), y=x(p+q), s=x+y. Use midpoint links. Brackets are sums over p divided by V. The two-order matrix in temporal gauge at Euclidean frequency u is

    Jᵢ=[f(pᵢ+qᵢ)−f(pᵢ)]/kᵢ,   Uₚᵢ=Jᵢ√[s/(2xyV)],
    Cᵢ=⟨[f(pᵢ+qᵢ)−f(pᵢ)]/(x kᵢ²)⟩,
    B=diag(C)+βa²⟨1/x⟩ (|k|²I−kkᵀ),
    Π(u)=B−Uᵀ diag[1/(s²+u²)] U.

For qᵢ=0 use the physical derivative f′ and Cᵢ=⟨f′²/(4x³)⟩. This retains the parent's twist subtraction on that component, a finite periodic prescription. Since J·k=y²−x², translating the sum gives Π(0)k=0. The contraction in component i reduces to ⟨Jᵢ(1/x−1/y)/2⟩=Cᵢkᵢ. For kᵢ=0 the two contributions cancel by reflection. The static 2×2 principal block excluding a largest component is positive on **every nonzero q** at W=8,12,16 by Arb, using signed cubic permutations. Hence Π(0) has only the gradient null. The role of the static electric coupling follows from

    N(q)=⟨(x−y)²/(2xy s)⟩=kᵀ ∂Π/∂(u²)|₀ k > 0,
    D(u)=Π(u)⁻¹=B⁻¹+B⁻¹Uᵀ[diag(s²)−UB⁻¹Uᵀ+u²I]⁻¹UB⁻¹.

The middle oscillator matrix is positive semidefinite with one null by taking both Schur complements of the block matrix with diagonals B and diag(s²), off-diagonal U. The zero-mode coefficient is kkᵀ/N(q), by the derivative at zero. On conserved currents this supplies the instantaneous density interaction 1/N(q). The rest, Dreg, consists of B⁻¹ plus positive poles, including any longitudinal excitations. These are finite spectral deductions. The self-energy calculation assumes the Gauss term and positive poles can be used in the previous Hamiltonian projection. It does not derive every off-shell vertex from an exact interacting action.

Normalize per-mode strength to gλ with λ=N(1,0,0)/(8Vk₁²), k₁=2 sin(a/2)/a, g=1 or 2. This sets the external electric strength at the first transfer to g/8. The work at n links is gλΣ(1−cos(anq₁))/N(q). The contact and positive poles change no such work. Different pitches here compare different physical separations.

| W | Work 1, g=1 | Work 2, g=1 | Wire frequency | Wire lower bound on 2δ₀ | Bulk frequency | Bulk lower bound on 2δ₀ |
|---:|---:|---:|---:|---:|---:|---:|
|8|.033398216|.040101515|112|1.0224|44|1.0764|
|12|.056352443|.066962429|62|1.0159|29|1.0830|
|16|.082634196|.097440727|43|1.0022|25|1.1062|

**Certified** work rounded to 10⁻⁹ and lower bounds rounded down at g=1. Double both at g=2. The frequencies are tests at one Euclidean argument each, without a claim of optimality.

## A bound for any positive oscillator replacement

Replace Dreg by Σ ee†/(Ω²+u²) with Ω>0 at each q, retaining Gauss and the same bare vertices. This includes an arbitrary number of positive modes. Require its diagonals at the test frequency ν to reach at least .99 times those of B⁻¹, which is weaker than matching Dreg there to 1%. Finite equal-time variance must pay for the readings. The obstruction also holds for a sequence converging at every positive frequency since each box uses finitely many q.

At rest write Sᵢ=f(qᵢ)/kᵢ², with f″(0)/2 at zero component. Use axis 1 only on the wire, all axes in bulk. Let y be the recoiling energy in this band and M its maximum. For one oscillator define S(e)=Σ Sᵢ |eᵢ|². The current matrix element squared is

    |Σ eᵢ Sᵢ kᵢ|²/(4y) ≤ S(e) (y²−1)/(4y).

This is weighted Cauchy. The contribution to the charged shift δ₀ before mass calibration is the seagull S(e)/2 minus this current square times both denominators 1/(Ω+y−1)+1/(Ω+y+1), all multiplied by gλ/(2Ω). Hence the fraction of the seagull retained is at least

    1−(y²−1)(Ω+y)/[y((Ω+y)²−1)] = Ω[y(Ω+y)+1]/[y((Ω+y)²−1)] ≥ Ω/(Ω+M).

The bulk curvature square gives another nonnegative seagull and no linear vertex. The Gauss term is positive too. For ν>M,

    Ω²+ν²−2(Ω+M)(ν−M)=(Ω−ν+M)²+M² ≥ 0,
    2δ₀ ≥ .99 g (ν−M) λ Σ_q Σᵢ Sᵢ [B⁻¹]ᵢᵢ.

This proves the table under the prescribed reduction. The rest-fit rule requires bare mass squared 1−2δ₀. Its negativity already fails the bare stability gate along a flat charged direction. A direct contact has divergent equal-time variance. The obstruction concerns the Gaussian recoil expansion with this one subtraction. At such large corrections the perturbative model has lost control. No inference of a physical negative mass in the full theory follows.

**Even subtracting formally.** At the highest momentum in every active axis put Sᵢ*=[f(W/2+qᵢ)−f(W/2)]/kᵢ²<0 with the derivative limit. Assume all coupled scattering denominators stay positive, otherwise the radiation gate already fails. The current contributions then lower the energy. The curvature seagull cancels exactly after rest subtraction since its quadratic link term multiplies the local density with no momentum phase. If C* is the Gauss energy gλΣ_q(M²+y*²)/(4My* N(q)), y* the recoiling energy from that corner, the calibrated energy satisfies

    d* = M+δ*−δ₀/M ≤ M+C*+.99 g (ν−M) λ Σ_q Σᵢ (Sᵢ*−Sᵢ)[B⁻¹]ᵢᵢ/(2M).

At ν=1280 the **certified** upper bounds at g=1 for W=8,12,16 are −1.37, −1.18, −.60 on the wire and −2.78, −2.31, −1.24 in bulk, rounded upward. The initial bulk test at ν=1024 gave an inconclusive +1.38 bound for W=16. The extension to 1280 is exploratory. This is a momentum-dependent cost. Changing only the rest energy cannot remove it.

## Mobile pair and matched controls

**Numerical.** W=8 on the wire. Decompose all 34 inequivalent matrices with 512 matter pairs each. Include the positive spectrum and replace B⁻¹ by B⁻¹Λ²/(Λ²+u²), i.e. an extra oscillator at Λ. This positive regulator preserves static current exchange and all old poles. For controls drop the contact or keep just the lowest frequency carrying axial current at each q. Reflection zeros below 10⁻¹⁶ in squared weights are ignored, degeneracies grouped within 10⁻⁷. The inverse at u=.1,1,10 agrees with the direct matrix to relative 10⁻¹⁰. Keep the former two sheets, both orderings, stimulated antiparticle terms, static crossed sheet and the diagonal differences evaluated at the same calibrated charge energies. The poles are bracketed zeros of the smallest eigenvalue of the doubled matrix. No rigorous root isolation here.

| Spectrum | Bare mass² at g=1 | S₁ | S₂ | S₃ | S₂ at g=2 |
|---|---:|---:|---:|---:|---:|
| Lowest only | .9263 | 1.9800 | .8387 | 1.8824 | .8610 |
| All positive poles | .9160 | 1.9550 | .8113 | 1.6680 | .8299 |
| Plus Λ=16 | .8476 | 1.9301 | .7291 | 1.3840 | .7455 |
| Plus Λ=64 | .6200 | 1.9296 | .7294 | 1.3929 | .7474 |

The score divides the dressed gap by √(4+P²)−√(E₀²+P²). All rows miss 1% and κℓ<.83 throughout. At this length κℓ cannot exceed 2π. Odd P also forces unequal sharing. These tests discriminate completions at fixed work without resolving localized binding. At Λ=256,1024 the mass gate fails before solving at both strengths. A separate Arb bound gives 2δ₀≥g λ Σ S₁[B⁻¹]₁₁ Λ²/[2(Λ+M)]>1 already at Λ=256 on each wire.

[Bounds](check.log) list lower ticks of 10⁻¹⁰, so add one tick to obtain an upper endpoint. The slopes are the asymptotic coefficients of 2δ₀ and d* per Λ on the wire at g=1, then M. Bulk rows carry W, ν, M, the bound, C* and the 1024 ceiling. [Numerical rows](levels.log) use −1 for lowest and 0 for all positive poles without contact. Charge entries give cutoff, g, bare mass², d₁, d₄ and smallest coupled free denominator. Level entries give cutoff, g, P, threshold, energy, score and κℓ. Replay checks numerical agreement within 10⁻⁷. During verification a square straddling zero returned an undefined Arb power. Explicit multiplication resolves it. The first rest-factor identity omitted the last Ω in the numerator and Z3 rejected it. The corrected factor strengthens the bound. Lean proves the cleared identities in integer ticks, Z3 checks real inequalities and Arb certifies the finite sums. Spectral reduction remains analytical.

**Open.** Counterterms beyond the single subtraction, additional sea or neutral loops, a compact non-Gaussian treatment or an explicit temporal lattice can change this conclusion. The projection has no uniquely derived local stress tensor and the charged Ward identity beyond bare order remains open. To test a proposed repair measure the regular high-frequency diagonal and the single-charge dispersion at the corner at fixed work. Static source work and a soft pole alone cannot determine this cost.
