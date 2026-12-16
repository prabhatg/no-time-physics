# A finite fourth-step test and an arithmetic cross-check

[Forecast](plan.md) · [Extension](extension.md) · [Lean](Gate.lean) · [Checks](verify.py) · [Certificates](verify.log) · [Replay](replay.sh)

**Decision.** Even unrestricted memory cannot recover the four-step joint response at fixed absolute transfer budget on the [global scale mixture](../../LAW-0218/mixture.md). A single finite mask at H=256 already needs normalized amplitude second moment above 33.59 to preserve 90% of the continuum gate. This assumes a precise external measurement of intervals. The bound allows arbitrary thinning outcomes and signed or complex paths on the same five actual sites.

## Continuum target

**Analytical with proved integrals.** At a typical retained site use four forward null steps with kernel L=δ₊(σ)/(2π) in flat 3+1 dimensions. Include all launches and sum over endpoints X with laboratory depth ≤1. Write D=X², B=σ₁₃, S=σ₀₃, U=σ₁₄ and

    x=S/D,   y=U/D,   z=B/D,   v=z/(xy).

In the rest frame of timelike X, outer depths E,F and relative spatial cosine c give U=D−2√D E, S=D−2√D F and B=D−2√D(E+F)+2EF(1−c). The remaining two-step kernel is 1/(8π) on the timelike interior. The two outer measures, after overall rotations, supply EF dE dF dc/2. Transform c to B and E,F to U,S. This gives dB dS dU/(128πD) with 0<x,y<1 and max(0,x+y−1)<z<xy. Conversely these inequalities give positive depths and an allowed cosine with future middle sum. Boundary cases have zero continuum weight.

[Gate.angular, width and total](Gate.lean) check the reduced angle identity and normalization. The conditional density is 12 dx dy dz and L⁴ under convolution has interior density D²/(1536π). Integrating over the laboratory time budget gives 1/40320 by [exact polynomial integration](verify.py). At fixed x,y substitute z=vxy. Enlarge the x,y domain to the unit square. Gate.volume proves any interval of width d in v has mass ≤3d since the Jacobian is xy. This holds at every timelike X so also over the entire budget.

## The gate

Measure v within absolute error ε=1/(32H²), H an integer ≥4. Reject undefined ratios and reject values within ε of any reduced fraction between zero and one inclusive with denominator ≤H. This test includes collinear degeneracies in the veto. For the continuum only points within 2ε of these fractions can be lost. The number C of centers is 1+Σ_{d≤H} φ(d)≤H(H+3)/2. Thus the accepted fraction is at least

    m=1−12 ε C ≥ 43/64.

[Gate.guard, veto and loss](Gate.lean) verify margins and the uniform bound. The exact sieve strengthens m. Errors are bounded adversarially on the ratio itself. A fixed coordinate accuracy alone need not achieve this near a zero denominator. For a finite coordinate implementation one can further veto poor conditioning. For example x or y below .01 costs at most .0012 by integrating 12xy on the omitted strips. Also omit D<.01. Its mass is at most .0035 by bounding D² by .0001 and using the full cone volume π/3. Deduct these losses from m if used. The numerical table uses the ratio error assumption without extra cuts.

**Analytical obstruction with Lean scale step.** For the hard chart at dilation r each positive squared chord has nᵢⱼ=bᵢ bⱼ σᵢⱼ/(2r²) integral, 1≤bᵢ≤2. Thus v=n₁₃ n₀₄/(n₀₃ n₁₄). Every accepted path needs n₀₃ n₁₄>H. Both factors are ≤2/r². [Gate.scale](Gate.lean) gives Hr⁴<4. This does not require unit turns or saturation. Under the frozen LAW-0218 Palm scale law p(r)=r^(5/2)/(2/7+1/9) below one, the availability probability is at most

    P=(18/25)(4/H)^(7/8).

Let V be the total absolute transfer over the whole window divided by 1/40320. To have mean accepted amplitude of magnitude ≥.9m in those units, the [integral cost inequality](../../LAW-0218/Noise.lean) and the bound on availability require

    E[V²] ≥ (.9m)²/P,     ess sup V ≥ .9m/P.

These are separate necessary bounds on absolute signal power and peak gain. No identification with deposited energy or the variance after phase cancellation is assumed. For the signed fourth term of the [stress expansion](../../LAW-0218/response.md) multiply both the signal and the reference amplitude by M₅ in magnitude. It must be experimentally isolated from other terms.

| H | Maximum ratio error | Minimum fraction m, rounded down | Required second moment, rounded down | Required peak, rounded down |
|---:|---:|---:|---:|---:|
| 4 | 1/512 | .8359 | .786 | 1.04 |
| 64 | 1/131072 | .8845 | 9.95 | 12.50 |
| 256 | 1/2097152 | .8858 | 33.59 | 42.13 |
| 65536 | 1/137438953472 | .8860 | 4301.80 | 5394.70 |

**Certified.** [Arb and Z3](verify.log) verify the requested sequence and the final exclusion at power 10. The finest cut has over a billion veto centers. The gate is mathematically finite and does not imply a practical detector. Unmeasured outcomes count as silence. The continuum efficiency must be independently established. A physical clock and ruler for the gate, site access, stable coherent readout and the absence of false hits are inputs.

**Positive and negative controls.** [Exact Gram witnesses](verify.py) realize two rational paths at H=4. Their inverse ratios 2/3 and 4/9 respectively fail and pass. In the (2,4) ambient metric the first four lifts contain a nondegenerate (2,2) span. The fifth adds a negative direction. For height vector b the norm bᵀG⁻¹b of the projecting covector is positive. Add an orthogonal negative component to make it null, then move that covector to the chart height by a real isometry. Consecutive sites are distinct null neighbors with positive two-step chords, hence all arrows have one common orientation. Reverse time if necessary. Integer orientation reflections allow the connected lattice law. At r=1/4 the endpoints have D=32/81. A rest frame and an open neighborhood satisfy the time and height limits. The rational values persist there. Unrestricted memory can fit the **ungated integral** by selecting a passing configuration and weighting by the reciprocal of its occurrence probability. That uses a known ensemble probability and permits arbitrarily high gain. The finite mask excludes any fixed such strategy as H grows. An off-site continuum cloud can meet the target while abandoning local finiteness.

## Independent audit of the third step

**Analytical.** In the [previous triple construction](../../LAW-0218/variance/README.md) count transverse residues u,v mod 2k with u²+v²≡k² mod 2k. Let T(k) count all and N(k) count those with gcd(k,u,v,(u²+v²−k²)/(2k))=1. Removing common divisors gives T(k)=Σ_{d|k} N(d). Under the shear action, shifts by 2k in either coordinate preserve the residue constraints. Averaging the fundamental square counts N(k)/(4k²) per area. The continuous null constraint at fixed k gives 1/(2k) per area by integration over the longitudinal coordinate. Consequently ρ(k)=N(k)/(2k) as previously used. This accepts the earlier invariant disintegration. It checks the arithmetic and Jacobian factor independently.

By Chinese remaindering T(k)/2 is multiplicative. At prime powers p^a its values are

- 2^a at p=2. For odd k there are two allowed parity pairs. For even k the norm is divisible by 2^(a+1), so the Gaussian integer is divisible by (1+i)^(a+1), a sublattice of index 2^(a+1).
- p^(2 floor(a/2)) if p≡3 mod 4. Both entries must be divisible by p^ceil(a/2) since −1 is a nonsquare.
- (a+1)p^a−a p^(a−1) if p≡1 mod 4. A square root of −1 lifts successively since the derivative is invertible. Factor the norm via this root and count pairs with product zero modulo p^a by the valuation of the first factor.

Subtract the preceding prime power value and divide by p^a for ρ(p^a). [Exact enumeration](verify.log) agrees through 160. The Euler factors give for s>1

    Σ ρ(k) k^(−s) = ζ(s)L(s,χ₄) / [ζ(s+1)L(s+1,χ₄)].

The numerator has coefficients Σ_{d|n}χ₄(d), equal to the number of Gaussian integers of norm n divided by four by unique factorization (the same [two-square identity](../../LAW-0218/orbit/README.md) used previously). Unit squares bounding the disk give partial sums πX/4+O(√X). Convolution with the reciprocal denominator preserves an O(√X) error since its absolute coefficient series converges at s=1/2, also bounding the omitted main tail. Therefore

    Σ_{k≤X} ρ(k) = X π/[4 ζ(2) Catalan] + O(√X).

This supplies the needed linear growth on a fixed relative band independently of the earlier coprime-pair bound.

**Why the slope equals the primitive null coefficient.** The [chamber](../../LAW-0215/variance/chamber.md) is one of 48 sectors of the ideal regular octahedron in Klein coordinates u_space/u⁰, with vertices at the six signed axes. Switch to the upper half-space by (x,y,h)=(u₁,u₂,1)/(u⁰−u₃). Direct differentiation gives volume dx dy dh/h³, with vertices infinity, zero and the four planar signed axes. The positive quadrant lies above the triangle x,y≥0, x+y≤1 and above the hemisphere h²=x+y−x²−y². Integrate height and sum four quadrants, then substitute (x,y)=(st,s(1−t)). The full volume is

    2 ∫₀¹ −log(2t(1−t))/(t²+(1−t)²) dt
      = 4 ∫₀^{π/4} [log 2 + 2 log cos θ − log cos(2θ)] dθ
      = 4 Catalan.

The trigonometric form follows by 2t−1=tan θ and symmetry. The final equality uses the double-angle formula. In detail, the quarter integrals of log cos and log sin have sum −(π/2)log 2 and difference Catalan by integrating −log u/(1+u²) on [0,1] with u=tan θ and geometric expansion. Thus V=Catalan/12 and C₀=1/(8πV) equals the slope .521269392989. This confirms the corrected arithmetic scale without introducing a physical unit.

All eight Lean theorems use Mathlib 4.19.0. Disintegration, angular reductions, arithmetic asymptotics and volume calculations remain analytical. The tests use background geometry and permit a fundamental metric with identical records. No empirical shots were performed.
