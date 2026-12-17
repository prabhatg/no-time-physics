# A count-variance test of Agent B's vacuum proposal

[Forecast](plan.md) · [Freeze](freeze.sha256) · [Lean](Fano.lean) · [Proof log](Fano.log) · [Arb, direct arithmetic and Z3](check.py) · [Results](check.log) · [Replay](replay.sh)

**Decision, analytical with proved steps and certified constants.** At every duration the ordinary count in a flat causal diamond satisfies **|F−1| < .242** for every independent height retention of the primitive chart with positive finite intensity. For each such fixed profile F tends to 1. Here F is variance divided by mean. For the hard, open and 64-octave examples the error is below **.00005605** at T ≥ 10⁶⁰ chart units. The leading positive null contribution cancels a negative arithmetic boundary term from the other pairs. Discarding either would change the conclusion.

Take [review #478 item 5](https://github.com/prabhatg/no-time-physics/pull/478) as a **supplied** comparison, with mean N=5.2×10²⁴³, target Λ=2.85×10⁻¹²² in Planck units. In Λ=α/√N this requires α≈2.05516423, hence F=4.2237 for the rms map α=√F. The direct map α=F needs F≈2.05516423. **Both miss** for these orders, even with arbitrary independent homogeneous thinning and independent Poisson bulk. The Hubble count, its conversion to Planck units, the identification of cosmic volume with a flat diamond, and either coupling to Λ are hypotheses. This is a test of two normalizations. No cosmological evolution equation follows.

## Geometry and arithmetic

**Analytical reduction, proved complex integral.** Count every retained site of one realization in an unselected open diamond of proper duration T. No Palm conditioning on either tip. Set V=π/24, the unit volume, and define

    J(x) = ∫_{D₁×D₁} δ((u−v)²−x) d⁴u d⁴v,
    M(s) = ∫₀¹ x^(s−1)[J(x)+J(−x)] dx = π²/[4s(s+2)²(s+3)²].

Here squares use signature (+−−−). The overlap vanishes for |x|>1 and J is continuous by radial integration as in [LAW-0220](../../LAW-0220/records/README.md). To derive M, initially take Re s>1. Write A(x)=sgn(x)|x|ˢ with A(0)=0. The spatial angle has measure 8π² d cos θ. Integrating it leaves 4π²/s times the integral of

    rr′ [A((t−t′)²−(r−r′)²) − A((t−t′)²−(r+r′)²)]

in dt dt′ dr dr′, with 0≤r≤min(t,1−t) and similarly for r′. Extend each radius to both signs and keep only the first A, halving the prefactor. In u=t−r, v=t+r and the primed coordinates, the domain becomes a unit four-cube. The result is π²/(8s) times the integral of

    (v−u)(v′−u′) A(u−u′) A(v−v′).

The same-coordinate products vanish by antisymmetry in the other variable. The mixed terms give twice the square of ∫u A(u−u′) du du′. On combining the two triangles by swapping u,u′ this is the integral of (u−u′)^(s+1) over 0<u′<u<1, equal to 1/[(s+2)(s+3)]. Lean proves this last complex double integral and the reduction to M after angular factoring. M(1)=V². Continuity gives 2J(0)=lim_{s→0+} s M(s)=π²/144 by the same formula extended to Re s>0.

**Analytical input.** Use the [LAW-0217 Palm law](../../LAW-0217/chart.md), [non-null sheets and intensity](../../LAW-0217/intensity.md). Write β=L(·,χ₄), G=β(2), C₀=3/(2πG), λ=16G/(π³ζ(4)). For independent height retention w(b) between zero and one put

    W(s)=∫₀^∞ b^(2+s) w(b) db,   Z=W(1),   ρ=λZ,   N=ρVT⁴.

First use bounded support away from zero. The non-null sheet weight at integer m≥1 has series

    P(s)=Σ Pₘ/mˢ=ζ(s)β(s+1)/[ζ(s+3)β(s+2)].

Indeed Pₘ is the convolution of μ(l)/l³, the constant sequence one and χ₄(q)φ(q)/q². Expand φ(q)/q=Σ_{d|q} μ(d)/d. The exact check starts independently from the four-square congruence with Minkowski signs and cross-multiplies the proposed series through m=64.

Using ordered factorial pairs, a sheet at x=±2m/(bcT²) contributes T⁶ J(x) with height weight λ b²c² w(b)w(c) Pₘ db dc. Mellin inversion on Re s=2 is absolutely integrable by M's decay and the Dirichlet series. The raw null pairs give C₀ ζ(2)/ζ(3) instead of Pₘ, at x=0 counted once. Restore the diagonal and subtract N² to obtain

    F−1 = T²/(VZ) [ C₀ ζ(2)/ζ(3) W(0)² J(0)
                    + ∫_(2) (T²/2)^s M(s)P(s)W(s)² ds/(2πi) − λ Z² V² T² ].

For the hard band and T≤1/√2, non-null pairs vanish. The exact expression simplifies to 1+cπT²/12−ρVT⁴ for F, with c=C₀(196/135)ζ(2)/ζ(3). Arb gives F(.5)≈1.05438427 and F(1/√2)≈1.08197240.

## Why the leading terms vanish

**Analytical contour shift.** Move the integral to Re s=−1. At s=1, Res P=2λ, canceling the squared mean. At s=0, P(0)=−π/(8Gζ(3)) by ζ(0)=−1/2 and β(1)=π/4. Multiplying by 2J(0) cancels the null term exactly (Lean algebra). No hypothesis on zeros inside the critical strip is needed.

For details, σ>1 gives ζ(σ)³|β(σ+it)|⁴|ζ(σ+2it)|≥1. Expand the logarithm in prime powers. For odd prime powers the coefficient uses 3+4χ cos θ+cos 2θ=2(1+χ cos θ)² (Lean), and even powers of the prime 2 give at least 2. This excludes zeros of β on Re=1 by taking σ↓1 at fixed t≠0, with β(1) explicit. At height R→∞ on the horizontal sides, |1/β(1+δ+iR)| is O((1+δ^(−3/4)) log(R)^(1/4)) for 0<δ≤3, integrable in δ. Uniformly on −1≤Re s≤2, ζ(s)=O(R²), β(s+1)=O(R log R), |1/ζ(s+3)|≤ζ(2), M=O(R⁻⁵). The zeta growth bounds follow by Euler–Maclaurin with four derivatives at truncation ⌈R⌉ for Hurwitz zeta at parameters 1,1/4,3/4, giving O(log R) for ζ at real part ≥1 in this range of shifted arguments. W is bounded across this strip. These bounds send the horizontal integrals to zero.

The reflection equations for ζ and the primitive odd character of conductor four give at s=−1+it

    |ζ(s)/ζ(s+3)|=cosh(πt/2)|Γ(2−it)|/(2π²),
    |β(s+1)/β(s+2)|=2|Γ(1−it/2)/Γ((1+it)/2)|/√π,
    |P(s)|=√(1+t²) (t/2)coth(πt/2)/π²,
    |M(s)P(s)|=t coth(πt/2)/[8(1+t²)(4+t²)].

Use continuous limits at zero. Lean verifies the squared modulus reduction given the third line. References for the analytical identities are NIST DLMF [ζ reflection](https://dlmf.nist.gov/25.4), [Dirichlet L](https://dlmf.nist.gov/25.15), [Γ relations](https://dlmf.nist.gov/5.5) and [Hurwitz summation](https://dlmf.nist.gov/25.11).

Thus

    F−1 = 2/(πVZ) Re ∫₀^∞ exp(it log(T²/2)) M(−1+it)P(−1+it)W(−1+it)² dt.

By [height rearrangement](../../LAW-0219/order.md), |W(−1+it)|²≤W(−1)²≤Z. For t>0, t coth(πt/2)≤t+2/π. Integration by partial fractions gives |F−1|≤(ln 4+1)/π²<.242. The result extends to every positive finite Z by truncating to [1/j,j] with common retention marks. Count and squared count converge monotonically, the uniform bound guarantees a finite second moment, and the shifted integral converges by domination. For any fixed such w the Riemann–Lebesgue lemma yields F→1. This extends the frozen profiles without assuming a rate for arbitrary w.

## Finite exposure

**Arb certificate conditional on the analytical formula.** Use the hard [1,2] and open (0,2] bands, and the 64-octave hard band extended by κ/b⁴ for 2<b≤H, κ=1/(65 ln 2), H=2⁶⁶. Their Z values are 15/4, 4 and 19/4. For these explicit profiles W continues to the wider strip by the integral itself. On s=−1−a+it, 0≤a≤1/8, |W|²/Z≤1. For b≥1 this follows from the previous rearrangement, and for the open band 2^(2−a)/(2−a)≤2. Also |W|²/Z≤7/t² by integrating the powers explicitly. The hard numerator has absolute value ≤5 before division by 2−a+it and the added term has numerator bounded by κ/2 before division by −2−a+it.

Deform only the segment |t|≤12 a further 1/8 to the left. The ζ denominator has real argument part ≥15/8. For β the 24,576 positive-half rectangles cover real parts [7/8,1] and imaginary parts [0,12]. For |z|≤13 there, bound |β′(z)| by summing log(k)/k^(7/8) over odd k≤64 and adding

    [1+13(log 64+1/σ)]/(σ 64^σ),    σ=7/8.

Indeed the character sums beyond 64 have modulus at most one and the derivative in x of log(x)x^(−z) is bounded by (1+13 log x)x^(−1−σ). Subtracting the derivative bound times the sum of the cell radii from the modulus at each midpoint leaves >.325 throughout. Reflect by conjugation.

Arb encloses |MP| over whole cells on the moved vertical and the horizontal connectors. The vertical costs a factor (T²/2)^(−1/8), the connectors at most 1. Integrate by upper rectangles, using both signs. The unchanged tail uses 7(t+2/π)/(8t⁶) before the factor 2/(πV), with Lean proving the integrable power estimate on every finite subinterval. At T≥10⁶⁰, the three bounds including all factors are <6.59×10⁻¹⁶, <2.560×10⁻⁶ and <5.349×10⁻⁵, respectively. The summed enclosure is below .00005605. At B's supplied N, T=(N/(ρV))^(1/4) exceeds 10⁶⁰ in all three cases, also for the [LAW-0220 hard hybrid](../../LAW-0220/hybrid/README.md) with added unit bulk rate. Hence both Λ prescriptions lie near 1.38675×10⁻¹²² with relative error below .00005605.

With further uniform independent retention u and independent Poisson superposition, F−1 is multiplied by u times the fraction of final intensity from the retained chart, at the same T. Z3 excludes α≥2 throughout the all-T bounds. Pure Poisson has F=1. A different bulk rate at fixed N changes T, leaving the all-T exclusion valid. The [correlated congruence marks](../../LAW-0220/marks/README.md) require their own pair law and are outside this calculation.

## Different preparations and tails

**Analytical, certified constants.** In the [LAW-0218 mixture](../../LAW-0218/mixture.md), scale r is shared globally and h=min(r,1). The conditional intensity is ν=ρ_hard h/r⁴ and the conditional Fano factor is 1+h(F_hard(T/r)−1). This tends to one for each fixed r. Across preparations write D=2/13+1/5 and B=2/7+1/9. The ordinary scale density gives Eν=ρ_hard B/D, Eν²=ρ_hard²(2+1/13)/D. Total variance yields

    F = E[ν F_cond]/Eν + N [D(2+1/13)/B²−1].

The first term differs from 1 by <.242. The coefficient of N is 3.66698035503… . Thus rms √(F/N)≈1.914936 and direct F/√N≈2.6443×10¹²² at the given N. This enormous excess represents a shared calibration across an entire draw. It does not vary between epochs of that draw.

The [cusp calculation](../../LAW-0217/cusp/README.md) gives infinite third count moment in each fixed nonempty diamond for the hard band. This persists for the larger profiles containing it, for positive constant independent thinning by conditional Jensen, and for independent nonnegative additions. A linear proxy (count−N)/N then has finite rms and divergent positive third moment. It cannot be exactly Gaussian. This permits a Gaussian limit in distribution and does not establish a process of heavy-tailed cosmological histories. An inverse square root of the **actual** count is bounded on occupied windows and undefined at zero. A deterministic rms has no such tail. Choosing either proxy, the sign and the coupling to gravity requires more physics.

**Emergence and removals.** The duration defining the diamond and the spatial cone with radius min(t,T−t) are separate background inputs. Counts estimate volume under an assumed intensity. Neither an absolute time nor an independent length is derived here. An underlying metric giving these records survives. Removing independent retention invalidates the product W² argument. Removing preparation mixing removes the term proportional to N. Removing Planck calibration or the Λ map leaves a count-variance theorem. No finite-noise requirement alone determines Λ.

**Verification scope.** Run `bash replay.sh` with Lean and Mathlib 4.19 on the inherited paths and Python with python-flint and z3-solver. Six Lean proofs cover the named steps. The geometry, inherited arithmetic pair laws, contour argument and interpretation are analytical outside Lean. No simulated draws or observed cosmic data enter the certificate.
