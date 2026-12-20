# A vacuum bound from a local spectral measurement

[Protocol](protocol.md) · [Evaluator](cycle.py) · [Checks](checks.md) · [All 384 disorder trials](trials.csv) · [Interaction challenge](soft.md)

## What is shared?

Use the same volume, curvature and excitation responses as in [the action](volume.md). Here is a competing mechanism at the level of the determinant. Twists and deconstruction have precedent in [Arkani-Hamed, Cohen and Georgi](https://arxiv.org/abs/hep-th/0109082) and [four-dimensional realizations](https://arxiv.org/abs/1406.4880). No priority claim is made. The useful question is whether unknown nonuniform couplings can erase a joint bound on the gap and vacuum response.

Take n≥3 chiral pairs with opposite global charges and local superpotential terms $\sqrt{k_i}T_i(Q_{i+1}-Q_i)$. Use positive site kinetic weights $w_i$ for Q, unit weights for T and $r_i=1/k_i$. In the free action define $A_\theta=\mathrm{diag}(\sqrt k)D_\theta\mathrm{diag}(w^{-1/2})$ where D takes forward differences with phase $e^{i\theta}$ on the closing link. Use squared masses $B_\pi=A_\pi^\dagger A_\pi$ and the isospectral partner $A_\pi A_\pi^\dagger$ for two complex scalar sets. Pair the Weyls into Dirac masses from $A_0$. This assigns the discrete relative twist as an input. Sign changes of local fields move the seam. They cannot remove its product. There is no assumed global unbroken supersymmetry.

Let $S=\sum r_i,\ W=\sum w_i,\ L^2=SW$. For Euclidean p>0 define Δ as the trace of the ordered product of cells
$$
U(r_i)V(p^2w_i)=
\begin{pmatrix}1&r_i\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\p^2w_i&1\end{pmatrix},
$$
with later cells multiplying on the left. The lower shear adds the shunt current to the incoming current and the upper shear advances the field. Every cell has unit determinant. An eigenmode with the boundary phase requires $\Delta=2\cos\theta$. In the determinant expansion only the two oriented cycles carry a net phase. Their sum is $-2\cos\theta\prod k_i/w_i$. This fixes the coefficient of the boundary condition and yields
$$
\det(p^2+B_\theta)=\left(\prod_i k_i/w_i\right)(\Delta-2\cos\theta),\qquad
\Delta-2=p^2L^2+O(p^4).
$$
Equivalently one may continue the seam variable to the two real reciprocal transfer eigenvalues, where the determinant vanishes. The linear term follows by inserting one lower shear into the product. All coefficients of $\Delta-2$ are positive.

The difference between monic characteristic polynomials is constant. Expanding their log ratio at infinity proves equality of signed squared-mass moments through order n−1. This is weaker than the per-mass balance needed for exact cancellation under arbitrary profiles. A uniform scalar-only squared-mass offset d shifts the first trace by nd per matrix, restoring quadratic UV sensitivity. With two complex bosons and one Dirac fermion per site, the one-loop response relative to equal twists and common counterterms is

$$
\rho=2\int\frac{d^4p}{(2\pi)^4}\log\frac{\Delta+2}{\Delta-2}
=\frac{1}{4\pi^2}\int_0^\infty p^3\log(1+4/(\Delta-2))\,dp .
$$

The IR logarithm is integrable and the UV scaling is $p^{3-2n}$. The formula extends the free field to infinite momentum. A physical cutoff requires negligible tails or matching. This does not eliminate an independent absolute vacuum term. At high cutoff this ring contributes $n(6-24\xi)$ to C. The [finite-cutoff test](cycle.log) weights each eigenvalue individually. Real quanta still have positive excitation energies.

## Sharp comparison at fixed L

Rescale the current coordinate by $S/(pL)$. The shear parameters become $x_i=pLr_i/S,\ y_i=pLw_i/W$. A shear of positive size a has largest singular value $s=\exp(\operatorname{asinh}(a/2))$ since $s-1/s=a$. For its norm bound the remaining square is $(s^2-1)(X-Y/s)^2$. The transfer product has positive reciprocal eigenvalues. The log of the larger is at most the sum of the log norms, at most $2n\operatorname{asinh}(pL/2n)$ by strict concavity with the two sums fixed. Equal shears attain it because each pair is a symmetric positive matrix with common principal eigenvector. Thus

$$
\Delta\le 2\cosh(2n\operatorname{asinh}(pL/2n)),\qquad
\rho L^4\ge F_n=\frac6{\pi^2}\sum_{\text{odd }m\ge1}
\frac1{m(m^2-4/n^2)(m^2-1/n^2)}.
$$

Indeed put $x=pL=2n\sinh(t/2n)$. Then $x^3dx=n^3(\sinh(2t/n)-2\sinh(t/n))dt$. The uniform logarithm is $4\sum_{m\ {\rm odd}}e^{-mt}/m$. Integrate positive terms to obtain the sum. $F_n$ decreases strictly to $93\zeta(5)/(16\pi^2)=.610677219860\ldots$. There is no finite upper bound at fixed L. Concentrating all r into one edge gives $\Delta-2\to(pL)^2$ pointwise and a divergent limiting integral, so Fatou's lemma applies. Uniformity is a constrained minimum if S and W are both held fixed. Enforcing those constraints adds global physics and still leaves a free scale.

## A clock and an independent internal ruler

Let m₀ denote the lightest twisted scalar mass. The logarithmic derivative at zero gives $\mathrm{tr}\, B_\pi^{-1}=L^2/4$. More than one positive eigenvalue contributes, so $m_0L>2$. For the opposite bound try the unit-modulus field with phase increasing by $\pi a_i$ on each edge, $a_i=r_i/S$, in the generalized Rayleigh quotient. Then

$$
m_0^2 L^2\le\sum_i \frac{2(1-\cos \pi a_i)}{a_i}\le 4n^2\sin^2(\pi/2n).
$$

For the summand f, $(a^3 f'')'=-2\pi^3a^2\sin(\pi a)<0$ with zero initial value for $a^3 f''$. Jensen gives the last inequality. Uniform weights attain both the finite-n upper mass bound and lower vacuum bound. Thus, independent of disorder,

$$
\boxed{\rho \ \ge\ \frac{F_n m_0^4}{[2n\sin(\pi/2n)]^4}
\ >\ \frac{93\zeta(5)}{16\pi^6}m_0^4.}
$$

If this positive difference saturates $2.5186\,10^{-11}$ eV⁴ without compensation in **ordinary gravitating** vacuum, $m_0<7.962$ meV and $L>77.866$ μm after conversion with ℏc. Three uniform pairs give 6.377 meV and 92.84 μm. These are conditional exclusion targets. They do not follow in the fixed-volume branch. L is a response scale, with no identification as a spatial dimension. A local pole must have observable residue or be sought at other sites.

Define $G_\theta=(p^2+B_\theta)^{-1}$. Deleting any site breaks the cycle, so its diagonal cofactor is phase independent. Therefore at **each site**
$$
G_{0,ii}/G_{\pi,ii}=(\Delta+2)/(\Delta-2),\qquad
z_i=\lim_{p\to0}p^2G_{0,ii}=w_i/W,\qquad
4G_{\pi,ii}(0)/z_i=L^2 .
$$
The periodic channel is the propagator coefficient after dividing out the fermion momentum numerator. Use calibrated two-point spectroscopy, not a fermion count divided by a scalar count. Unknown relative gain can be removed in the ideal high-p limit where both coefficients approach $1/p^2$. Finite bandwidth measures only the corresponding positive partial integral. The static measurement plus the bound still works. An independent spatial probe could measure a normalized Yukawa profile $\sum_j |u_{ij}|^2 e^{-m_j R}/(4\pi R)$ with calibrated sources in a background 3-space. Inferring the gap from a temporal transition or its recoil pair does not determine this spatial coordinate.

The normalized static cross response for i<j is $1-2\sum_{i\le h<j}r_h/S$. A unit current source in the antiperiodic chain splits with magnitude 1/2 along the two directions. Voltage is linear in accumulated resistance from $S/4$ to its negative. Canonical site factors cancel in this ratio. Adjacent responses identify relative resistances, given the seam convention. [Two four-site rivals](checks.md) share the entire twisted polynomial $s^4+8\sqrt2s^3+32s^2+16\sqrt2s+2(1-\cos\theta)$ by direct expansion at unit site weights. Their stiffness lists are $(a,a,1/a,1/a)$ and $(\sqrt{3b},\sqrt{3/b},\sqrt{b/3},1/\sqrt{3b})$ with $a=1+\sqrt2,\ b=2+\sqrt3$. Paired spectra do not reconstruct even this internal geometry. The absolute dynamical reading at $s=1$ differs by .00729, requiring total Gaussian error below .00259 for the stated power design. Unknown gain or field mixing can defeat that test.

## Let a link move

Promote one coefficient to $\sqrt k+\lambda X$ with a neutral chiral X and vanishing classical potential along X at Q=T=0. With consistent local signs the one-loop result there replaces k by $g=|\sqrt k+\lambda X|^2$. Since $\Delta-2$ is positive and affine increasing in $1/g$, the energy increases strictly with g. At the uniform point with $X=(x+iy)/\sqrt2$ and real λ, cyclic symmetry and homogeneity give $\partial_x\rho=2\sqrt2\lambda\rho/(n\sqrt k)$. The link opens unless stabilized. For n=3 and the other two links k, unit site weights, the determinant difference is $4gk^2$ and the periodic determinant at g=0 is $s(s+k)(s+3k)$. Integration gives $\partial_g\rho|_0=k\log 3/(4\pi^2)$, a positive mass squared for X after multiplying by $|\lambda|^2$. This vanishing one-loop energy leaves a nonzero interaction across the cut. The [two-loop challenge](soft.md) tests that distinction.

A freely varying common charge phase φ replaces 2 by $2\cos\phi$ in both signs of the log ratio. The positive value at zero is a maximum. The sign reverses at π. A fundamental SU(3) center phase also lowers this contribution. A fixed discrete twist, stabilization of the links and control of common phases all matter. There is no derived chiral gauge theory, nuclear binding law or cancellation of visible vacuum thresholds.
