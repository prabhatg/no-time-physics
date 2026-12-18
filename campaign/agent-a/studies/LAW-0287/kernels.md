# Agent B #612 revisited with exact arithmetic

The [new review](https://github.com/prabhatg/no-time-physics/pull/612) arrived after the first protocol. B's cubic decomposition explains why the old elastic and hopping tests singled out the same two shear classes. B's numerical kernel counts can be certified. The implication for the Hamiltonian requires additional hypotheses.

## Polynomial certificate

Assume one real symmetric h in d Euclidean dimensions, a local translation-invariant quadratic action, parity, full signed permutations (B), optionally enhanced to F4, and the leading gauge action δhᵢⱼ=qᵢξⱼ+qⱼξᵢ. Count homogeneous degrees separately for this exact linear gauge transformation. Impose gauge invariance off shell, for arbitrary q,h,ξ. At two derivatives this also tests the leading Taylor coefficient if the mass vanishes and gauge corrections enter at higher order. At degree four, deformations of the gauge action can mix orders and are excluded.

[rank.py](rank.py) uses ordinary commutative polynomial coefficients, independently of B's numerical tensor implementation. Keep monomials hₐhᵦ q^α with a,b unordered symmetric index pairs. Eliminate odd index multiplicities by the sign subgroup, then identify simultaneous permutations. Each remaining orbit gets one coefficient. The derivative of the polynomial along δh must vanish coefficient by coefficient. To generate F4 add the reflection perpendicular to (1,1,1,1)/2, acting on both h and q. Multiplication by 2 on each transformed index clears denominators. The [transcript](rank.log) gives rational nullities and explicit quartic witnesses. No direction sampling or floating rank threshold enters.

| Dimension and group | Degree 0, invariant → gauge | Degree 2 | Degree 4 |
|---|---:|---:|---:|
| 3, B3 | 3 → 0 | 9 → 1 | 19 → 3 |
| 4, B4 | 3 → 0 | 9 → 1 | 24 → 5 |
| 4, F4 | 2 → 0 | 5 → 1 | 11 → 3 |

Even without point symmetry, the tensors qξᵀ+ξqᵀ as q and ξ vary span all symmetric matrices. A momentum-independent kernel annihilating them is zero. The program constructs and verifies the surviving two-derivative polynomial

$$q^2[\operatorname{tr}(h^2)-(\operatorname{tr}h)^2]
 -2|hq|^2+2\operatorname{tr}(h)q^Thq.$$

It is orthogonally invariant, so existence and the smaller-group upper bound give uniqueness for O(d) as well. The two transverse probes diag(1,−1,0,…) and h₁₂=h₂₁=1 both give 2q² along the last axis. Equal canonically coupled free residues follow if this is the nonzero leading inverse propagator, there are no other mixing fields, and sources have the same normalization. This statement does not supply analytic continuation, a positive physical state space or a microscopic coupling.

## Four derivatives

Even for F4 the image of the quartic gauge kernel on the two axial probes has rank two. An explicit normalized F4 witness has coefficients in the orbit order in the log

    0 0 2 6 0 −8 −12 0 4 4 4 4 4 −8 −4 0 8 2 2 −4 20 −4 4 0

It adds (0,2q⁴) respectively. For the Einstein kernel plus λ times this witness divided by Λ², the axial inverse kernels divided by two are q² and q²+λq⁴/Λ². Thus the splitting coefficient for the **unit witness** is 1. Its physical amplitude λ is free. This off-shell Euclidean difference does not establish on-shell birefringence.

## Where the inference fails

In the [periodic model](model.md) the constraint acts on the phase conjugate to a tension. The measured tension is gauge invariant. Its two-point function is not an inverse kernel for a spacetime potential. The lattice has a separate transfer direction, no B4 rotations mixing it with space, and no established nonzero Einstein term. Even B3 uniqueness for the static potential would not identify these readings. The [spectral bound](gravity.md) excludes that direct interpretation. The dimensionless short-transfer shear difference is $(128-8/9)(q_{\rm phys}\ell)^4$ at leading order, or 1144/9 times the fourth power. This is a measured-norm prediction in lattice units, not a dispersion coefficient. Neither a speed shift nor a value for λ in a gravitational action has been obtained.

An unconstrained rival uses five orthonormal traceless oscillators per cell, two diagonal and three off-diagonal. Give them unit inertia, common positive nearest-neighbor gradient energy and on-site squared frequencies Ω² and 2Ω². Cubic symmetry is exact. For common field calibration the zero-momentum cross to plus gap ratio is √2 and the equal-time weight ratio 1/√2 by oscillator quantization. Equal stiffness also respects the cube, so breaking gauge invariance permits a splitting without requiring it.

## Interaction check

Give each of the four species four internal spinor components, transported identically by the pair moves. Extend the [LAW-0286 volume](../LAW-0286/hopping.md) separately for each species. In an ordered planar rectangle use center (0,0) and leaves (−1,0),(−1,1),(1,0),(1,1). Each is an allowed neighbor. V is the normal-ordered four-column epsilon contraction divided by 120, with the inherited Clifford matrices in a fixed frame. The explicit test uses this ordered cell and its translations. Do not infer full spacetime symmetry from that choice.

* V leaves m unchanged, so it commutes with F. On fewer than four particles of a species it vanishes by normal ordering. An isolated one-particle state is in any case outside the global physical sector. The bare operator **violates center Gauss** at four particles. Each term toggles each leaf, and changes the central number by an even amount.
* Dress V by $[S(w_L+w_R)+S(-w_L-w_R)]/2$ on the adjacent left and right unit squares. Both squares balance forces, their shared corners are even, and exactly the four leaves toggle parity. This Hermitian interaction respects both constraints. One square cannot cover this width-two set. Two suffice within this generator alphabet. The dressing adds no continuous parameter. The volume strength g can be set to h or counted separately. Charged bilinears crossing the seam must also carry their directed external phases, with the adjoint reversed.
* [Exact finite check](interaction.log) tests all 2,376 nonzero entries of 120V at four particles with integer real and imaginary parts, and the geometric mask for both signs. [Lean](Planes.lean) proves commutation from support, additive balance, the shared parity and the low-occupation exclusion. The correspondence between Fock monomials and support is checked separately. The charge experiment has one particle per species, so V is inert there even at g=h. The sign argument for the trace is not extended to a general interacting four-of-one-species sector.
