# An exact restricted model tying phase, matter and geometry

[Plan](plan.md) · [Gas](gas/README.md) · [Chain](chain.py) · [Polynomial](chain.log) · [Finite lengths](transfer.log) · [Flux test](flux.md) · [Checks](challenge.log)

## Where all Spin(4) links can be integrated

Restrict the oriented simplex action to the sole forward root on each 4D cube, with four outgoing rays. Keep all six triangles at that root and its volume. Each chord is private to one triangle, so its conditional holonomy is independent Haar. For adjacent spokes f,g put D=|f|²|g|²−(f·g)². The linear curvature variable H(f,g) has moments 0,2D,0,10D² through fourth order. For real test vectors rotate the pair into a coordinate plane. There the contraction is twice the sum or difference of two independent quaternion coordinates times the area. Each has second and fourth moments 1/4,1/8. Polynomial continuation suffices for even Grassmann coefficients. Eight center generators end the series. Remaining spoke sources occur only with even powers after the independent axial Haar average, killing odd volume powers. The same simplification is unsafe for shared chords on a full triangulation.

In the [chiral graph](gas/README.md) keep both lifts and multiply by the following local table after identifying radii. Each tuple gives outgoing exponents of xₑ=|tₑ|², up to permutation. Unlisted weights vanish. Set p=L², q=K².

| Powers | Weight |
|---|---:|
| 0000 | 1 |
| 1100 | 4q/75 |
| 1111 | p/75 +16q²/1875 |
| 2110 | 16q²/1875 |
| 2200 | 8q²/675 |

To differentiate the radial source monomial against a polynomial P of multidegree 2kₑ use independent real standard normal vectors Gₑ. The result is E[P(G)] times ∏2^kₑ kₑ! by Gaussian pairing. The Gram mean is 12, squared Gram mean 360, overlapping Gram product 216 by conditioning on one shared vector, disjoint product 144, squared determinant mean 24. Combine with the curvature moments divided by factorials and powers of 30 and the squared volume factor 1/(2·120²). These weights and the nonnegative graph coefficients give an exact finite tensor representation for every real L,K in this restricted model. A chiral path weighs 2, doubled edge 1, simple cycle 3. Two matching replicas would miss the last unit. The [square and K₃,₃ checks](gas/loops.log) detect it. For the forward model, and even adding reverse roots, the [independent sign proof](parity/README.md) kills separated off-diagonal shears at all orders where Z is nonzero. It does not kill every diagonal observable.

## Open tree benchmark

Attach three private leaves per hub. The fourth edge goes to the next hub or to a terminal leaf. On the resulting tree, leaf elimination gives the fourth power of the scalar matching polynomial. Equivalently each of four colors can occupy a matching. If i colors are already used on the incoming edge and tuple k has last component j, multiply its weight by

    (4−i)! / [(4−i−Σk)! ∏kₑ!]

when feasible. Sum over the three private occupations. This yields the 3×3 M in [chain.log](chain.log) with Zₙ=(1,0,0)Mⁿ1. Explicit color subset recursion agrees symbolically for n=1 through 4. Repeated squaring blocks the transfer without discarding states.

Write det(xI−M)=x³−Ax²−Bx+C. A≥1, B≥0, C=15616q³/46875. All coefficients of AB−8C on its support are positive. For K≠0 the signs at minus infinity, zero, A and infinity are −,+,−,+. Write the roots as −n,s,r with 0<s<A<r. Then sB=C−s²(A−s)<C, so s/r<1/8 everywhere. The trace gives n>s and 7A/8<r−n=A−s. From B=nr+ns−rs one gets r(r−2A)≤B≤r². Consequently n/r approaches one precisely when B/A² diverges. Only the **staggered** mode can become long in this limit. At K=0 the nonzero candidates are (1±√(1+32p/25))/2 with the free degeneracy at p=0. The [Lean proofs](Core.lean) verify the key inequalities. The chain has no normal positive long mode at any real coupling, even in a joint scaling limit.

| L at K=1 | Volume-pair occupation | −n/r | ξ in steps |
|---:|---:|---:|---:|
| 1 | .021769 | −.147164 | .521865 |
| 10 | .353500 | −.584698 | 1.86338 |
| 100 | .485904 | −.945969 | 18.00338 |
| 1000 | .498609 | −.994459 | 179.96965 |

The [finite-size fit](transfer.py) uses ξ=−1/log(n/r) as the asymptotic target. Project out the leading term from Zⱼ/rʲ using the first three exact open partition values. For the residual Rⱼ use j/log|Rⱼ/R₂ⱼ| at even j. The remaining positive pole is the systematic error. On the three large L rows the j=4,8 fits differ from the limiting answer by less than 6×10⁻¹⁶ steps (absolute). Sizes through 8192 test the open partition and the two subleading amplitudes directly. This is an arithmetic check with the leading amplitude supplied. It does not infer a spectrum from noisy data. [Independent observer test](records/README.md) gives a negative even-lag Hankel determinant for the marked volume pairs. A spatially positive occupation law need not give a physical time correlator.

## A gauge prediction from the very same occupations

Give the two oriented terms of f conjugate external phases. Keep spin triangles neutral. After chord averaging the axial Haar sign absorbs a shift by π of any individual link phase. In the chiral determinant the two alternating double matchings around a loop carry opposite double phases. Its weight becomes 1+2cos(2Φ). The flux-free model is positive. General external phases can change that sign. A tree has no flux. The four-link oriented plaquette phase is unchanged by adding vertex differences.

At L=0 an elementary square needs an occupied bottom star and both side stars. Each side needs a second outgoing link, with three independent choices each. This is the minimum at K⁶ on a large forward lattice (take even extent ≥8). The two spectator links are necessarily in the other lift and supply a factor 4. With two possible lifts for the square the change per placement is 16(cos 2Φ−1). No lower-order flux enters the logarithm. Thus per unoriented elementary square

    Δ(−log Z) = (1024/46875) K⁶ (1−cos 2Φ) + O(K⁸).

[Independent projection](challenge.py) fixes tree blocks and diagonalizes the one residual SU(2) holonomy with eigenangles ±θ. Each scalar determinant is the matching polynomial minus twice the product of the four square radii times cos(Φ±θ). The two pendant leaves decouple in the loop term. Haar averaging the pair and squaring for the other lift gives square-free six-edge coefficients 344,328,312,344 for flux 0,π/4,π/2,π. The curvature of the external free energy at zero flux is 4096 K⁶/46875 to leading order. A single plaquette can be read as a local term in a compatible background of link phases. Fluxes on all faces need not be independently assignable.

A second identical unit-charge species still shares the center sign. A bare unit Wilson term would break the linkwise π redundancy and introduce its own coefficient. This is a precise cost of obtaining an ordinary first harmonic. No photon pole, confinement, Standard Model normalization or color force follows. The phase response and the exact shear zero coexist. A gauge response by itself fails as a proxy for a frame.
