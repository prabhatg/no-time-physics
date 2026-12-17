# Gravity under the two proposed clocks

**Signed permutations plus the gravitational Ward identity protect the leading wave speed for an isolated metric.** Permutations alone allow a second kinetic coefficient. Even with all signed permutations, additional gapless modes can split gravity from light while retaining a positive linearized physical energy. This distinction puts a condition on what a speed-unification argument must establish about the spectrum.

[Initial design](design.md) · [Same configurations](compact.md) · [Agent B extension](extension.md) · [Gravity rival](mixing.md) · [Vacuum and curvature measurements](vacuum.md). This independent audit uses the parent's proposed symmetry and compact histories. Its weak-field metric and additional modes are theoretical extensions. The link measurements do not contain propagating gravitons.

## A census of quadratic actions

Take a stationary Euclidean flat solution with translation symmetry, real symmetric metric perturbation h and momentum p. Require invariance under h → h + pξᵀ + ξpᵀ. This linearized diffeomorphism identity **is a separate hypothesis** beyond electromagnetic gauge invariance or box containment. Without it a diagonal term such as Σᵢ pᵢ²hᵢᵢ² already survives signed permutations.

[Ward enumeration](ward.py) forms each degree-two polynomial in h times each monomial in p, keeps even total occurrences of every axis index under independent reflections, and groups the terms by permutations. Each orbit gets one real coefficient. Replacing either h by its gauge shift and equating every coefficient of h ξ p… to zero gives integer equations. SymPy computes the exact rank and checks the basis. Z3 independently excludes a direction with every free coordinate zero using the same equations.

| Symmetry | Degree in p | Orbit coefficients | Constraint rank | Surviving |
|---|---:|---:|---:|---:|
| Signed permutations | 0 | 3 | 3 | 0 |
| Signed permutations | 2 | 9 | 8 | 1 |
| Signed permutations | 4 | 24 | 19 | 5 |
| Permutations | 2 | 38 | 36 | 2 |
| Permutations and one chain flip | 2 | 38 before flip | 37 | 1 |

[Full bases](ward.log) · [Clock test](slicing.log). The single two-derivative term is proportional to the Einstein polynomial

$$
F(h,p)=p^2[\mathrm{tr}(h^2)-(\mathrm{tr}\,h)^2]-2|hp|^2+2\,\mathrm{tr}(h)\,p^Thp.
$$

The zero-derivative result assumes zero net tadpole about flat space. A cosmological term shifts the background equation. The rank does not prohibit such a term. The expansion assumes a local analytic kernel. Nonanalytic kernels, broken states, boundary effects and other gapless fields can all change the result.

## A body clock and a chain clock

For the earlier directed product order let n=(1,1,1,1)/2, P=I−nnᵀ. Both F and F(PhP,Pp) are permutation and gauge invariant. The latter vanishes at p parallel to n while the former need not. Since they are independent, the rank count makes

$$
S_2 = \frac{B}{8}[F(h,p)+b F(PhP,Pp)]
$$

the general two-derivative action with nonzero first coefficient. Take B>0. B sets an absolute response scale. The parameter b is unrelated to the square action's face coefficient.

**Use n as time.** In the transverse traceless sector the eigenvalue is proportional to pₜ²+(1+b)|q|². The wave speed squared is 1+b. This is exactly the same freedom as 1+4λ for the sibling-difference scalar. A coefficient fixed by matching a gravity proxy to a photon in the [older stack](../../LAW-0183/gravity/README.md) was a material balance between terms of different support. Here the ratio b is independent even within the homogeneous kinetic action. Neither mechanism explains why gravity would share a matter coefficient.

For a conserved stationary Fourier density contrast ρ and q perpendicular to n, add ρhₜₜ/2. Set longitudinal metric components to zero by gauge choice. In the two transverse spatial directions write h₁₁=h₂₂=s and hₜₜ=u. The scalar part of the polynomial is |q|²[−4su−2(1+b)s²]. Stationarity gives s=2ρ/(B|q|²), u=−(1+b)s. Thus the **signed** lapse perturbation and linear curvature are

$$
\delta N=-\frac{(1+b)\rho}{2B|q|^2},\qquad
R^{(1)}=p^2\,\mathrm{tr}(h)-p^Thp=(1-b)\rho/B.
$$

**Use a chain as time.** For p=(iω,q/√3,q/√3,q/√3), take a transverse traceless polarization in the plane orthogonal to both the chain and n. The second term contributes b times (q²/4−3ω²/4−i√3 qω/2) to the kinetic eigenvalue. A nonzero real frequency at nonzero q cannot solve the wave equation for real b≠0. A single chain reflection with full permutations forces b=0 and restores the ordinary light speed in this sector. This conclusion is a leading-symbol condition. A positive transfer for the body diagonal has not been proved.

[Full ten-component solve](slicing.py) adds the Euclidean gauge fixing 2|hp−p tr(h)/2|² inside the brackets, checks the gauge condition on the sourced solution and gives these responses per unit ρ with B=|q|²=1. For the chain readout q is along the three-space diagonal. For the body readout it is along (0,1,−1,0)/√2.

| Clock | b | Wave speed | δN | R |
|---|---:|---:|---:|---:|
| Chain or body | 0 | 1 | −.5 | 1 |
| Body | −.75 | .5 | −.125 | 1.75 |
| Body | −8/9 | .33333 | −.05556 | 1.88889 |
| Chain, same anisotropic operator | −.75 | no real branch on this ray | −.40625 | 1.1875 |

The last row is a static Euclidean diagnostic. The two clocks cannot both define ordinary propagation for this anisotropic law. Reversing the density perturbation reverses the lapse and curvature. A constant perturbation is excluded from this inverse-Laplacian test.

**Causal cost.** For the product order, unit body time means spatial displacements y with Σ yᵢ=0 and yᵢ≥−1/2. The inscribed radius is 1/√3 and the vertex radius √3. A round front of speed 1 leaves the causal region. Speeds .5 and 1/3 both fit, so even insisting on causal containment does not equalize two isotropic species. Saturating the product-order boundary gives a factor-three directional split. In the new box-inclusion construction the points are incomparable. That order provides a different symmetry argument and does not provide this causal cone. Its chain time is an independently chosen transfer normal. Relative pulse timing and lapse signs can be measured in the extension, but durations and gravitational lengths still use the input metric coupling, units and propagation law. A fundamental metric producing these records survives.

## Reproduction and scope

Run `bash replay.sh` here with the parent environment. With an additional directory argument containing the eight mobile .bin, .rows and .obs sets, replay also rebuilds the per-configuration insertion record. The output was checked both ways. The compact link and gravity analyses share input data, while the kinetic classification uses no fitted correlators.

[Seven Lean results](Tensor.lean) cover gauge cancellation, the constraint numerator, completing the square, the axial characteristic polynomial, the lapse stencil and common subtraction. [Z3](checks.log) has fourteen exclusions and four witnesses, plus three rank checks in ward.log. These tests verify specific identities and algebraic reductions. Positivity of the physical quadratic pencil is argued separately. Covariant ultraviolet completion, radiative stability, the full constraints beyond linear order, vacuum backreaction and any claimed experimental universality remain open.
