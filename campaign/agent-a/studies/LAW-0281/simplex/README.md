# A microscopic tetrad and the cost of assuming its condensate

**Independent action audit.** The four-simplex volume and curvature are nonzero Grassmann polynomials for a suitable transport. Both simple single-term partition controls below vanish. A positive nonsingular expectation of the coframe does not follow from the existence of the action.

[Design](design.md) · [Curvature follow-up](extra.md) · [Wedge proofs](Wedge.lean) · [Lean log](Wedge.log) · [Exact cell](cell.py) · [Output](cell.log)

## Link fields and orientation

Follow [Diakonov](https://arxiv.org/abs/1109.0091) and [Vladimirov–Diakonov, §§III–IV, Eqs. 17–23](https://arxiv.org/abs/1208.1254). The latter phase calculation does not establish a four-dimensional condensate. See also [Wetterich's lattice spinor gravity](https://arxiv.org/abs/1108.1313). We use a simplicial Euclidean theory with independent Spin(4) links, no background lengths, and no elementary tetrad. A link Uᵢⱼ transports from j to i, Uⱼᵢ=Uᵢⱼ†. At each vertex ψ and ψ̄ contain four independent Grassmann generators each. Choose the neighboring-site bilinear of Eq. 19 and a triangle curvature with a real leading normalization.

    fᵃᵢⱼ = ψ̄ᵢ γₐ Uᵢⱼ ψⱼ − ψ̄ⱼ Uⱼᵢ γₐ ψᵢ
    Pᵢⱼₖ = Uᵢⱼ Uⱼₖ Uₖᵢ
    Fᵃᵇᵢⱼₖ = −tr(γₐ γᵦ Pᵢⱼₖ)/2     (a≠b)

For the ordered vertices i,j,k,l,m sum with permutation sign σ and antisymmetrize the internal indices with ε. Take the cell action λV+κR with arbitrary real couplings.

    V = Σ σ ε_abcd fᵃᵢⱼ fᵇᵢₖ fᶜᵢₗ fᵈᵢₘ / (5! 4!)
    R = Σ σ ε_abcd Fᵃᵇᵢⱼₖ fᶜᵢₗ fᵈᵢₘ / 5!

There is no mass term in these microscopic controls. U is a gauge variable. Replacing f by an independent invertible edge tetrad changes the model. At one site f transforms under the vector representation of the local spin frame, so an invariant measure cannot give a nonzero unconditioned one-point vector. A frame-fixed background requires a gauge choice. A physical extended phase needs evidence from invariant correlators, for example transported f products at separated cells.

## Exactly which coordinate symmetry?

Oriented incidence and the spin labels alone determine the action. Changing the numerical embedding of the vertices while retaining incidence, orientation and label fields leaves it unchanged even for non-smooth data. If the embedding is used to reconstruct a local coframe, let X contain the four coordinate displacements as columns and Y be an inverse. With B the edge-component matrix, det(BY) det(X)=det B. For a fixed root, V is proportional to such a determinant. To write the curvature term in this form, sum over the two distinct outgoing slots r,s of the plaquette. Give B its first two rows the unit covectors for r,s and its last two rows the edge components fᶜ and fᵈ. The determinant takes the oriented complementary two-slot minor. Multiply by ε_abcd Fᵃᵇ at that plaquette and sum. This reconstructs all neighbor permutations. The even Grassmann subalgebra is commutative, so the determinant argument applies without any inverse tetrad.

[Lean](Wedge.lean) proves the Jacobian cancellation and embedding independence for arbitrary sums over such matrices and a multiplicative character d, specialized to det by determinant multiplicativity. The determinant theorem itself and the identification with the two polynomials above are mathematical inputs. For local frame changes Sᵢ use ψᵢ→Sᵢψᵢ and Uᵢⱼ→SᵢUᵢⱼSⱼ†. Triangle and endpoint cancellation leave Clifford conjugation only at the base vertex. Thus f transforms as a vector, F as a bivector. By expanding the bivector in vector wedges each contraction is a determinant of four rotated columns, unchanged under internal SO(4). Lean checks these product and determinant implications. Odd relabeling of one cell reverses its signed action. To keep the underlying *oriented* cell the same one must reverse the orientation label too. No exact dynamical continuum Ward identity or invariance under changing triangulation follows from numerical embedding independence.

## Exterior-algebra controls

The implementation stores each ordered monomial in a 40-bit mask and counts fermion exchanges in every product. All used Clifford matrices are monomial with entries ±1 or ±i, with no trigonometric approximation. Matrix and polynomial sums stay in the Gaussian integers well within binary64 exact range. The all-identity link control has 11,880 nonzero degree-eight V monomials and zero R. Changing only U₀₁ to γ₁γ₂ and its reverse to the adjoint gives 288 nonzero degree-four R monomials. The complete arrays pass simultaneous site-dependent π rotations in different planes, and all signs reverse after swapping vertices zero and one.

For one cell the coefficient integrated by Berezin integration has degree 40. For VʲRᵏ one needs 8j+4k=40. At flat links only V⁵ contributes. A transposition changes the sign of V⁵ and preserves the top monomial since the exchanged vertex blocks each contain eight generators. Thus Z=−Z and Z=0. This also holds for the pure volume action after integrating independent links with normalized Haar measures, by relabeling the links in the integral. Lean checks the last arithmetic implication. Z3 rejects two reduced parity conditions and admits two degree-count witnesses, including curvature-only k=10. A parity witness need not have a nonzero integral.

**Follow-up with the single curved link.** The 288 terms of R have coefficients ±4i/15. Divide by the common factor. Separate terms using two generators at 0, two at 1 or only sites 2–4. Exact saturation requires fourth, fourth and second powers respectively. The recurrence fixes the lowest remaining root bit and sums disjoint compatible monomials, generating the exponential coefficients without factorial overcounting. Partial contractions have 4,830, 4,830 and 1,944 terms. Remaining absolute contributions sum to 6,832,128 while the signed sum is **zero**. The initial ten-monomial implementation control used the wrong partition of bits among roots. Redistributing the disjoint ordered monomials to respect the required 2+2 structure gives the unit positive control. This zero concerns one specific curvature-only fixed-link integral. General links, mixed terms and multiple cells remain open. A zero partition has no normalized expectation or likelihood.

Run `bash replay.sh` with the parent proof environment. Seven Lean statements, two Z3 UNSAT and two SAT, and two exact fixed-link exterior-algebra tests.
