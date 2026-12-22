# Does the rank-changing term really occur in the right-triplet theory?

**Independent physical check.** The inputs were LAW-0410's bidoublet, LAW-0411's neutral blocks and the proposed rank-one challenge. The component tests below use artificial matrices, without fitted charged rows or the primary neutral integration.

## Literature boundary

* [Ibarra, Strobl and Toma](https://arxiv.org/abs/2006.13584) calculate the two-loop running of a right-handed Majorana **mass** in the SM with singlets. For one doublet and fixed vertices the first two-loop insertion can fill only one missing direction. See also their appendix on the rank of the iterated solution. A second iteration of that term does not include all effects at the corresponding higher order.
* [Bonilla, Herms, Ibarra and Strobl](https://doi.org/10.1103/PhysRevD.103.035010), [Eqs. (3), (4), (9) and text immediately below](https://scoap3-prod-backend.s3.cern.ch/media/files/60092/10.1103/PhysRevD.103.035010.pdf#page=2), give precisely the crossed family structure with coefficient four for a singlet mass with multiple doublets. They already explain how both ranks may arise at the same order. Their heaviest scale, scalar freedom and gauge assignments differ. They are a coefficient check, not authority for applying that mass equation across the upper interval.
* A left-right two-loop calculation such as [Chauhan et al., Appendix A](https://doi.org/10.1007/JHEP01%282019%29208) tabulates gauge, scalar and top running. Those quantities do not give the family projection used here. The check below uses [Luo, Wang and Xiao, Eqs. (33), (35), (36)](https://arxiv.org/pdf/hep-ph/0211440#page=4) for Yukawa vertices in a general gauge theory. No specific erratum overturning the crossed coefficient surfaced in this search. This is not a full validation of either paper's other terms.

## Project the unbroken theory first

Above the right-breaking scale the bare Majorana mass violates the gauge symmetry. Run the symmetric neutral triplet vertex f instead. In left-handed two-component notation let a label the real component of the neutral right triplet and let V have orthonormal columns spanning ker f in the neutral right family space. For a complex symmetric coupling the appropriate projection of a perturbation is Vᵀ δf V. No complex conjugate replaces that transpose.

Any tangent term Cᵀ f + f C has zero projection. The exact evolution from such terms alone is a congruence, so it preserves rank. An isolated first-order Taylor polynomial of a congruence can give a false higher-order small mass.

Take a real scalar basis with Yukawa matrices Ωᵇ symmetric on the full Weyl space. Each triplet vertex has right-right family matrix proportional to f. A bidoublet vertex switches between left and right, and no left-left vertex exists. Gauge generators never change chirality or family. This gives the following block test.

1. At one loop an external f on either end drops out. A right-right triplet on an outer Yukawa also drops out. If the outer Yukawas in Ωᵇ Ωᵃ† Ωᵇ are bidoublets, the middle vertex would have to be left-left. Thus no one-loop normal component survives.
2. In Eq. (35) all scalar field renormalizations multiply the same triplet family matrix or vanish by quantum numbers. The summed fermion wave-function matrix preserves the left and right blocks. Gauge insertions in Eq. (36) only rotate weak components. The quartic term λₐᵦ꜀ᵈ Ωᵇ Ωᶜ† Ωᵈ would again need a left-left middle vertex if both outer legs survive. This absence relies on omitting a propagating left triplet. Independent trilinears or heavy matching terms are not ruled out by the projection.
3. The first term in Eq. (35) remains. In matrix order it is 2 Ωᶜ Ωᵇ† Ωᵃ (Ωᶜ† Ωᵇ − Ωᵇ† Ωᶜ). On the neutral right legs both b,c must come from bidoublet components. At a neutral right vertex the two complex weak doublets carry the two matrices Y₁,Y₂. A single component has real-field factors 1/√2 and i/√2, with a common sign irrelevant. Its left index must agree across each contraction. On the crossed contraction the phases multiply by their conjugates and sum to one for each of b,c. On the second contraction the phases are squared and their sum vanishes. The two weak choices multiply the explicit 2 by another 2. The neutral real triplet's own normalization is the same on both sides.

Thus, with Pᵢⱼ = Yᵢ†Yⱼ and upward derivative in ln μ, the normal component of the two-loop coefficient after stripping the two loop factors is

$$
V^T \beta_f^{(2)} V = 4 \sum_{i,j=1}^2 V^T P_{ij}^T f P_{ji} V .
$$

The sign reverses for downward running. A unitary change of the two doublets leaves the sum invariant by pairwise contraction. A nonunitary field normalization needs canonicalization first. This formula is local on the rank-one locus. Choosing this term alone away from that locus is a specified extension, not the complete two-loop flow.

[The component check](bridge412.py) uses 12 Weyl components ordered as neutral left, charged left, neutral right conjugate and charged right conjugate, each with three families. It builds eight real bidoublet and six real triplet Yukawa matrices and projects on the two empty axes of f. All quartic monomials and selected one-loop and two-loop terms are checked directly. SymPy evaluates the crossed term for complex fixtures producing projected ranks zero, one and two. Compare [the log](bridge412.log). These are algebra tests, not Spin(10) parameter fits.

## How far the result travels

The appropriate large log for this term is ln(MU/MI) with an active bidoublet and right triplet. Below breaking the right-handed fields can be singlets of the residual group, but the leading heavy state and second doublet are near the matching scale in the stated prescription. They must be removed at their thresholds. Running the heaviest state down to the weak scale inside the singlet beta function would spuriously extend its source. Its matching instead generates effective operators. An independent left block, finite thresholds or a change in the charged identities would require a new bound. A perturbativity cap on individual couplings alone does not prove a bound on cumulative transport or suppression.

A strong physical rival is a propagating left triplet. It allows a left-left Yukawa in the middle of the quartic term. Even when tied to the original symmetric family matrix, the resulting structure can probe other combinations of Dirac matrices. The additional scalar potential and its induced left mass are separate inputs. This violates the closed particle list and the zero-left-block premise. It cannot be added while retaining the pure type-I determinant test unaltered.
