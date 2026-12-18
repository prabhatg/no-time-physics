# Which particle does the unitary step describe?

**Independent mathematical challenge.** The walk has a positive-norm massive branch. There are eight light centers and eight phase-π partners in the full cubic zone as the mass goes to zero. A low-energy projection onto one center loses states that a vacuum calculation needs.

[Protocol](design.md) · [Lean](Walk.lean) · [Axioms](Walk.log) · [Arb, Z3 and explicit matrices](check.py) · [Raw output](check.log)

## Norm and support

Use the [parent step](../plan.md). The Weyl block and its adjoint coupled by a coin follow the Dirac automaton construction of [D'Ariano and Perinotti](https://arxiv.org/abs/1306.1934). Here the convention is all cubic sites, period and spacing ℓ, three sequential shifts per period and σx,σy,σz Pauli matrices. A directional shift has Fourier symbol exp(−ikⱼσⱼ) and position action given by the two orthogonal projectors (1±σⱼ)/2 multiplying the two opposite nearest neighbors. Hence it is unitary by summation of orthogonal squared norms and bijective translation. The inverse interchanges translations. The ordered product W=Sx Sy Sz only touches eight corners. Reversing the shifts and order gives W†.

The block step U couples W and W† with diagonal coefficient n=cos θ and off-diagonal −im, m=sin θ. The middle exponential in the parent factorization is a local unitary. Even position-dependent angles preserve norm, though then the two shift sequences need not cancel in the upper-right block. For the **uniform** free angle they cancel exactly. The only endpoints in one full step are the eight corners and the initial site. In t steps the spatial infinity radius is at most t sites. A corner is √3 sites away in the Euclidean metric. The causal graph permits faster signals than the emergent low-momentum speed one. The order is a supplied synchronous structure.

## Dispersion and spectral weights

Set cⱼ=cos kⱼ, sⱼ=sin kⱼ and kⱼ=ℓpⱼ. Matrix multiplication gives W=dI−i σ·v, with

    d = cₓcᵧc_z−sₓsᵧs_z
    v = (sₓcᵧc_z+cₓsᵧs_z, cₓsᵧc_z−sₓcᵧs_z, cₓcᵧs_z+sₓsᵧc_z).

Thus d²+|v|²=1. With τ acting on the two outer blocks, put

    D = n τz ⊗ (σ·v) + m τx ⊗ I,    U = nd I−iD,
    R² = n²|v|²+m² = 1−n²d²,     D†=D,    D²=R² I.

Consequently U†U=I and U²−2nd U+I=0. At 0<m<1 the dimensionless principal energy E=arccos(nd) lies in [θ,π−θ] and R=sin E>0. Define P±=(I±D/R)/2. The identities for D give complementary, orthogonal Hermitian projectors of rank two since tr D=0. The eigenvalues exp(∓iE) have weights ψ†P±ψ=‖P±ψ‖²≥0 for a probe ψ. Thus the positive principal logarithm branch, on its positive subspace, has a simple resolvent pole at E/ℓ with positive matrix residue P+. The other branch has negative principal quasienergy. A positive Fock excitation energy uses the additional filled-sea convention. At m=0 the projector formula excludes nodes R=0.

In particular 0≤m≤1 bounds the mixing parameter. Defining rest mass by the exact positive rest frequency gives Mℓ=arcsin m≤π/2. At the upper endpoint propagation ceases since n=0. The mass remains a supplied parameter. With m=sin(Mℓ), k=ℓp held small,

    E² = m²+|k|²+2 kₓkᵧk_z + O((|m|+|k|)⁴),
    D/ℓ → τz ⊗ (σ·p) + M τx ⊗ I .

At fixed p,M with nonzero energy the positive projector converges to the usual Dirac projector and E/ℓ→√(M²+|p|²). These limits are analytical. The dimensionful cube correction depends on orientation. The exercise establishes a particle branch and a continuum approximation. It supplies no positivity theorem for Lorentz-invariant interacting correlators at finite ℓ.

## Count every cone

At m=0, W=±I requires Sx Sy=±Sz†. Comparing coefficients requires sₓcᵧ=cₓsᵧ=0 and either every sⱼ or every cⱼ zero. At integer multiples of π the product cₓcᵧc_z fixes the sign. At odd multiples of π/2 the sign is −sₓsᵧs_z. In each family four have +1 and four have −1. Linearization around the first family gives, after removing the central sign, v≈δk. Around the second the y component reverses, since conjugation by the first quarter-turn flips σy. Each supports the local limiting cone. Phase-π partners require a different frequency origin, and are not additional ordinary near-zero excitations of the same principal sea.

The unrestricted cubic grid has four disconnected parity classes under free one-period corner displacements, labeled by x−y and y−z modulo two. Restricting to one class would quotient the reciprocal lattice, changing multiplicities. No such restriction was made. A box with side divisible by four samples every center. Other sizes may miss the quarter-turn points.

## Held-out directional test

The weight below uses a unit upper-block σz-up probe, giving (1+n v_z/R)/2. Velocities are radial derivatives of E at fixed m. These are Arb results rounded from [the full intervals](check.log).

| m | Magnitude | Direction | E | Radial speed | Positive weight |
|---:|---:|---|---:|---:|---:|
| .6 | 0 | rest | .64350111 | 0 | .5 |
| 0 | .1 | axis | .1 | 1 | .5 |
| 0 | .1 | positive diagonal | .10185185 | 1.03632445 | .79916110 |
| 0 | .1 | negative diagonal | .09800000 | .95923057 | .22309399 |
| .001 | .001 | positive diagonal | .00141435 | .70744659 | .70422224 |
| .001 | .001 | negative diagonal | .00141408 | .70676617 | .29597418 |

At magnitudes .1, .01 and .001 the massless energy gap divided by squared magnitude is between .38 and .39, approaching 2/(3√3). For m=|k|=.001 all three relative energy errors against √(m²+|k|²) are below .000097. The finite angle rest energy differs by 7.25% from the linearized value at m=.6. A separate photon action is needed before predicting any photon arrival effect.

Lean checks the Pauli product, normalization, squared matrix, Hermiticity, unitary inverse, polynomial and spectral numerator identities, locality of each shift and the three-axis support bound on integer sites. Identification of the Fourier symbol with the position rule, taking the periodic quotient, projector interpretation and continuum expansion are analytical. Three Z3 exclusions and two controls check algebraic cone, weight and gap claims, a bad coin and the gapless case. Explicit complex matrices check the numerical eigenspaces and list the 16 node locations. Run bash replay.sh with the parent environment.
