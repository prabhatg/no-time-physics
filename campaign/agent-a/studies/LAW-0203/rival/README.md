# Can the front, trace and deep pole identify the shallow pole?

**Certified counterexample within an enlarged effective model.** Two center-field theories can agree on the exact propagation front, the trace of the full squared frequencies, the entire rest action, the lab exchange at first order and the moving deep pole and strength. They disagree on the shallow gap by **1.17% at P=2** and **2.64% at P=3**. This exploratory rival has a preferred frame and three extra neutral fields. Testing a symmetric stress or independently bounding those fields is important. The initial proposed counterexample failed.

[Primary plan](plan.md) · [Basis change](extension.md) · [Second challenge](extra.md) · [Arb](test.py) · [Lean](Ceiling.lean) · [Z3](ward.py)

## Shared input

An internal mathematical reviewer received the previous projection, rest settings, acceptance rule and exchange. The [orbital generator](model.py) is copied from LAW-0202. The remainder is a separate calculation. Use zero pitch, 10 radial nodes, 26 directions, cutoff 2, constituent mass 1 and q=e²=1/8. Spatial dimension is three. The supplied independent charged threshold is √(4+P²). A background time and center coordinates define propagation. No detector is modeled.

In the center basis let H=D+V, X=H² and u=√H f from the old rest exchange and source. The squared-frequency operator at rest is

    M²=X−2uuᵀ/c,     c=2uᵀ(X−m²I)⁻¹u.

The two m values 1.50 and 1.99 are separate rest calibrations. Let d be the normalized (X−1.50²I)⁻¹u. Use d for both settings. The exact comparison baseline is M²+P²I. Carry all operators and sources to the lab through the same LAW-0202 Cayley matrix O(s), with s the exchange order parameter and physical s=1. Equivalently calculate in the center basis. The exact completion uses all powers of the rotation, unlike the previous truncated correction. Since O(0)=I, the additional s² terms below enter neither the common source nor first-order exchange. The identification of that exchange with the lab kernel uses the earlier on-shell identity. It is common to the two worlds. The trace condition is invariant under this rotation. Center locality refers to the unrotated field variables. A momentum-dependent field redefinition need not preserve locality of arbitrary lab probes.

## The ceiling theorem and a failed forecast

Take a real multiplet φ with standard time derivative and spatial kinetic matrix

    C=I+ξs²q²(vvᵀ−wwᵀ),     F(P)=M²+P²C.

Orthogonalize and normalize the ordered list (d,z,b) to obtain (d,v,w). All such vectors are fixed at physical charge. The perturbation is traceless and annihilates d. Thus the deep pole and its source strength are exactly preserved. At the tested momenta the pole also remains lowest. In the [primary test](test.csv), z=u, b=D²u and ξ=±1/8. **Failed prediction.** Every gap remains within 1%.

[Exploratory retest](soft.csv) uses the near-edge susceptibility z=(X−(4−q²)I)⁻¹u and b=u. It uses no shallow calibration in constructing C, though its choice followed the observed primary failure. Both v and w overlap u. At ξ=1/128 the front speed √(1+|ξ|q²) is about 1.00006104. The shallow gap scores at P=2,3 are .994027 and .986607. At ξ=1/8 the P=2 score is .907931.

**Proved finite algebra.** With canonically normalized time derivatives and only this second spatial derivative, a sharp common upper characteristic speed gives I−C positive semidefinite. The exact trace fixes Tr(I−C)=0. Every nonnegative diagonal deficit is zero. Testing sums and differences of basis vectors then forces every off-diagonal element to vanish. Lean checks these implications for arbitrary finite lists of cleared integer entries. The same argument over the reals is analytical. The ceiling therefore kills the entire traceless kinetic alternative in this class. A finite tolerance does less.

## A derivative mixing that passes the ceiling

**Certified exploratory test.** Add the same neutral triplet Aᵢ of squared mass 5 and unit speed in both worlds. These are three real Klein–Gordon fields transforming as a vector under spatial rotations. Add β Aᵢ ∂ᵢ(vᵀφ) with β=0 or s²q² in constituent units, using the near-edge v. Only the longitudinal field couples. Rephase that Fourier amplitude to write the squared-frequency matrix as

    F(P)=P²I + diag(M²,5) + P J,
    J = β [[0,v],[vᵀ,0]].

Two untouched transverse members are implicit. Tr J=0. The full trace, including all fields, is exactly the same. The visible Schur complement at a fixed energy need not have that trace. The interaction is lower derivative. The principal wave operator of every field remains the unit-speed d'Alembertian. For every normalized state the squared frequency is at least 9/4+P²−|P|/64>2. At a differentiable branch the radial group speed also obeys |E′|<1 because

    E²−(P+⟨J⟩/2)² = ⟨diag(M²,5)⟩−⟨J⟩²/4 > 0.

At the deep calibration (d,0) is unchanged. At the shallow one the extra field contributes a pole term β²P²vvᵀ/(λ−5−P²) to the effective squared mass at λ=E². The observable shift starts at s⁴. The enlarged eigenvector automatically includes the positive normalization correction from differentiating the inverse kernel. The mechanism leaves room for failure even after matching second order.

| P | Shallow deficit score | Shallow strength / rest |
|---:|---:|---:|
|1|1.002919|.998497|
|2|1.011698|.993982|
|3|1.026422|.986436|

The [enlarged calculation](hidden.csv) uses the same colorless, neutral effective sector in both cases. No extra charged field or change in the electric force is required. Testing the shallow pole distinguishes this pair of models. This result challenges sufficiency of common kinematic tests. It does not imply that a microscopic gauged theory produces a neutral triplet. The added derivative coupling uses a rest frame, whose stress would also have to be included in a dynamical gravitational theory.

## Current and stress checks

**Certified polynomial identities.** For the center equations write the inverse kernel D(p)=pGp+ℓ·p−M², with covariant momenta and G=diag(I,−C,−C,−C). The first-derivative coefficient can be imaginary and antisymmetric in internal components. The Z3 identities apply separately by linearity. With r outgoing and k=r−p, an auxiliary probe of the complexified equations has vertex G(r+p)+ℓ and contact 2G. A translation vertex is

    T^μ_ν=(Gr)^μ p_ν+(Gp)^μ r_ν−δ^μ_ν(rGp−M²)
          +[ℓ^μ(r+p)_ν−δ^μ_ν ℓ·(r+p)]/2.

Contraction gives D(r)p_ν−D(p)r_ν. The kinetic vertex is symmetric after raising the second index for all momenta only for C=I. The triplet term also singles out space. Translation conservation alone admits such terms. Electric neutrality makes the physical photon Ward test on the new fields trivial. The auxiliary probe check is distinct from deriving the microscopic electromagnetic vertices.

Even with C=I and ℓ=0, add the symmetric conserved curvature improvement α(k^μ k_ν−δ^μ_ν k²) times the identity. Flat spectra, translation divergence and zero-transfer normalization are unchanged. For elastic Breit transfer of spatial magnitude one, the minimal scalar T⁰₀=2m² changes by α. The allowed example α=1/8 changes both readings by over 1%. This is a finite-transfer contact ambiguity, with no change in a long-distance Newton coefficient.

A separate external-field control adds −s²q²λ φᵀφ Fμν F^μν/4 in constituent units. The resulting two-photon vertex is transverse in both legs. Flat and linear responses at zero classical field agree. At λ=1/8, s=1 and uniform magnetic B=1 the rest squared mass shifts by 1/512, raising the shallow mass by 4.9–5% of its zero-field deficit. This test holds the external field fixed. Photon loops, charged threshold changes in the field and backreaction are outside the control.

## Verification

Run bash replay.sh with the parent environment. The [interval solver](test.py) uses 180-bit Arb. Floating proposals are checked by positive diagonal dominance after interval congruence. Positive Y,H>I and ‖Y²−H‖F<10⁻³⁴ bound each square-root error by 10⁻³⁴ using the Sylvester inverse on the positive spectra. An initial absolute-power residual test became indeterminate on intervals containing zero. Products of the entries give the checked residual. The secular function 2uᵀ(Xmoving−λI)⁻¹u is strictly increasing below its first spectral denominator. Positive definiteness and strict crossing around the proposed root certify the lowest eigenvalue and give its normalized eigenvector. The strength ratio uses |uᵀψ|². CSV endpoints are integers in 10⁻⁸ units. The unit column is 8ξ, 512ξ or β/q² for the primary, near-edge and triplet panels respectively. Stored hashes freeze each plan locally. The continuum PDE interpretation and physical applicability are analytical assumptions.
