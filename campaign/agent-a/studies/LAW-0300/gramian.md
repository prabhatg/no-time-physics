# A lower bound from a one-particle matrix

**Exploratory analytical corollaries** of the [paired-Slater proof](cylinder.md), with the same notation and unit transfer interval.

## Other spin structures

Common periodic or antiperiodic signs on the three spatial cycles preserve spin reversal J. The allowed momenta in each antiperiodic direction are $(2j+1)\pi/L$ for period L. If at least one cycle is antiperiodic, zero momentum is absent. Then $t(k)>0$ everywhere, $m=4NV$, and no modes are removed. The spanning argument and all subsequent steps apply verbatim. Thus for the original cap at every finite $g>0$ **each nontrivial spin structure has a unique ground state on the entire Fock space**. For the fully periodic structure the exact free $A_1(0)$ multiplies the ground degeneracy by $2^{32}$ before that factor is removed. Comparing degeneracies alone does not compare energies or determine the twist free energy. The boundary signs are prescribed, with no sum over dynamical connections here.

## An explicit bound for any of these boxes

On the interacting one-particle space, let $P_B$ project onto the cap orbitals of both spins. Split the first half of a unit time interval into $m/2$ intervals $I_j$ of length $1/m$. Define
$$
\delta=\min_j\lambda_{\min}\!\left(\int_{I_j} e^{-sW}P_B e^{-sW}\,ds\right)>0,\qquad
b=g\,\delta^{16}(m/V)^{15},\qquad
c_* = \min(1,b^{m/2}).
$$
Strict positivity follows from the cap spanning property. The matrix integral can be evaluated in the W eigenbasis by integrating scalar exponentials.

For a normalized paired Slater with occupied projector P of rank $2r>0$, a conjugated annihilation pair at x and s multiplies the norm by a factor
$p=\|P e^{-sW}e_{B_N,x,\uparrow}\|^2$
in the sense that the resulting vector has norm p, which may exceed one. Its partner projects orthogonally with equal norm. Hence $\sum_x\int_{I_j}p\,ds\ge r\delta$, by taking half the trace of P times the matrix integral. Convexity gives
$$
g\sum_x\int_{I_j} p^{16}\,ds\ge g(r\delta)^{16}(m/V)^{15}\ge b .
$$
Use one pair in each of the first r intervals, normalizing the remaining Slater after each nonzero contraction. The bound is independent of that Slater, so successive integration gives at least $b^r$ in the powered vacuum amplitude. Moving the free intervals to the left costs no extra factor because the final vacuum has free energy zero. The empty word contributes one on v. This proves $c\ge c_*$ for the constant in the trace comparison. On the fully occupied Slater this construction in a half interval gives at least $b^{m/2}$. Combining with the adjoint construction in the preceding half interval gives a vacuum projector contribution at least $b^m$.

Write $R=16m\|W\|+gV\ge\|H\|$ after discarding constants. Each local determinant flip has norm one. One may therefore subtract
$\epsilon=\frac12\min(b^m,e^{-R})$
and retain both the positive word measure and positive definiteness. Let $\lambda,\lambda_2$ denote the two largest eigenvalues of S, and $\lambda'$ the largest of $S'$ with spectral projection P'. The trace comparison gives
$$
\|P'v^{\otimes16}\|^2\ge c_*^2 d^{-16}(\lambda')^{-2}.
$$
Use the normalized projection as a trial vector for S, and interlace under the rank-one subtraction. Then $\lambda_2\le\lambda'$ and $\lambda-\lambda'\ge\epsilon\|P'v^{\otimes16}\|^2$. Consequently
$$
\boxed{\Delta=\log(\lambda/\lambda_2)\ge
\epsilon c_*^2 d^{-16}e^{-3R}>0.}
$$
For decoupled zero-momentum dimers, take the minimum of this bound and their unit excitation cost when restoring them. The estimate is extremely small. It controls the unrestricted finite Fock spectrum after the stated free factors are treated, with no useful thermodynamic scale implied.
