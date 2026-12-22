# Which symmetry would actually protect the strong phase?

## A finite test for dangerous operators

Assume real, invertible light Yukawas, canonical kinetic terms, a single Higgs, a field-independent vector mass M, and a local spurion B=M b linear in scalar fields. Here a spurion is the coupling matrix with its specified transformation rule. Write A=Yu Yu†, R=YYᵀ and u=Y b†. Under an ordinary unitary internal symmetry preserving the light and heavy subspaces, the hard mass identifies the two heavy representations. The light Yukawa maps, the conjugate B† and any products of A and R then compose to give an allowed upper-right column

$$ C_W=\frac{M}{M_P} W(A,R)Y b^\dagger .$$

The column multiplies the ordinary Higgs. Its single scalar makes it a dimension-five operator before symmetry breaking. A real coefficient is compatible with microscopic CP. The determinant ratio is 1−bY⁻¹C, so the linear phase response up to sign and scale is
$$ I_W=\operatorname{Im}(u^\dagger R^{-1}W u).$$
The identity word is silent. If a weak CP cycle is present, **at least one of A, AR, RAR, A², A²RA has nonzero response** in this class. The statement concerns independent allowed coefficients. It does not compute any Wilson coefficient.

Proof. Diagonalize R by a real orthogonal matrix, with positive eigenvalues rᵢ. The relevant skew part is S=R⁻¹W−WᵀR⁻¹. For distinct eigenvalues the first three words multiply Aᵢⱼ(1/rᵢ−1/rⱼ) by 1, rᵢ+rⱼ, rᵢrⱼ. The three pair columns have nonzero Vandermonde determinant. Thus if the responses vanish, Im(uᵢ* uⱼ)=0 on every nonzero off-diagonal edge of A. For a missing edge joined via the third index, A² supplies a nonzero entry. The previously constrained edges already contribute zero. All nonzero u entries in each connected component have a common phase modulo π, even if the intermediate entry is zero. Rephasing the components makes A and H simultaneously real.

For r₁=r₃≠r₂ rotate within the equal plane to set A₁₃=0. If A₁₁≠A₃₃ then A and A² separate the two edges since their weights differ by A₁₁−A₃₃. The 13 entry of the skew part for A²RA is (r₂−r₁) A₁₂ A₂₃(A₁₁−A₃₃)/r₁, completing the path. If A₁₁=A₃₃ a further rotation kills one edge. Scalar R permits diagonalizing A outright. These cases exhaust the possible degeneracies.

**Sharpness for this word class.** With A having rows (2,1,0), (1,4,1), (0,1,3), Y=diag(1,2,1) and b=(1,0,i), det[A,H]=−22i/3. All 15 words of length at most three are silent. Among words of length four, AARA and ARAA respond by 3 and −3. [Exact enumeration](operators.py) also checks the interpolation identity. Omitting r₁≠r₂ in the first solver encoding produced a real counterexample. [The corrected queries](operators.log) preserve that witness and require all distinct eigenvalues before interpolation.

Caveats matter. The theorem allows the products and their conjugates locally, and counts the Yukawas as dimensionless couplings. Holomorphy, separate locations in a physical extra dimension, dynamical Yukawa fields, a charged mass-generating scalar, extra Higgs representations or constrained coefficients change the operator set or dimension. The information distance alone enforces none of these. Compare [chiral protection, Eqs. 19 and 31](https://arxiv.org/abs/2212.03882) and [singlet CP invariants](https://arxiv.org/abs/2408.10325).

## When an allowed response is small

For the isolated row in cyclic coordinates let a₁ and a₂ be the two even up squared Yukawas. Direct contraction of the 2 by 2 block gives

$$ I_A=-\frac{(a_2-a_1)\operatorname{Im}(H_{12}H_{23}H_{31})}{pc\det H} .$$

Indeed the cycle equals R₁₂ Im(u₁* u₂)|u₃|²/(1+t²)², and |u₃|²=R₃₃ct². A single word already responds. With M=513974356.2636227 GeV and reduced cutoff 2.435×10¹⁸ GeV, the fitted-gain central unit shifts are 6.14×10⁻¹⁴, 5.80×10⁻⁹ and 5.25×10⁻⁹ for isolated 3, 1 and 2. The high-scale numbers are conditional on matching. Unknown coefficients can erase or enlarge them.

**Exploratory uniform bound.** Give every real word one coefficient of magnitude at most one, acting on the same b†. On the even plane put a=‖A₂‖₂, r=‖R₂‖₂. For j≥1 letters A and k letters R,

$$ |I_W|\le j(1+k)a^{j-1}r^k |I_A| .$$

Write the skew part as [R⁻¹,W]+(W−Wᵀ)R⁻¹. The commutator telescopes over j letters A. Reversal requires at most jk adjacent swaps, each inserting [A,R]. In two dimensions ‖[A,R]‖‖R⁻¹‖=r‖[R⁻¹,A]‖ and all skew matrices are proportional. Pure R words give zero. Summing with binomial multiplicities gives (1−a+r)/(1−a−r)³ for a+r<1. Bound the total complex perturbation by (M/M_P)t² cond₂(Y)/(1−‖A‖₂−‖R‖₂) when this series converges. Divide the imaginary bound by one minus that disk radius before applying arctan. [series.py](series.py) explicitly tests through length seven. For isolated 3 the factor is 1.0000095, radius below .000039 and full conditional angle below 6.15×10⁻¹⁴. This is a bound on the entire specified column series, not on all quantum corrections. Independent coefficients for the two real scalar paths need not respect it. The word test initially detected 10⁻¹⁸ roundoff filling exact block zeros. The construction now asserts these residuals are below tolerance, sets the required zeros exactly and rechecks all light Grams.

## Scalar threshold test

For the lower-scale benchmark take physical leading mass L, M=L/√(1+t²), v=174√2 GeV and two real scalar vevs uₛ=100 L. The off-diagonal row comes from F₁=M Re b/uₛ and F₂=iM Im b/uₛ. With portal difference .01, degenerate unmixed heavy scalar masses uₛ, the [leading log, Eq. 152](https://arxiv.org/pdf/2506.03257) is −.01 Im(F₁F₂†) ln(100)/(8π²). Orthogonal paths kill it. A logarithm alone misses a finite response.

For a concrete completion take portal values (.01,0), no singlet mixing, h–even entry .01 v uₛ in the scalar squared mass matrix, and choose the Higgs diagonal to leave the light pole at 125 GeV at tree level. This last adjustment is supplied. The scalar mass eigenbasis rotates the derivative matrices G of the full mass F. Compute the finite neutral-scalar chirality-changing self energy at zero external momentum via
$$
\delta\bar\theta=\frac{1}{16π^2}\sum_j\operatorname{Im}\operatorname{tr}
\left[F^{-1}G_j F^\dagger \int_0^1\log\left(\frac{z FF^\dagger+(1-z)m_j^2 I}{L^2}\right) dz\,G_j\right].
$$

The common constant drops out of the imaginary trace. The singlet–singlet contribution vanishes since the heavy column of its derivative is zero. The Higgs-only trace is real. In the cross term only one ordering remains after cycling the active projector. [loop.py](loop.py) checks a direct 65-digit full trace against the reduced spectral expression and Feynman-parameter quadrature. Direct double precision suffered cancellation at 10⁻¹⁸ and is not used to quote the result. We also vary the kernel from z to z² in the fermion term as in [Eqs. 38–39](https://arxiv.org/pdf/1901.02024). This checks sensitivity to prescription, not a complete external pole calculation.

At L=2 TeV the fitted-gain shifts in order 3,1,2 are 2.33×10⁻¹⁸, 8.02×10⁻¹⁵ and 1.99×10⁻¹⁵. At 20 TeV all are below 1.47×10⁻¹⁶. In a rival replace b by exp(iπ/4)b **and redefine the two real scalar vertices** by the same real/imaginary rule. The mass observables do not change. The finite angle now ranges from 2.23 to 2.75×10⁻⁸ across the endpoints, excluded as a sole source under either neutron conversion. A mere change of basis would rotate both original vertices together and preserve the loop. The z² variant leaves both decisions intact. Additional UV operators, other thresholds, tadpole prescriptions, running and two- or three-loop mediator contributions can dominate the tiny orthogonal result. No total physical neutron prediction follows.
