# Completing the mixed graph calculation

**VERIFIED scope.** This is the algebraic graph prescription of [LAW-0159](https://github.com/prabhatg/no-time-physics/blob/70fc6b64479668b7be3f6cf1c16a956dbc9326a2/campaign/agent-a/studies/LAW-0159/mixed.md). Its compact counterpart includes the opposing basepoint term in [the physical audit](physics/audit.md). The arithmetic can be run without evaluating any functional integral. **CONDITIONAL** Interpreting the graph functional as a sum over ordinary simple graph zeros requires the further regularity discussed there. It is not the full GLSM answer.

## The local computation

**VERIFIED.** Use the graph r v = ζ t u with x=r X+t N and y=u Y+v V, where
$$
X=(1,0,a),\quad N=(m,1,am+b),\quad Y=(1,c,d),\quad V=(0,1,l).
$$
Here t is a domain coordinate, ζ a transverse coordinate for the boundary R. Use τ for the hidden projection slope and z=τ². Write Hᵢⱼ for the coefficients of P in the two binaries with powers tⁱvʲ. After substituting u=r,v=ζt the seven coefficients use the regular frame
$$
g_k=\sum_{i+j=k}H_{ij}\,\zeta^{j-\max(0,k-3)},\qquad 0\le k\le6.
$$
The parameterized sextic before division has determinant order 1+2+3=6 in the last three rows. The visible six-column determinant loses one ζ, by dividing its last cubic coefficient row. On each hidden symplectic pair take the two restricted quadratics f,g. With coefficients numbered 0,1,2 form the matrix of minors
$$
\begin{pmatrix}[01]&[02]\\[02]&[12]\end{pmatrix},\qquad [ij]=f_i g_j-f_j g_i .
$$
This is the Bézoutian, from the antisymmetric product divided by the binary bracket. Tensor each matrix with the outer square of its assigned direction, (1,0),(0,1) or (1,τ), then sum. Divide the lower row in each binary row block by ζ, since f₂ and g₂ have that factor. Together the resulting regular visible and hidden determinants give N₀ in the following computation. The full integrand has the residual factor ζ⁻².

**VERIFIED.** Set ζ=0. The first four equations are the axis line test in a determinant-one basis. The last three become Gⱼ=H₃ⱼ for j=1,2,3. With G₁=A+B l the cleared G₂ at l=−A/B has degree nine in m over the 189-line algebra. [flags.py](flags.py) checks the necessary units, constructs the full reduced algebra and converts to a primitive element. The 1701 flags are all simple and G₃ is a unit there. [pole.py](pole.py) checks every equation, then lifts the first six equations through first order. With q=(a,b,c,d,m,l), J=∂q(g₀,…,g₅), and dot denoting total derivative along that lift,
$$
\dot q=-J^{-1}\partial_\zeta(g_0,\ldots,g_5),\qquad
R_{\rm fin}=\operatorname{Tr}\left[\frac{\dot N_0-N_0(\dot{\det J}/\det J+\dot g_6/g_6)}{(\det J)g_6}\right].
$$
This differentiates the simple residue including its moving Jacobian. Ordinary trace on the flag algebra is computed from the coefficient of degree 1700 after multiplying by the derivative of its monic eliminant and reducing. The flags are auxiliary equations, with no mass or length units.

## Why the affine computation alone fails

**REFUTED initial forecast.** The first calculation used the change in t³ only and tried both signs of three. The two orientations disagreed in every benchmark. [Frozen proposal](double.md) · [First x output](x10009.out) · [First y output](y10009.out). At τ=1 the ratio of finite differences to the corresponding infinity differences was −6. The following correction used those scores. The other τ values were then frozen in [the revision](correction.md).

**VERIFIED frame calculation.** On R the last line in the equation bundle is represented by t³v³. To take the double-pole residue it must be specified on the first thickening 2R. For a change of x splitting X′=X+q₀ N the new coordinate is t′=t−q₀r. To keep the graph equation, v′=v−q₀ζu, corresponding to Y′=Y+q₀ζV. Consequently, modulo ζ² and using rv=ζtu,
$$
(t')^3(v')^3=t^3v^3-6q_0\zeta\,t^3u v^2.
$$
At m=∞ use X′=(0,−1/m,−b/m), so q₀=−1/m before rescaling. Both coordinates supply three. The direction l has its own infinity patch but V always lies in the fixed plane with first coordinate zero. Its changes there only rescale v. No analogous additive term occurs.

**CONDITIONAL trace derivation for the graph prescription.** By adjunction the double pole restricts to the dualizing sheaf of 2R tensored by the incidence determinant. Apply the connecting trace of the Koszul complex there. One can eliminate the first five equations near their zero surface in the thickening. At ζ=0 this is the line scheme times the m-curve G₁=0, with l interpreted projectively. The first four equations have invertible normal derivative. The coefficients A,B of G₁ have no simultaneous zero because the resultant for G₂ is square-free of full degree. The first five eliminations are compatible on the overlap through order one. Indeed replacing t³v³ mixes only into the previous basis element there. Replacing t³uv² can mix into t³u²v only at order ζ, giving a term proportional to g₅. Equivalently compute the overlap by comparing the two lifts of the **last** line alone in the original rank-seven frame, so all six remaining frame changes cancel against the determinant.

**CONDITIONAL.** In that common frame let f=g₅, h=g₆. The Čech kernel for the last two equations on the curve is 1/(fh). Using the other last generator replaces f by f+6q₀ζh. Their difference, old minus new, is 6q₀ζ/f². This identity is the transition of the local contracting homotopies. On the patch f≠0 contract through 1/f, and on h≠0 through 1/h. Their wedge gives 1/(fh), and the change of the first contraction under the triangular basis change gives exactly the difference above. Thus the trace is the finite residues plus the residue at infinity of this difference. Equivalently a change of splitting on the affine patch adds finite residues and the opposite infinity residue by the rational residue theorem. Retaining the ζ coefficient eliminates any further first-order correction on the overlap.

**VERIFIED sign and degrees.** After eliminating G₁ the Jacobian for the last variables ordered (m,l) is −B times the total m derivative of G₂. Put Jₐₓ equal to the four-equation axis Jacobian. The infinity correction is therefore
$$
\operatorname{Res}_{m=\infty}
\frac{6 N_0}{m B J_{\rm ax}G_2^2}\,dm
=-6\left[\frac{N_0}{B J_{\rm ax}G_2^2}\right]_{\infty}.
$$
On ζ=0 the visible and hidden factors have respective node degrees five and four. B and G₂ each have degree three. The evaluation uses N=(1,0,a), X=(0,−1,−b), preserving determinant one, with leading l fixed by G₁. The two denominators are checked as units. This formulation is sensitive to the frame on 2R. Independent review of the trace derivation remains requested.

## Replication and exclusion

**VERIFIED arithmetic.** In the per-orientation logs each row gives prime, orientation, triple, τ, finite value, infinity factor, the two failed ±3 predictions, corrected constant, linear and quadratic responses. The common convention of these local residues is minus that of LAW-0159. [score.py](score.py) checks agreement of the two orientations and both known responses, interpolates from τ=1,2,3 and holds out 4. The [constant table](score.log) uses the LAW-0159 sign. Both orientations give the same corrected values in all 32 comparisons. The uncorrected result and both ±3 alternatives fail each comparison. All four constructions have nonzero A(1) at both primes.

**VERIFIED within the defined polynomial prescription.** The determinant has degree at most two in z by the two hidden row directions, and degree at most two in the shear s by the rank of its change. Thus interpolation recovers the whole polynomial. [full.py](full.py) forms both discriminants and computes explicit Bézout identities with their derivatives at both primes. [16 certificates](Separable.lean) check coefficient convolutions and both unit identities. In characteristic zero the quartics have no repeated roots since a zero resultant would reduce to zero at a good prime. All inversions in the finite trace have unit denominators there. The t-independent input coefficients lie in ℚ(ω), as in LAW-0159.

**VERIFIED consequence.** If W=∂ₛW=0, then L=−2sQ and A=s²Q. At such a point D=L²−4AQ=0 and D′=−4Q∂zW. Hence ∂zW=0 would force D′=0 as well, even if Q vanished. This contradicts separability. For τ≠0, ∂τW=2τ∂zW, and multiplication of W by a nowhere-zero factor does not change the joint zero test. The argument concerns the graph model on these frozen slices only. The algebraic cancellation of the complete compact trace is independent of the infinity reconstruction.
