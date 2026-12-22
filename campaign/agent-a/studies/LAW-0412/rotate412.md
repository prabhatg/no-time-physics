# Independent rotating-vertex bound under all simultaneous stresses

The following argument does not use the interpolating charged points. Let $r_1\ge r_2\ge r_3$ be the current Takagi masses of a complex symmetric R, nonzero at initialization. Assume an absolutely continuous trajectory, the [frozen](freeze.md) bounds on C and Y, and the differential law

$$
R'=C^T R+RC-\alpha\,\mathcal B(R),\qquad
\mathcal B(X)=\sum_{ab}P_{ab}^T X P_{ba},\qquad
P_{ab}=Y_a^\dagger Y_b,\qquad
\alpha=4/(16\pi^2)^2 .
$$

Here C absorbs any tangent terms. Put $S=\sum_{a=1}^2\|Y_a\|^2\le1$ in spectral norm. The assumptions are envelope conditions. They are not automatic consequences of perturbativity. Instantaneously pass to a Takagi basis of R, with corresponding right rotations on Y. This is a constant basis choice for the right derivative. It does not require a smooth family of singular vectors.

## Bound on creation in the two-dimensional trailing plane

Use $Y_a=[u_a,V_a]$, splitting off the leading right direction. In nuclear norm, the trailing block of $\mathcal B(r_1 e_1 e_1^T)$ obeys

$$
\left\|\mathcal B(r_1 e_1 e_1^T)_{22}\right\|_*
\le r_1\sum_{ab}\|u_a^\dagger V_b\|\,\|u_b^\dagger V_a\|
\le r_1\sum_{ab}\|u_a^\dagger V_b\|^2 .
$$

Here subscript 22 denotes the entire last two by two block. Since $V_bV_b^\dagger\preceq\|Y_b\|^2 I-u_bu_b^\dagger$, the last sum is at most $Sn-\mathrm{tr}(G^2)$ with $G_{ab}=u_a^\dagger u_b$, $n=\mathrm{tr}\,G$. A two-vector Gram matrix satisfies $\mathrm{tr}(G^2)\ge n^2/2$, so the sum is bounded by $S^2/2$. This step is independent of phases, alignment and whether the two vertices rotate together. The coefficient 1/2 is sharp for the summed squares. The full map also satisfies $\|\mathcal B(X)\|_*\le S^2\|X\|_*$ and $\|\mathcal B(X)\|\le S^2\|X\|$ by submultiplicativity on either side.

## Derivative without a singular-vector denominator

Set $b=r_2+r_3$, $w=b/r_1$, and let $m,M$ be the extreme eigenvalues of the Hermitian part of C. By using just the first diagonal entry in the spectral norm, $r_1'\ge (2m-\alpha)r_1$ almost everywhere. In particular the denominator stays positive for finite integrable coefficients.

By the optimal rank-one approximation in nuclear norm, b is the distance to the rank-one cone. For a small positive step h, choose a rank-one approximant matching the new first column and row, with trailing block equal to their outer product divided by the new first diagonal. That trailing block is $O(h^2)$ at each differentiability point because the old off-diagonal entries vanish. Thus b after the step is bounded above by the nuclear norm of the new trailing block to first order. Its old diagonal block D is transported by the tangent contribution to $(I+h C_{22})^T D(I+h C_{22})+O(h^2)$, which costs at most $(1+2hM)b+o(h)$. The leading contribution to the crossed term is bounded above, and the remaining one costs at most $\alpha b$. Consequently

$$
b'\le 2Mb+\alpha(r_1/2+b),\qquad
w'\le 2(M-m)w+\alpha(1/2+2w).
$$

Using the weaker $1/2+2w+w^2$ also suffices. For the first possible crossing of $w=.01$ from zero, the integrated inequality would require

$$
.01\le 3\alpha\big(\ln(5.2\times10^9)+2\big)\, (.5+.02+.0001)<.00611 ,
$$

a contradiction. The same right bound holds at the endpoint.

## Full determinant

Let $s_i$ be the descending singular values of the six by six neutral block with zero left mass and Dirac block D, measured in GeV. The product equals $|\det D|^2$ by swapping the block columns. Weyl's additive bound gives $s_i\le r_i+117$ for the leading three. If $r_1\le R_*=9.22\times10^9$, the sum of the trailing three must satisfy

$$
|\det D|^2\le (R_*+117)\,(.00611R_*/2+117)^2\,\left((s_4+s_5+s_6)/3\right)^3.
$$

The LAW-0411 charged bounds give $|\det D|>96\times .229\times .00003482$ in GeV cubed. The implied sum exceeds .1284 eV even with the combined largest leading mass, two extra log units, and maximum allowed spread. The nominal ceiling for the leading mass yields an even stronger bound. The [rational check](rotate412.py) uses Machin's formula for π and a positive exponential series lower bound. The reported [decimal estimates](rotate412.log) are separate from the exact comparison. A 1 eV cap on each mass is too loose to exclude the full rotating envelope by this test alone.
