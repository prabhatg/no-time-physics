# The interacting mirror at intermediate coupling

[Exact scalar evaluation and approximation](mirror.py) · [Bounds and ranges](mirror.log) · [All approximation rows](approx.xz)

## Scope and outcome

Use the [mobile Wilson slab](../LAW-0298/dynamics.md) with even spatial periods at least four, zero background gauge field, 2m cells of depth and the [Spin(10) squares](../LAW-0301/pair.md) on every A and B orbital beyond m. Compare including B at m as well (cut on B) with leaving that B weak (complete cells). Use hopping units and $t_1=2$ for the first corner. The interaction scan is $g/t_1=1,\ldots,30$. Write $t=\sum_i(1-\cos k_i)$ and $s=\pm|\sin\mathbf k|$ with the Euclidean norm. All exact bounds are ground-state estimates on the full Fock space with a prescribed Hamiltonian. They depend on the inherited on-site spectrum and singlet symmetries.

At g=60 for the B cut and m≥2 the three t=2 corners retain at least **.4573** weight on the normalized weak profile in $|\omega|\le.1$. The adjacent single layer retains **.286** or more. At the complete-cell cut the opposite zero-momentum interface retains **.8304** or more. The first positive estimates on the integer grid occur at g/2=24 and 17 respectively. They are thresholds of the estimates. No phase transition follows.

## Derivation of the uniform estimate

For a strong orbital x let P project onto its unique local singlet and Q onto the complement. Resolve Q into odd and excited even projections. Write $H=gD_x+H_{\rm rest}+S_x$ where S is the hopping star. The 32 local fermions hop to orthogonal external combinations of squared norm $9+6/4+6/4+1=13$ from the Wilson, derivative and interlayer terms. For an outermost orbital fewer terms only help. Thus $\|S\|\le M=32\sqrt{13}$ by independent hopping pairs. The singlet has half occupation and no pairing, so $PS^2P\le C^2P$, $C=4\sqrt{13}$. Each external combination contributes its two complementary occupations with weight 1/2. Nearest same-species hopping on a single edge has the corresponding C equal to 2.

The product trial state of the singlet and rest ground state gives $H_{\rm rest}-E_0\ge0$. Since hopping flips local parity, projecting a ground vector Ω gives $9g e\le M o$ and $14.5g o\le C+M e$, where e and o are norms on the excited-even and odd subspaces. Use upper bounds
$$o_*=\frac{C}{14.5g-M^2/(9g)},\quad e_*=\frac{Mo_*}{9g},\quad q=o_*^2+e_*^2$$
when the denominator is positive. The [Lean inequality](Inverse.lean) checks the scalar elimination.

For any normalized on-site annihilator b put $X=[b,P]$, $Y=[S,X]=[b,[S,P]]$. The second identity follows since $[S,b]$ acts only on other orbitals. A single excitation of the singlet has energy 14.5 in D units, so $[D,X]=14.5(b-QbQ)$. The column norm of O here is the square root of $\langle\{O^\dagger,O\}\rangle$. For normalized Fourier sums, X has column norm at most 1 and QbQ at most $\sqrt q$, by disjoint anticommutation and contraction of the two local blocks of b.

To bound the Fourier sum of Y, $\|[S,P]\|\le C$ gives $\|Y\|\le2C$. Half occupation and zero pairing give $PYP=0$ and $YP=Q b S P$, with the adjoint formula using $b^\dagger$. These outputs are excited even. Their squared norms on the singlet input sum to at most $C^2$ by canonical anticommutation. The diagonal part of the squared column norm is bounded by $C^2(1+2\sqrt{2q})^2$.

For distinct centers write $T=\{Y_x^\dagger,Y_y\}$. Its norm is at most $8C^2$. At distance beyond two it vanishes. Remove from the y star any hop to x. The remaining term in T and its adjoint acting on $P_x$ have norm at most $4C^2$ and land in the excited-even subspace at x. Indeed the y operator then acts away from x, and each product costs at most $C\cdot2C$. The removed part exists for at most six nearest neighbors. It has one odd field at x and lands in the odd subspace from P. Each of the two product bounds is at most $4C\cdot2$ or $2C\cdot2$ respectively. The same estimates hold for the adjoint. Thus the P–P block vanishes and the Q–Q block costs at most $8C^2q$. Summing both off-diagonal blocks over at most 24 neighbors gives
$$Y_*^2=C^2\{(1+2\sqrt{2q})^2+24(8e_*+8q)+144o_*/C\}.$$

For the B cut choose the normalized A profile $w_j=t^{j-1}/\sqrt{\sum_{i=0}^{m-1}t^{2i}}$, $a=\sum w_j A_j$, and $c_m=tw_m$. Then $[H,a]=-sa-c_m b$ at the strong B interface. The dressed $a+c_m X/(14.5g)$ has residual bounded by $c_m[\sqrt q+(Y_*+|s|)/(14.5g)]$ at the target frequency. Projecting outside the window and undoing the dressing gives the upper bound on the square root of escaped weight
$$\frac{c_m}{14.5g}+\frac{c_m}{.1-|s|}\left(\sqrt q+\frac{Y_*+|s|}{14.5g}\right).$$
Use $c_m\le t^2/\sqrt{1+t^2}$ for m≥2. At the complete cut use $B_m(0)$ and the strong $A_{m+1}$ with coupling modulus one, absorbing a sign into b. No thermodynamic extrapolation enters.

**Independent detector.** At the B cut, use the free rectangular hopping matrix W with columns $t e_j-e_{j+1}$, $j<m$. Frequency by frequency the remaining weak B equations give $W^\dagger A=(\omega+s)B$ with the signed spectral convention. W has smallest singular value at least t−1. Projection of the last basis vector perpendicular to w has norm at most 1/t. Hence
$$\sqrt{\mu_{A_m}}\ge w_m\sqrt{\mu_a}-(.1+|s|)/[t(t-1)]$$
on the window, using the total canonical weight of a single normalized weak B combination. In the three cubes of half-width .01 about the first corners, $|s|\le.017321$ and $1.9998\le t\le2.0001$. At g=60 the profile retains over .206 and the single-layer detector over .111. This yields more than $6.38\times10^{-7}$ integrated profile weight per spatial site over both helicities and 16 flavors in the large periodic limit.

At a corner the [exact inverse moment identity](../LAW-0301/slab.md) is $\mu_a=\mu_a(\{0\})+c_m^2\int_{0<|\omega|\le.1}\omega^{-2}d\mu_b$. In the absence of a zero atom the low inverse moment exceeds .1429 at g=60 and t=2. A zero atom itself supplies low response. Bounds for t=4 and 6 remain uninformative in this grid. This is a finite-window result, with no proof of an exact zero or confinement.

## Separate numerical approximation

Represent each strong orbital's isolated singlet Green function by self-energy $(14.5g)^2/z$, realized by a zero-energy auxiliary orbital. Keep mobile hopping exactly in each helicity and ignore nonlocal self-energy and vertex corrections. Scan cubic L=4,8,16,32,64,128 and m=2,4,8,16,24,32 in pairs. Evaluate all seven corners by cubic symmetry with multiplicities 3,3,1 for t=2,4,6, the origin and one axial momentum $2\pi/L$. This is a block calculation on a translation-invariant lattice, not full interacting diagonalization.

The compressed rows give L, m, g/2, complete-cut flag, t (−1 for axial), adjacent weight, profile or adjacent weight, cap weight, full and low cap inverse second moments excluding frequencies below $10^{-8}$. For the axial row only the first weight is used, at A₁ within 10% of free energy. At the B cut the zero atom has profile weight $1/(1+c_m^2/(14.5g)^2)$, checked numerically. The low inverse moment alone is zero. Across the scan adjacent weight at t=2 stays above .747. Complete cells suppress all wrong corners in the approximation but the opposite origin interface has weight above .9988. The minimum target weight rises from zero at L=4 to .99999855 at 128. No scanned coupling removes both unwanted responses in this approximation. Resolving the low-coupling interacting regime requires correlations across the mirror half.
