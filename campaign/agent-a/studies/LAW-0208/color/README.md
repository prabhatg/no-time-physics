# Colored twist compensation on a physical center orbit

**Analytical result with certified finite ingredients.** The color sector can furnish the missing −162 units of ground-state Berry flux per reduced line on enclosing spheres at weak nonzero gauge flux, under a stated complementary gap. At the original large flux the exact symmetry instead requires compensation in ninefold orbits. It does not force the same states to carry it. The numerical value −162 is a cubic trace and is not a prediction for a particle count.

[Plan](plan.md) · [Lean](Orbit.lean) · [Z3](bounds.log) · [Gauss check](orbit.py) · [Twist enumeration](curves.log) · [Finite energy, all histories and 873 heralds](records.md)

## Keep the physical Gauss constraint

Use the [LAW-0207 Hamiltonian](../../LAW-0207/color/README.md), side four, continuous time and units aH. The visible c and mirror d spinors each carry 16 labels. The Wilson symbol has diagonal blocks ±Σσᵢ sin pᵢ and mixing Σ(1−cos pᵢ) with gauge-covariant hops. Include 16J(d) and the positive onsite Spin(10) Casimir, or its odd-projector subtraction control. The previous accidental twist is broken. The [replayed checks](heritage.log) retain both anomaly assignments separately, the failed mixed traces, family counts, the 312 symmetry-changing entries and the isolated 109/4 versus 16 addition gap. The twists are in 6Y, a global probe, with charges q=(1,−4,2,−3,6,0) for Q,Uᶜ,Dᶜ,L,Eᶜ,Nᶜ. Insert exp(iqθᵢ/4) on every forward hop.

Hold the color links on a fixed gauge orbit at each α. Let ω=exp(2πi/3), C=diag(1,ω,ω²), S eⱼ=eⱼ₊₁, and Fᵢⱼ=ω⁻ⁱʲ/√3. Use

    U=diag(1,exp(iα),exp(−iα)),    V=F U F†,    U_z=I.

At α=2π/3 this is the original C,S background. For 0<α≤2π/3 the first two matrices have simple spectra and do not commute. The plaquette is nonidentity, though generally noncentral. The Gauss stabilizer is exactly Z₃ throughout this half-open interval. Gauge transformations fixing the connection are determined by their value at one point and must commute with every based loop. The length-four holonomies U⁴ and V⁴ alone force that value to be scalar when U⁴ has distinct eigenvalues, since the Fourier basis and its coordinate basis share no nonconstant diagonal operator. At π/4 and π/2 this shortcut fails.

**Certified exceptions.** [Rank calculation](orbit.log) adds the elementary plaquette and the two one-step translated plaquettes transported to the same base. The linear commutator matrix has rank eight modulo 97 with the primitive 24th root mapped to 4. This specialization is valid in the cyclotomic ring with 3 inverted. A nonzero minor there certifies a nonzero complex minor. Scalars are always in the kernel. Intersecting the scalar commutant with SU(3) gives the center. Equivariant matter wavefunctions on the orbit are therefore equivalent to center-neutral Fock vectors. No electric dynamics or orbit average is included.

At α=0 the stabilizer jumps to SU(3). We use zero only as an auxiliary matrix limit with the same center restriction. We do **not** claim that its entire Hilbert space is the physical flat-orbit space.

## A conditional answer at weak but nonzero flux

At the limiting matrix a visible spin doublet of charge q decouples for each momentum satisfying 2πk+qθ=0 modulo 8π on all three axes. The 6Y-neutral visible Nᶜ doublet at k=0 always decouples. In either fixed parity its even or odd occupations each give two copies of the remaining center-neutral Hamiltonian. As in LAW-0207 count flux per remaining ground line and double for the fixed-parity rank-two trace. We do not fix total hypercharge or occupation residue.

**Certified enumeration.** The nontrivial roots form the union of the fourth and sixth grids of a full turn, 272 points. At each point remove the active zero modes and neutral spectator before defining the complement. Active Fock dimensions below are the triality-zero dimensions before the spectator, if the complement has triality zero. Each active color triple filled once per color contributes zero net triality.

| Root count | Active spin doublets | Neutral active dimension | Singlet flux | Colored flux | Fixed-parity trace per sphere |
|---:|---:|---:|---:|---:|---:|
| 182 | 1 | 4 | +1 | 0 | +2 |
| 26 | 3 | 64 | −1 | 0 | −2 |
| 56 | 3 | 22 | 0 | −3 | −6 |
| 7 | 7 | 5,464 | +1 | 0 | +2 |
| 1 | 15 | 357,913,984 | −1 | +6 | +10 |

**Hypothesis.** At each limiting matrix the complement has a unique ground and gap at least .01 in the union of triality sectors accessible by combining with the active modes. At a root with colored modes all three sectors must be included. A gap in the neutral complement alone would not suffice. Uniqueness under the limiting SU(3) forces a singlet because SU(3) has no nontrivial one-dimensional representation. This gap is unverified. For example, removing the mirror interaction leaves d zero modes and defeats the hypothesis.

**Analytical transfer.** On a sphere of radius r=10⁻⁷ around a root, retain the displaced interacting complement and replace only the active c modes by q σ·δθ/4. In Fock norm the complement changes by ≤6912r from 64 momenta, four components per flavor and Σ|q|=36. The omitted sine and mixing errors cost at most 15(2·27/48+4·9/8)r²<90r². Filling the negative spin band once per active label already satisfies the center constraint. It is the unique minimum per reduced copy. Its gap is at least r/4 even before imposing triality. Switching from α=0 to α=10⁻¹³ costs at most 12288α in operator norm, from two changed directions, sine and cosine, twelve colored labels, four components and 64 lattice momenta. Thus along this whole deformation the gap on the sphere exceeds

    r/4 − 2(90r²+12288α) > r/5.

[Bounds](bounds.py) verify the inequalities. With curvature i Tr(P dP∧dP) the occupied negative Pauli line contributes sign(q) per sphere, as checked by differentiation. The complementary line extends through the ball. The trace on the enclosing surface consequently retains the limiting integer. The 56 Uᶜ-only roots contribute −168 and the origin contributes +6 colored. This cancels the +162 singlet sum. Nonzero total flux on an individual sphere forces a degeneracy inside it. Modes can move and mix inside, so the table does not identify the carriers individually at finite flux.

## What survives at full flux?

**Exact symmetry.** Since q is congruent to color triality modulo three, the shift θₓ→θₓ+2π/3 is implemented by the global color rotation S and onsite phases exp(−iπq x/2) acting on annihilators. Indeed S†CS=ωC. For y use C† and the analogous phase. The rotation commutator is central and acts trivially on physical states. Rephasing respects wraps and the Spin(10) interaction, as [checked](curves.py). The gluing leaves the neutral spectator unchanged. Thus the physical twist torus has a fundamental region one ninth the original volume. The z link has no analogous color conjugation.

Under the **original full-flux** LAW-0207 isolated-complement hypothesis at the 216 singlet roots, these roots form 24 orbits of nine. Their signed sum per reduced region is +18 per ground line. Stokes on that punctured region requires −18 more per line or −36 per fixed-parity trace, unless a complementary degeneracy invalidates the hypothesis. Isolated additional crossings repeat in ninefold orbits. This uses no weak-flux gap assumption. The weak spheres are not invariant along an arbitrary interpolation to full flux. A change in their integer requires a gap closing on their boundary somewhere along the interpolation.

A control explains the risk. At full flux the free colored Wilson block has |E|≥3/16 at every twist by the commutator inequality in [LAW-0205](../../LAW-0205/color/README.md), while uncolored mirrors compensate. Thus the cubic trace alone cannot identify the compensator. We do not have a full-flux interacting gap bound at Δ=16. The periodic seven-corner exclusion at strong coupling, prior 66/68 spin thresholds and inconclusive intermediate corner checks retain their original scopes. A discriminating next calculation would certify a triality-resolved complementary gap and follow a Uᶜ-only sphere to the first closing.

Lean proves finite parity, center and arithmetic implications. Z3 and exact matrices certify the listed constants and finite symmetry checks. The representation, homotopy and Berry arguments are analytical. The metric, frame, pitch, twists and time are supplied. A fundamental metric remains compatible. Run `bash replay.sh` in the parent environment.
