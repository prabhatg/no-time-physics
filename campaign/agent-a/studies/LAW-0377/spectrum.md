# Recovering a retarded response from symmetric vacuum records

[Design](spectrumplan.md) · [Exact ranks and 256-bit Arb checks](spectrum.py) · [Output](spectrum.log) · [Earlier six-event reader](../LAW-0376/sj.md)

**Result.** Given the oriented finite order, a selected path rule and the complete matrix of symmetric Sorkin–Johnston (SJ) two-point records, the retarded response ratios generically follow by solving linear equations. This holds at arbitrary order size. Strict causal support and equal positive links alone permit different answers, even for exactly identical symmetric data.

## What is measured and what is supplied

Work on a fixed finite, naturally labelled order with the counting inner product and the whole system in the SJ state. A real strictly retarded K has upper entries for motion from i to j. Write $X=K-K^T$, $H=iX$, $W=H_+$. The symmetric observation with unknown common gain h>0 is

$$
S=2h\operatorname{Re}W=h\sqrt{-X^2},\qquad B=S^2=-h^2 X^2.
$$

The square is a matrix product. The full complex W would give X immediately. The symmetric data lose the choice of skew square root. On each two-dimensional positive eigenspace of B one may choose either orientation of the rotation. In larger repeated eigenspaces continuous freedoms are possible. A skew matrix vanishes on the kernel of its square by its norm identity.

For admissible real skew generators $E_j$ solve
$$
\sum_j q_j [B,E_j]=0.
$$
The true X lies in the null space whenever it belongs to the specified span. If the nullity is one, all ratios among nonzero coefficients are determined. A link set to one fixes the representative. A larger nullity is inconclusive without checking the nonlinear square constraint. This is a necessary commutation equation, so a false state could still satisfy it. An additional test is whether $-X^2$ is proportional to B. A common offset $S\mapsto S+\lambda I$, $\lambda\ge0$, preserves the commutation certificate exactly because squaring on this shifted positive spectrum keeps all eigenspaces and multiplicities. It generally spoils the proportionality check. Subtract or estimate the offset before using that check.

## Why a path family works at any finite size

This argument was developed after the census. Supply $T=C$ (strict precedence) or $T=L$ (links). Let m be the number of edges in a longest chain, with $m\ge2$. Use $E_j=T^j-(T^j)^T$ for $1\le j\le m$. These are independent since the powers of a nilpotent of index m+1 are independent up through m and the upper triangle is preserved. Allow arbitrary coefficients to the reader. For the generator take
$$
X(u)=\sum_{j=1}^m u^{j-1} E_j .
$$
A common normalization has been absorbed in h. **All response ratios are determined for all but at most $2(m-1)^2$ real values of u.** This bound concerns possible failures of the linear certificate. It need not be attained.

To prove it, set h=1 and take a longest chain $v_0,\ldots,v_m$. The coefficient of $u^{2m-2}$ in B is $M=-E_m^2$. Every m-step path starts at a minimal event and ends at a maximal one. Thus M consists of two nonnegative Gram blocks on possible origins and endpoints, with every interior chain column zero. Its origin diagonal at $v_0$ is positive.

Take the square minor of the linear system with rows $(v_0,v_i)$ for $1\le i<m$ and columns $1\le j<m$. The top coefficient of entry i,j is
$$
[M,E_j]_{v_0 v_i}=\sum_{p\ {\rm origin}} M_{v_0 p}(T^j)_{p v_i}.
$$
No incoming path to $v_i$ can be longer than i since the chain continues m−i steps. This entry vanishes for j>i. On the diagonal the term $p=v_0$ is positive. Thus the leading determinant coefficient is positive, and its degree is $2(m-1)^2$. Away from its roots the rank is at least m−1. The generator itself is a nonzero null vector, proving the claim. The same minor is a nonzero multivariate polynomial for unconstrained path coefficients, yielding a generic certificate there too. A particular measured matrix can be checked directly. The proof does not bound conditioning near exceptional points.

## Exhaustive small orders

Test all transitive subsets of the strict upper triangle, including disconnected examples and every natural labelling. A nonlink means a comparable pair with an intermediate event. The integer test uses $u=-1/7$ with denominators cleared, all entries of B, and exact ranks. Free permits an independent coefficient per comparable pair, equal sets all link coefficients equal, path takes the powers above. Results for generating C and generating L coincide in these **counts**. Both are printed separately in the log. The leading triangular coefficients were subsequently checked as well.

|Events|All|No nonlink|Free certified|Equal certified|Path certified|Equal certified with first-to-last nonlink / eligible|
|---:|---:|---:|---:|---:|---:|---:|
|1|1|1|0|0|0|0/0|
|2|2|2|0|0|0|0/0|
|3|7|6|1|1|1|1/1|
|4|40|26|13|14|14|10/10|
|5|357|158|176|198|199|118/119|
|6|4824|1330|3078|3474|3494|1914/1930|

The certificate counts exclude no-nonlink orders where no stop can be inferred. Of the 3494 six-event orders with a nonlink, 20 lacked the equal-link certificate. A certified null line gives the generating X up to scale by construction. The free version uses any nonzero reference link. These are deterministic counts, without a probability distribution over physical orders.

## A pair with exactly equal full symmetric data

Use three layers of two events each, with every adjacent pair of layers completely linked by unit weights. In the first-to-last two-by-two block take diagonal 2 and off-diagonal 1, or swap those values. Their row and column sums coincide and the two row and column Gram matrices agree. Multiplying the skew block matrices gives identical $-X^2$, hence identical positive square roots. Yet $K_{05}/K_{02}$ is 1 or 2 for fixed labelled ports.

An exploratory stronger rival has layers of sizes 3,1,3 with unit links. Use $J+I$ and $J+O$ as the first-to-last blocks, where J is all ones and $O=I-vv^T/3$ with $v=(1,1,-2)^T$. O is orthogonal and fixes the ones vector. Both Gram matrices and all sums again agree. These two blocks have different multisets of strictly positive entries, so even relabelling cannot eliminate the ambiguity. The code clears thirds. These examples require structure beyond the bare symmetric order, for instance marked material vertices. A label-independent rule that treats automorphism-equivalent nonlinks identically would exclude them. Neither pair is presented as two different masses in the same Johnston family.

## Perturbation bound and withheld response

Write $X=U+\sum q_j E_j$ with U the unit link skew matrix and each generator one nonlink skew pair. Put $\hat B=\hat S^2$. Stack the columns $[\hat B,E_j]$ into F, solve least squares against $-[\hat B,U]$, and reconstruct $\hat X$. Use Frobenius norms unless a vector is given. If $\|\hat S-S\|\le e$, then $\|\hat B-B\|\le d=e(2\|\hat S\|+e)$. Put $f=\sqrt{\operatorname{tr}((F^TF)^{-1})}$ for full column rank. With $r=\|[\hat B,\hat X]\|$,

$$
\|\hat q-q\|_2\le \frac{f(r+2d\|\hat X\|)}{1-2\sqrt{2}fd}
$$

when the denominator is positive. Indeed f bounds the pseudoinverse norm, the true residual against the perturbed B is at most $2d\|X\|$, and $\|X-\hat X\|=\sqrt{2}\|q-\hat q\|_2$. The program uses upper envelopes of ball norms for conservative errors.

Use the [parent](../LAW-0376/sj.md) order on links 01,02,13,23,24,35,45. Generate symmetric observations by Hermitian diagonalization at the earlier mass and density, with hop divided out. The **reader uses only equal links and support**. No geometric stop law or active reading enters its equations. Hold out $K_{05}/K_{01}$.

|Generator|Target and recovered ratio|After adding 0.0001 to S₀₀|Absolute error|Conservative bound rounded up|
|---|---:|---:|---:|---:|
|C in 2D|.8779296875|.8779161425|.00001355|.004700|
|L in 4D|.00079157175|.00069392843|.00009764|.002870|

The clean, triple-gain and common .01 floor cases all pass within $10^{-48}$ on the full normalized skew matrix. The four-dimensional error bound with the local excess is too weak even to certify the sign. No finite-sample confidence statement follows. A physical test would require repeated equivalent preparations, calibrated relative gains, symmetrized cross measurements including timelike pairs, and a separate energy-supplying source at 0 with matched readouts at 1 and 5. Measurement back-action or a reduced state on a suborder can invalidate the input. Absolute response, source coupling, physical duration, length and vacuum stress are still free. Order supplies orientation and path counts. Density and action normalization are external. A fundamental metric with the same record statistics remains allowed.

## Prior work

[Johnston](https://arxiv.org/abs/0806.3083) supplies the path rule. [Finite causal-set quantization](https://arxiv.org/abs/0909.0944) and [the SJ prescription](https://arxiv.org/abs/1205.1296) fix the state from the commutator. [Causal-set spectral geometry](https://arxiv.org/abs/2008.02291) and [graph inference from spectral templates](https://arxiv.org/abs/1608.03008) are related inverse problems. Here the entire symmetric matrix in the labelled event basis is supplied. Only its eigenvalues would be insufficient in general. The finite-chain minor argument makes no priority claim.
