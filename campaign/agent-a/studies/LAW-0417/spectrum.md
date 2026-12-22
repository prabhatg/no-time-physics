# Two held-out masses, two ways to fail

## What is being tested?

[Murgui, Eqs. 27 and 34–43](https://arxiv.org/abs/2604.00166) gives a Pati–Salam realization of Nelson–Barr mixing and interlacing. The down/electron discrepancy and need for a correction to the first generation are established there. Here we test two **additional** family constraints. We impose the equalities on the singular values at one common matching scale. This is a stress test of a simplified matching rule. The full ultraviolet model has different breaking scales, running and thresholds. Its baryon decay amplitudes cannot be imported.

Use the real up diagonal basis. The down Dirac matrix is
$$
 F=\begin{pmatrix}174Y&0\\ M_B b&M_B\end{pmatrix}
$$
in GeV with one hard vector mass, real Y, complex row b. M_B need not equal the reference matching scale. Divide F by 174 GeV. Use lower case d,s,B for the three **squared** physical light singular values and L for the heavy square. Let r,m,t be the squared singular values of Y in increasing order. Require m,t to equal the squared muon and tau Yukawas. The smallest r is free. Common rescaling of all squared quantities is immaterial. The full calculation uses units of 10⁻⁴ in squared Yukawa. The inverse numerical construction also uses bottom-normalized units.

The reference scale 513974356.2636227 GeV and [charged inputs](data.py) follow [0416](../LAW-0416/README.md) and [Antusch et al., Table 2](https://arxiv.org/abs/2510.01312). Interpolate linearly in log scale between adjacent 10⁷, 10⁹ and 10¹² GeV nodes, separately for central values and errors. Test a Cartesian product extending five quoted marginal errors each way. These are deterministic coverage statements. No joint confidence level or independent measurements at different scales are claimed.

## Circular mixing fails even without a distinguished family

This exploratory extension drops the primary exchange **and** all CKM data. Rotate Y to positive diagonal form by real orthogonal changes. Write the bottom row of the rescaled matrix as z. Then F†F in these units is diag(r,m,t,0) plus z†z. Rank-one interlacing gives
$$ d\le r\le s\le m\le B\le t\le L. $$
Hence even the most generous electron value fails r≥d throughout every box if we enforce all three masses. Evaluating the characteristic polynomial at m leaves just one term in the rank-one expansion,
$$
 |z_\mu|^2=\frac{(m-d)(m-s)(B-m)(L-m)}{m(m-r)(t-m)}.
$$
Since the last row has squared norm at most L and r≥d, the fraction of its **light part** along the muon singular direction obeys
$$
 f_\mu=\frac{|b_\mu|^2}{\|b\|^2}
 \ge (1-s/m)\frac{B-m}{t-m}(1-m/L).
$$
For a circular coupling, real and imaginary vectors are orthogonal with equal lengths. Equivalently bbᵀ=0. This survives every real basis rotation. No real axis then carries more than half the weight, by projecting onto an orthonormal pair. More generally the reverse triangle inequality gives |bbᵀ|/‖b‖² ≥ 2fμ−1.

[Outward-rounded arithmetic](spectrum.py) gives **fμ > .5744** at the reference scale throughout the box, even for inverse L up to .000004 in the stated units (physical mass at least 870 GeV). Hence the normalized residual exceeds .1488. No CKM phase choice, rotation of the two planes or additional electron adjustment can repair this. At 10⁷ and 10⁹ GeV the lower bounds are .6928 and .5549. The 10¹² bound of .4222 leaves the question open. These are separate node tests.

In the leading large-L limit the exact minimum of fμ occurs at r=√(dsB/t) when this lies inside [d,s]. Indeed, putting D=dsB/(mt), the light fraction of the full row is 1−D/r by determinants. Minimizing the muon share maximizes (m−r)(r−D)/r, whose only variable terms are −r−mD/r. The optimum follows from AM–GM. The numerical checks verify the interval and which share is largest. At central matching the minimum share is .65435. The smallest possible circularity residual is .30869, attained by aligning the two smaller squared components opposite the largest. At 10¹² the three shares at this trial r are .03010, .48291, .48699. Their lengths form a triangle. [Explicit square roots](spectrum.log) realize zero residual and the down masses in the leading problem. This control does not fit CKM.

## An arbitrary row still fails if one up family stays isolated

Now release circularity. Require only that one up eigenvector k is an eigenvector of YYᵀ. Call its eigenvalue y, possibly r, m or t. Let the physical charged current have squared row weights wᵢ over all four columns. For a non-isolated eigenvalue a, the necessary secular equation is
$$
 0=\sum_{i=d,s,B}\tilde w_i\frac{y-\lambda_i}{a-\lambda_i},
 \qquad \tilde w_i\propto w_i(1-\lambda_i/L).
$$
Here the sum uses the three light eigenvalues. To derive it, put Q=aI−FF† and let C be the other two active directions' principal block of FF†. Expansion along row k gives det Q+(y−a)det Q_deleted=−|FF†_{k4}|² det(aI−C), where the modulus denotes the matrix element of the product. Divide by det Q when a=m or t, away from poles. The resolvent gives the four-term sum with raw weights. Multiply by L−a and add the vanishing first moment Σwᵢ(y−λᵢ) to eliminate the heavy column. An independent [exact determinant check](finite.py) fixes the minus sign. No small-mixing expansion enters this identity.

For y=m test f at a=t. For y=t test g at a=m. For y=r both equations must hold. Normalize the light weights. Eliminating y implies zero covariance of the two functions 1/(m−λ) and 1/(t−λ). Clearing denominators gives
$$
 K=\sum_{i<j}\tilde w_i\tilde w_j(\lambda_i-\lambda_j)^2(t-\lambda_k)(m-\lambda_k)=0,
$$
where k here denotes the omitted light column. The [independent enclosure](independent.py) admits an additional .1% relative uncertainty per normalized physical light weight about |Vᵢⱼ|². Inclusive of finite reweighting the relative allowance is .00101 since B<2. It also bounds the sum of the first two third-row weights directly. This is a current-extraction assumption. No new-physics CKM refit is made.

|Isolated up row|f throughout main box|g throughout main box|K lower bound|
|---|---:|---:|---:|
|1|positive|positive|1.24×10⁻⁸|
|2|below −.0000488|positive|2.75×10⁻⁶|
|3|negative|above .01269|2.69×10⁻⁶|

The hardest signs use 64 subdivisions of t, eliminating a dominant weight by normalization and bounding each rational term monotonically on its side of the pole. [Full log](independent.log). Thus all nine cases fail. This second test allows unrestricted contact strengths and phases. It is logically separate from the circularity bound.

## Constructive scale controls

At leading order H=V diag(d,s,B)V†=YYᵀ−xx†. Invert the isolated row by x=(yI−H)eₖ/√(y−Hₖₖ). A relative phase between the remaining rows makes the restored Hermitian block real. Factor it by real Cholesky Y and solve q=Y⁻¹x in the same phase convention. Then b=q†/√(1−q†q). [Reconstruction](spectrum.py) checks the complete Gram within relative 10⁻⁸. A generated solution at a different scale is a positive control.

* At the reference central values, isolating row 2 at the muon value predicts a tau Yukawa 1.14744 times the target. Isolating row 3 at the tau value gives a muon Yukawa 1.24590 times the target.
* 10⁷ fails all assignments. At 10⁹ rows 2 and 3 reopen along the specified signed error segment at 4.129 and 4.226 marginal errors. At 10¹² row 3 reopens at 4.934. The independent signs bracket these roots.
* Letting the matching scale float fits both larger masses centrally at log₁₀(M/GeV)=10.38216 or 10.42032. This spends the scale. The light singular values are still 13.66 and 11.59 times the electron target. These solutions require strongly noncircular rows. None restores the exact shared symmetry.

An independent threshold correction to Y, a physical misalignment of the isolated up direction, extra heavy rows or a new matching scale can alter these conclusions. The fit at a free scale cannot serve as a scale prediction.
