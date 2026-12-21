# Theorem ledger · LAW-0397

## What the state tells us

For a prescribed operator span the vacuum determines exactly a projective ray if the centered action has a single real null direction containing a ground-state parent, after identities and dependencies are removed. The sign then follows from ground ordering. For a unique gapped ground state in finite volume any additional null direction gives a local interval of equally valid parent couplings. Degenerate ground spaces require a positivity check. See [proofs, scan and dimer counterexample](rings.md). A nonintegrable label is neither a rank measurement nor a guarantee. At the dimer point even Hamiltonians that do not commute can have the same ground space. This qualifies the suggestion in [review #839](https://github.com/prabhatg/no-time-physics/pull/839).

## Free sea and polynomial kernel

**Finite statement.** Use a pure, number-conserving Gaussian state, one complex orbital per cell, periodic translations and number-conserving quadratic hoppings. In Fourier space the translation characters z_i are distinct. Translation invariance gives (z_i−z_j)A_ij=0 for both the one-body density C and each hopping A. Purity gives C²=C. Wick contraction of two diagonal charges with mode weights a,b gives the covariance

    Σ_ij a_i b_j (δ_ij C_ii − C_ij C_ji).

Every term vanishes. In occupation language the sea is a single bit string, so every hopping has zero variance. Equal-time modular data on all regions are determined by this same sea. Valid ground-state competitors must separately preserve the dispersion signs relative to the Fermi level. At half occupation in a mixed Gaussian state a single number operator instead has variance 1/4. A pure two-orbital state occupying one band can be excited by a translation-invariant band flip. These qualifications matter.

Restrict the polynomial count to real reflection-symmetric hopping with t=cos k. The odd part changes sign under k→π−k. Real cosines up to range r span polynomials by the Chebyshev triangular change of basis. A polynomial description counts operator directions without aliasing for r<N/2, also at the Nyquist cosine with a single real coefficient. Beyond that use the formal polynomial count or quotient by aliasing. Set d=⌊(r+1)/2⌋, u=sin(π/N)>0. A difference preserving velocity and the first symmetric transition obeys p′(0)=p(u)=0. Degree at most three then forces p=0. For d≥3 use coordinates

    p(t)=a t + b t³ + t³(t²−u²) [ c + Σ_{i=0}^{d−4} q_i t^(2i+2) ].

This is a monic triangular basis of odd powers, with an empty sum allowed. The first two constraints set a=b=0. All occupied t on the 4m+2 ring are ≥u and at least one is larger for N≥6. Thus the occupied sum of the c column is strictly positive, fixing c uniquely. Exactly **max(0,d−3)** parameters remain. Arbitrarily small perturbations in each direction preserve the finite sea. For N=34 the first odd rival is range seven with c₇=.857757112 in t³(t²−u²)(t²−c₇). The earlier range-nine example had two free directions. [Exact rational arithmetic](probes.py) works modulo Φ₃₄ over ℚ and checks the nonzero pivot, zero occupied sum and the constructed seventh-order solution.

For any even E, E(−t)−E(t)=0. To preserve the Fermi origin, velocity and occupied sum as well, take E(t)=t⁴−3t²/4=(cos 2k+cos 4k)/8. The positive half-sea has zero sum of both harmonics by the roots-of-unity sum and opposite-point pairing. With no constant term, a pure t² correction cannot do this. The bound |E/t|≤3/4 ensures that −2t+λE keeps the sea for |λ|<8/3. If constants or an unconstrained chemical potential are admitted, minimal-range claims change.

**Formal scope.** [Work.lean](Work.lean) checks diagonalization from simple translation characters, the zero covariance for arbitrary hopping weights given the Gaussian contraction formula and projector diagonal, even cancellation, slope, pivot, unique tail extension, low-degree vanishing, rank via a linear equivalence on the stated homogeneous constraint submodule and natural-number count. The Fourier transform, Wick rule, triangular basis interpretation and spectrum ordering are analytic inputs. Continuity and energy offsets have finite arithmetic checks. The spin diagonalization and continuum interpretation are outside the Lean proof. [Axioms](Work.log) and [Z3 checks](probes.log).

## Does a measured current pick a density?

Use J₂=.2, N=20 and a site-centered decomposition

    h_j = (D_{j−1,j}+D_{j,j+1})/2 + .2 D_{j−1,j+1},
    d h_j/dt = I_{j−1}−I_j,       ℏ=1.

Currents are oriented across cuts. One may form them by summing i[h_i,h_k] over local pairs crossing each cut with consistent orientation. For h′_j=h_j+A_j−A_{j−1}, take I′_j=I_j−dA_j/dt. This preserves continuity and H. Hence a continuity identity alone has no power to specify the splitting.

**Two entire current channels still fail.** Smooth both h and I by weights (1/8,3/4,1/8) at offsets (−2,0,2). The density support is seven sites. This finite difference is a divergence and preserves reflection symmetry. The Fourier multiplier 3/4+cos(2q)/4 is one at 0 and π, one half at π/2. Thus all preparations and all times give identical uniform and staggered readings and identical intrinsic vacuum modular flows. Z3 over exact rationals checks the weights and excludes another nontrivial symmetric three-tap filter passing the third channel. A local density is observable here only through an independently specified coupling to a spatially modulated source.

**Concrete third channel.** In the one-flipped-spin sector D_ab=I/4−(|a⟩−|b⟩)(⟨a|−⟨b|)/2. For normalized plane waves and h_q=Σ e^{iqj}h_j, ⟨π|h_{π/2}|π/2⟩=−1. The range-two transfer vanishes. The energy difference is −1+2J₂=−.6. From i[H,h_q]=(e^{iq}−1)I_q, current magnitudes are .424264 and .212132. Density amplitudes are 1 and .5, so resonant transition intensity changes fourfold. This drive requires a prepared high-energy magnon sector. Neither current is inferred from the ion vacuum.

**Full current information suffices in a stated class.** Suppose H is calibrated, the current divergence is known as an operator at every site through a spanning set of preparations, and candidate densities are translation covariant with common support inside s consecutive sites, s≤N−4. Their difference D_j obeys [H,D_j]=0. Let r be the rightmost site on which it acts nontrivially. Only the range-two exchange from r can produce a Pauli at r+2 in that commutator. The four-site exterior gap prevents wraparound. Tracing against each Pauli there gives [Sᵅ_r,D_j]=0 for α=x,y,z. Thus D_j acts trivially at r. Strip one endpoint at a time to obtain a scalar. Translation and fixed total H remove it. The same proof uses radius one for J₂=0. Measuring a stationary expectation at every cut gives far less information. A uniform circulating current cancels from the operator divergence.

**An even stronger premise.** If one imposes an exact nonzero weighted sum K_A=Σ w_j h_j+scalar with a known finite window, no boundary counterterms, and no wrapping of its union of supports, subtract the two representations. In a Pauli expansion of the difference the earliest occupied site of the earliest nonzero translate cannot be canceled by later terms. Thus this extra operator dictionary would itself fix the splitting. The finite Gibbs fits in [rings.md](rings.md) show why assuming this equality would be hazardous.
