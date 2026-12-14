# The mixed F equations and local stability

Use the zero-based LAW-0146 invariant bundle coordinates $s_i$ and take $TX_z$ as reference at each complex structure $z$. Work in the classical large-radius singlet sector, with charged fields zero and no additional superpotential. The mixed holomorphic Chern–Simons cubic in this frame is

$$
W_{zss}=\tfrac{C}{2}\sum_I z^I s^T K_I s = C z_\perp q(s),\qquad
(K_I)_{ij}=\operatorname{Tr}_{\rm Serre}\left(a_i\smile (\partial_I d_{\rm End})a_j\right).
$$

$C$ absorbs the common normalization of the residue, quotient and action. The variation of the pairing contributes zero on these closed representatives. The pure bundle cubic vanishes by the invariant polarized obstruction calculation in LAW-0146.

[The script](fterms.py) uses the LAW-0146 resolution and differentiates both the Koszul equations and the Euler-compatible Jacobian. It checks closure, evaluates the complementary top Čech residue with graded trace and checks symmetry exactly. Run `PYTHONPATH=. python physics/fterms.py` from the LAW-0146 source directory. [Raw matrices and tests](fterms.log) give eight zero matrices in the chosen cubic representatives and one rank-eight matrix for the missing bilinear coefficient. These are representatives modulo coordinate and equation changes, so nine independent tests downstairs. The two polynomials are

$$
\begin{aligned}
0111\quad (x_0y_0):\quad q &=-2s_{16}s_{23}+s_{17}s_{22}+s_{15}s_{24}+s_{21}s_{25}-s_{24}s_{25},\\
1110\quad (x_3y_3):\quad q &=-2s_{15}s_{20}-2s_{16}s_{21}+s_{14}s_{22}+s_{19}s_{23}-s_{22}s_{23}.
\end{aligned}
$$

At $W=0$, the supergravity covariant derivatives reduce to ordinary derivatives. **Differentiate before setting fields to zero.** Through quadratic order the mixed contribution gives

$$
D_{s_i}W=Cz_\perp(K_\perp s)_i,\qquad
D_{z_\perp}W=Cq(s),\qquad D_{z_\parallel}W=0 .
$$

For $s_{16}=t$ alone at 0111, $D_{s_{23}}W=-2Ct z_\perp$. The transverse complex modulus and $s_{23}$ have a bilinear coupling at order $t$. Its physical mass needs kinetic metrics. All five supports in the handoff restrict $q$ identically to zero, including arbitrary coefficients on each individual support. The mixed block has rank one for each listed unit-entry vector. Thus those rays pass the reciprocal $D_zW$ test at this order. Directions in the radical need separate treatment. As a control, the earlier 1110 trial with unit entries at 12,16,17,21,22,23 gives $q=-3$ and already fails this test. A fixed-geometry bundle Maurer–Cartan solution alone would miss it. Higher terms can alter the coupled locus. No vacuum value of $t$ follows.

For the physical framework see [Anderson et al., equations 4.31–4.35](https://arxiv.org/pdf/1107.5076#page=21) for both kinds of derivatives in a different extension model, and [de la Ossa, Hardy and Svanes, sections 3–4](https://arxiv.org/pdf/1509.08724) for the heterotic superpotential and D equations.

## Why a strict ray gives an actual local bundle

This step uses a **convergent** Maurer–Cartan cochain $A(t)$ with $A(0)=0$, in particular any verified strict ray $A=t a$. Augment the Koszul algebra to $\mathcal O_X$ by restricting to $X$ and killing its exterior generators. This is multiplicative and commutes with the differential since the three equations vanish there. The free graded module reduces to the tangent monad $M$ with differential $d_M$. Write $A$ also for its image in the two ordered Čech covers.

* At vertex $v$, the equation says $d_v^2=0$ for $d_v=d_M+A_v$. The two outer maps are injective and surjective respectively at zero. Retaining these ranks gives a locally free middle cohomology of rank $8-2-3=3$.
* On each horizontal or vertical edge $v<w$, the equation reads $d_v g_{vw}=g_{vw}d_w$ with $g_{vw}=1+A_{vw}$. On an ordered triangular face, $g_{vw}g_{wu}-g_{vu}=-(d_v A_{vwu}+A_{vwu}d_u)$. On a mixed square the signed difference of the two paths is likewise null-homotopic. These follow by Čech degrees zero, one and two, using the sign from interchanging the two covers. On middle cohomology the path equalities are exact.
* Shrink the product charts to $|x_i|>\|x\|/3$, $|y_j|>\|y\|/3$ with Euclidean norms. They still cover and their closures lie inside the original charts. Compactness and finiteness give one small disk on which the outer ranks persist and all edge maps remain invertible. Use inverses for reversed edges. Every overlap of two product charts also lies in both intermediate charts, so triangle and square identities give ordinary transition cocycles. The shrinkage and cochains are group invariant, giving equivariant gluing and descent.

Thus a strict polynomial solution supplies an analytic bundle germ with the specified tangent. This proof also works for a verified finite polynomial correction solving the full equation. It does not promote a truncated jet or an arbitrary formal series to such a germ.

## What stability decides

On the smooth strict Calabi–Yau cover, the Ricci-flat tangent connection is irreducible Hermitian Yang–Mills, so $TX$ is slope-stable at fixed invariant polarization. A destabilizing subsheaf downstairs would pull back to one upstairs. Stability is open in a genuine holomorphic family of locally free bundles. Consequently any sufficiently small such equivariant deformation retains slope zero and admits an HYM metric by Donaldson–Uhlenbeck–Yau, solving $J^2\wedge F=0$. The determinant stays trivial since $H^1(\mathcal O)=0$. The bundle singlets contribute no charged VEV to the semisimple visible gauge D terms. A flat Wilson line adds no curvature. See [García-Fernández, Lectures on the Strominger system](https://math.uni.lu/geoquant/vol24.pdf#page=31).

The resulting stability statement for strict rays is local. We have no quantitative radius that certifies stability at the three rational samples. With an actual stable bundle, $c_1=0$, $c_2(E)=c_2(X)$ and strict $SU(3)$ holonomy, [Andreas and García-Fernández, Theorem 3.1](https://arxiv.org/pdf/1008.1018#page=5) also supplies large-radius solutions of their Strominger system allowing metric and connection corrections. That existence theorem does not specify a fixed flux sector, other sources, quantum corrections or the global four-dimensional vacuum.

## When transferred ranks measure the germ

For these polynomial cochains work modulo $t^n$ on the original affine charts. Edge invertibility and the outer ranks persist by nilpotence. Filter the twisted module by Čech degree. On each overlap the vertex differential reduces by Koszul augmentation to the deformed local monad, a quasi-isomorphism by filtering by powers of $t$ and using the original resolution on the graded pieces. Thus the first page has just the middle row. Its differential uses precisely the edge maps above and computes ordinary cohomology of the glued bundle. [Serre's comparison theorem](https://numdam.org/articles/10.5802/aif.59/) on projective $X$ identifies these finite jets with the analytic ones.

For projection $p$ to the small disk, let $M_j=(R^jp_* E)_0$, finite over $\mathbb C\{t\}$ by [Grauert's theorem](https://pmihes.centre-mersenne.org/articles/10.1007/BF02684746/). Multiplication by $t^n$ gives
$$
0\to M_j/t^nM_j\to H^j(X,E/t^nE)\to M_{j+1}[t^n]\to 0.
$$
The middle dimension is $n\,\mathrm{rank}(M_j)+O(1)$ by bounded torsion. Away from zero on a sufficiently small disk, these direct images are locally free, giving that rank as the fiber dimension by the same sequence with a local parameter. A valid finite free transfer over $\mathbb C[[t]]$ has the same jet dimensions, hence the same generic ranks over $\mathbb C((t))$. This holds character by character. Isolated finite sample ranks alone do not establish the generic ranks.
