# The corner test can pass while the spectrum must close elsewhere

**Certified within an analytical many-body reduction.** One intermediate coupling, Δ=16, puts the isolated mirror at energy 16 and gaps *all* excitations at each of the seven unwanted corners by more than 1.984 in units of aH. The strategy spends spatial locality. Even then it fails a stronger test. Continuously extending this family of independent momentum Hamiltonians forces a many-body level crossing between the origin and an unwanted corner. This conclusion uses a conserved occupation residue and an accidental large symmetry. It says nothing about the existence of a local chiral Spin(10) theory outside this class.

[Before scoring](plan.md) · [Lean](Cell.lean) · [Checks](algebra.py) · [Spectrum](spectrum.py) · [Integer enclosures](spectrum.log) · [Exploratory forecast](extension.md) · [Crossing](crossing.py)

## Same interaction, different degrees of freedom

Take the LAW-0203 spatial overlap symbol, with s the three sines, W=Σ(1−cos pᵢ)−1, R²=W²+|s|². The τ matrices act on the two chiral halves and σ on spin. At each of the 64 lattice momenta of a side-four torus use

    h = τ₃ σ·s/R + τ₁(1+W/R)
    Γ = τ₃(1−D) = (τ₁ σ·s−τ₃ W)/R
    P± = (1±Γ)/2.

Use flat, pure-gauge links only. Transport each spinor to a common root along links in the 16 representation before taking Fourier components. For Uᵢⱼ=Gᵢ Gⱼ† this multiplies the field by G_root Gᵢ†. Under a gauge transformation the transported data acquire only the rotation at the root. Pulling back the Fourier projections therefore gives covariant, link-dependent projections. This includes noncommuting local color rotations in a flat connection. It excludes nontrivial holonomy, field strength, dynamical gauge fields and the Gauss constraint. [Exact checks](algebra.log) cover the symbols and sample SU(3) rotations.

Write c,d for the positive and negative Γ modes at each p, each with 32 components from a spin doublet times a chiral 16. In a helicity block with signed x and z=W/R, x²+z²=1. Compression gives h₊₊=x, h₋₋=−x. The off-diagonal modulus is g=1+z by squaring h. Choose real frames on the axial interval with real off-diagonal hop, fixing the interaction phase in those frames. A common rephasing of c removes the hop sign. At the origin g=0 and at the seven other corners g=2. The Γ labels reverse relative to τ₃ there. Swapping c,d at those corners gives precisely the ordinary-label test with the same momentum interaction. Projection alone earns no advantage.

For every p add ΔJ on d, with J=2(P_even−|S⟩⟨S|)+P_odd and S=(empty+full)/√2. This singlet is invariant under SU(32), including the spin and Spin(10) rotations. It changes occupancy by 32. At zero momentum c is free and the isolated d ground is unique for Δ>0, with first excitation Δ. The input is the interaction from LAW-0203 acting independently in **momentum**, in place of its old position-space cells. Thus each vertex acts across the box. Translation invariance of the full/empty mixing requires 32p reciprocal for every p. The only even sides ≥4 allowing the literal rule are 4,8,16,32. A fundamental lattice metric and Hamiltonian time are supplied. Neither duration nor length is derived.

## Resolving the full 2⁶⁴-dimensional corner

**Analytical reduction, exact arithmetic certificate.** At each unwanted corner h is the sum of 32 identical two-level hops of amplitude 2, one between cᵢ and dᵢ for each label. Without the full/empty flip the local occupations nᵢ∈{0,1,2} are conserved. A configuration with k singly occupied labels spans a k-dimensional Boolean cube of 2ᵏ states. Each hop moves a mobile label between c and d. Ordering the CAR basis by pairs fixes the hopping signs uniformly. At mirror count m the diagonal is Δ for odd m or m∈{0,32} and 2Δ otherwise.

* Both empty and doubly occupied labels present imply no flip. Such cubes have k≤30.
* For any proper nonempty set of k labels occupied in c at d empty, the flip joins the all-c vertex to a configuration with those k labels doubled and 32−k mobile labels all in d. Thus two cubes are joined by a single edge of modulus Δ. A constant phase on one cube removes any CAR sign. There are binom(32,k) such pairs.
* The all-mobile cube connects at its two ends to the total vacuum and filled states. This is the central component, with total occupation zero modulo 32.

In the permutation-symmetric subspace of a cube the shell with j mobile mirror occupations connects to j+1 by 2√((k−j)(j+1)), by counting incident edges. Endpoints are symmetric, so all flips stay in this reduction. The linked matrices are tridiagonal with dimension 34 or 35. Orthogonal complements vanish on both endpoints. The hopping on a cube is 2ΣXᵢ with unique extreme eigenvalues ±2k in the symmetric sector for k>0. On every omitted space its norm is at most 60. Mirror parity anticommutes with hopping, so the remaining energies obey

    E ≥ (3Δ−√(Δ²+16·30²))/2.

Here the diagonal outside the endpoints is (3+parity)Δ/2. This bound also covers the unlinked cubes. [Verifier](spectrum.py) counts all dimensions and isolates the lowest energy of each linked pair and the two lowest central energies via sign changes of leading minors. The scale is 10³⁰ integer ticks per energy unit. Every reported ground state belongs to the central component. For Δ>0 its radial matrix has nonzero off-diagonals and simple eigenvalues by the three-term recurrence. At Δ=0 the unique filled negative band gives the free control.

| Δ | First corner gap, enclosing bounds | Lowest k=1 gap, enclosing bounds | Joint origin and corner test at .01 |
|---|---|---|---|
| 0 | 2 exactly | 2 exactly | Fail at origin |
| 1 | (1.99993,1.99994) | Same | Pass |
| 4 | (1.99899,1.99900) | Same | Pass |
| 16 | (1.98406,1.98407) | Same | Pass |
| 64 | (7.429,7.430) × 10⁻¹⁵ | (.002976,.002977) | Fail |
| 256 | (0,10⁻³⁰] | (4.446,4.447) × 10⁻⁵ | Fail |
| 1024 | (0,10⁻³⁰] | (6.930,6.931) × 10⁻⁷ | Fail |
| 4096 | (0,10⁻³⁰] | (1.082,1.083) × 10⁻⁸ | Fail |
| 2²⁶ | (0,10⁻³⁰] | (2.461,2.462) × 10⁻²¹ | Fail |

The k=1 multiplet transforms as a fundamental of SU(32). Start with cᵢ† applied to the vacuum and generate each radial state by invariant hopping and full/empty flips. This transports the fundamental through the entire tridiagonal chain. It includes colored states under the supplied subgroup. The central radial states are singlets by the same argument from the vacuum. The strong-coupling first excitation is a singlet. A small gap in the colored sector is a spectral statement, without a bound on its residue or a gauge-invariant particle interpretation.

Independent check and corrections. Direct Jordan–Wigner matrices at two labels verify exact level counts at ten energies for four strengths. This exposed a missing diagonal shift at the empty and full mirror vertices during development. At zero coupling the Sturm calculation initially mishandled reducible matrices at a zero pivot. It now splits on vanishing edges. Tiny splittings beyond the tick resolution retain only the upper bound and analytical simplicity argument. In the log the k=1 upper endpoint is its lower endpoint plus two ticks. Branch 32 denotes the central second level.

## A necessary failure away from the corners

**Exploratory analytical conclusion with certified inequalities.** On the axial interval 0<p≤π one has x=sin p for positive helicity and g=1−cos p. At small positive p first omit the off-diagonal hopping. The minimum has 16 negative c modes filled and the d singlet, in total occupation **16 modulo 32**. The d kinetic energy annihilates the singlet and lowers any orthogonal state by at most 16x. If 32x<Δ the gap is at least x. Restoring hopping costs at most 32g in operator norm. For 64g<x, valid sufficiently close to zero, the ground remains unique with the same occupancy residue.

At π the Hamiltonian commutes with simultaneous SU(32) on both sets. A unique ground vector must be a singlet since SU(32) has no nontrivial one-dimensional representations. Its center therefore requires occupancy **0 modulo 32**. For *every* Δ>0 with a unique corner ground, a continuous family with the same exact occupation residue symmetry must close its ground gap somewhere on this interval. A unique ground projection varies continuously while its discrete residue cannot. This is a many-body crossing. The argument does not guarantee a one-particle pole.

A [sharper finite check](crossing.log) at Δ=16 uses p=π/16, allowed at side 32. The unperturbed trial energy is −16x. Split a unit vector orthogonal to the trial by the d singlet projection and its complement, with norms u,v. The hop vanishes within the singlet block. Relative energy is at least

    x u² + (16−16x−32g) v² − 64g u v > .15 .

Arb and Z3 check the strict bound. By the variational principle the second eigenvalue is above the trial by .15 and the ground has nonzero trial overlap. Thus the two discrete endpoint residues differ already in a permitted box. A finite mesh can skip the crossing. Continuous interpolation is a test of the symbol under extension, with the separate translation defect described above. Coupling different momenta, reducing the accidental symmetry or changing the number violation can evade this argument.

## Equal-calibration rival and remaining gates

**Proved algebra and certified matrices.** An auxiliary level per d coupled by Δ produces the identical isolated d addition/removal poles ±Δ with weights 1/2. At a corner the three-level chain has a zero eigenvector (Δ,0,−2) in c,d,auxiliary order. Its c weight Δ²/(Δ²+4) exceeds .98 at Δ=16. The rival spends extra fields and matches only the isolated two-point function. The interacting corner gap distinguishes them. [Lean](Cell.lean) verifies integer identities for this vector and its weight bound, shell factors, the exchange and discrete sector-change implications. Continuous spectral analysis and the Fock-space reduction are analytical assumptions of the certificates.

**Certified retained controls.** [Exact enumeration](algebra.py) checks the 16 Spin(10) weights with no opposite pair, all linear and cubic Cartan traces and both prior hypercharge tests separately for one, three and four families. The mixed traces remain −72 each, excluding their simultaneous gauging on the tested labels. The previous color singlet/octet exchange −4/3,+1/6, 66/68 spin thresholds, slab, local strong bounds and photon controls remain in the earlier record. No new family selection, confinement, nuclear or global-anomaly result follows. Next test a translation-invariant momentum-exchanging interaction with only the intended gauge symmetry and verify the Gauss-constrained spectrum under nontrivial flux.

Run `bash replay.sh` with the parent toolchain.
