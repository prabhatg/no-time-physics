# LAW-0411 independent mathematical attack

I received the block matrix, the proposed rank-one inference and the LAW-0410 register. I used no primary LAW-0411 implementation, running, fitted samples or neutrino likelihood. [Independent arithmetic](rank411.py) uses SymPy. Run `python rank411.py` and compare [the log](rank411.log). The proofs below are analytical. The script checks the finite witnesses and polynomial identities.

## Revision required on exact pairs

Let $M=\begin{pmatrix}L&D\\D^T&R\end{pmatrix}$ be complex symmetric in canonical active and sterile bases, with $d_i=\sigma_i(D)$, $r_i=\sigma_i(R)$ and singular values always descending. Use Takagi masses. A rank-one $R$ need not leave **any** exact Dirac pair.

For real $D=\mathrm{diag}(3,2,1)$, $L=0$, $R=t\mathbf1\mathbf1^T$ with $\mathbf1=(1,1,1)^T$ and $t>0$, the characteristic polynomial is $p=q-tq'/2$, $q=(x^2-9)(x^2-4)(x^2-1)$. This follows by the rank-one determinant formula. No opposite eigenvalues can occur since that requires $q=q'=0$. All roots are simple since $q'/q$ has strictly negative derivative between its real poles and no pole is a root of $p$. Thus even arbitrarily high $t$ permits six distinct masses. The script checks the squared spectrum at $t=1,10^9$.

For $L=0$ the unperturbed singular values are $d_1,d_1,d_2,d_2,d_3,d_3$. Intersecting each top subspace with the perturbation kernel loses at most one dimension. Thus $\sigma_3(M)\ge d_2$ and $\sigma_5(M)\ge d_3$ at rank one. These inequalities alone do not imply three light active neutrinos are absent when $d_3$ is tiny.

## What fails irrespective of the left block

Take $R=R_1+E$ with $\operatorname{rank}R_1\le1$, $\|E\|=r_2$ by truncation. Let $P$ project orthogonally onto $\ker R_1^\dagger$. Write the columns for masses at most $\epsilon$ as $U_\ell=(A^T,S^T)^T$ with $U_\ell^\dagger U_\ell=I$ and $MU_\ell=\bar U_\ell m$. The lower block gives

$$P D^T A=P\bar S m-P E S,\qquad \|P D^T A\|\le\epsilon+r_2.$$

For each right singular vector $w_i$ of $P D^T$ with positive singular value $q_i$, this gives $\|w_i^\dagger A\|^2\le\min(1,(\epsilon+r_2)^2/q_i^2)$. Here $q_1\ge d_2$ and $q_2\ge d_3$, since the discarded map has rank at most one. Therefore

$$\mathrm{tr}(AA^\dagger)\le1+\min(1,(\epsilon+r_2)^2/d_2^2)+\min(1,(\epsilon+r_2)^2/d_3^2),$$

taking a zero denominator as a trivial cap of one. In particular at rank one at least one normalized weak combination has light content at most $(\epsilon/d_2)^2$. This holds with arbitrarily large type-II $L$, even when all light columns are included and even when $D$ is singular with $d_2>0$. For nonzero $d_3$ the upper equation bounds $\|S\|\le(\epsilon+\|L\|)/d_3$. Replace $r_2$ in the numerator by $r_2\min(1,(\epsilon+\|L\|)/d_3)$ if stronger. This test concerns weak weight below a specified mass cutoff. A rate for a particular source requires its phase space and mixing weights.

Example with three light states below $1/10$ in common units: $L=0$, $D=\mathrm{diag}(3,2,1/100)$, $R=\mathrm{diag}(100,0,0)$. The light states are a mostly active state of mass $(\sqrt{10036}-100)/2$ and a pair of mass $1/100$ sharing one active direction. The second flavor is wholly heavy. Thus counting light columns would miss the failure.

## Sharp perturbation tests with a small left block

Define $T(a,b,e)$ to be the least singular value of the triangular matrix with rows $(a,e)$ and $(0,b)$. For $L=0$,

$$\sigma_4(M)\ge\max\{T(d_1,d_3,r_1),T(d_2,d_2,r_1),T(d_2,d_3,r_2),T(d_3,d_3,r_3)\}.$$

For each triple $(i,j,k)$ shown, take the top $i$ input directions of $D^T$ for the active vector $u$, and the top $j$ input directions of $D$ intersected with the bottom $4-k$ input directions of $R$ for the sterile vector $v$. The direct sum has dimension at least $i+j-k+1=4$. For $y=M(u,v)$,

$$d_j\|v\|\le\|y_A\|,\qquad d_i\|u\|\le\|y_S\|+r_k\|v\|.$$

Successive substitution bounds the input norm by the inverse triangular norm times the output norm (signs removed by diagonal reflections). Min-max proves the bound, trivial when either diagonal vanishes. General $L$ can lower this bound by at most $\|L\|$. Thus three states of mass at most $\epsilon$ require, with $h=\epsilon+\|L\|>0$ below both diagonals,

$$r_k\ge\sqrt{(d_i^2-h^2)(d_j^2-h^2)}/h.$$

For instance $T(d_2,d_2,r_1)=2d_2^2/(\sqrt{r_1^2+4d_2^2}+r_1)$. Illustratively $d_2=.3147$ GeV, $r_1=5.14\times10^8$ GeV gives $0.1926772$ eV before left corrections. This does not identify a breaking scale with a Majorana mass or transfer a cosmological likelihood. All quantities must refer to one scale.

The $r_2$ inequality is sharp. With $D=\mathrm{diag}(3,2,1)$, $R_{11}=20$, $R_{23}=R_{32}=\sqrt{45}/2$, all other entries and $L$ zero, the signed eigenvalues are $\pm4,\pm1/2,10\pm\sqrt{109}$. The fourth mass is $1/2$. At zero off-diagonal perturbation the fourth mass is 1. For $D=\mathrm{diag}(2,2,1)$ and $R=10 I$ the equal-diagonal $r_1$ inequality saturates too.

**Scope-limiting rival.** Keep $D=\mathrm{diag}(3,2,1)$, $L=0$ and the leading sterile mass 100. Replacing $R=\mathrm{diag}(100,0,0)$ by $100 I$ restores three mostly active masses below $1/10$, each $(\sqrt{10000+4d_i^2}-100)/2$. Thus the missing input is the subleading Majorana structure. An independent active-weight measurement discriminates these examples. This rival releases the rank constraint and makes no fit claim.
