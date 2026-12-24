# Independent mathematical audit

The reviewer received the proposed three-mode axioms and a suggested lowering-operator obstruction. No data, predicted scores or implementation were shared. The check below uses characters instead of comparing two lowering paths.

## The first impossible sector

Require a continuous unitary representation of U(3). The diagonal torus has nonnegative integer weights with multiplicities $d_a d_b d_c$, finite maximum single-mode weight K, and $d_0=d_1=1$. In the first two modes, a vector w of weight $(j,0,0)$ is killed by the raising operator E since negative occupation is absent. Its adjoint F has $\|Fw\|^2=j\|w\|^2$ by the commutator. This injects the weight space into $(j-1,1,0)$, giving $d_j\le d_{j-1}$ for positive j. Thus each weight from zero through K occurs once per mode.

For $K\ge2$, restrict to total occupation $N=K+1$. The proposed torus character consists of all monomials of degree N except three pure powers. Write $h_N$ for the complete homogeneous symmetric function and $s_\lambda$ for a Schur character. Then

$$
 f=h_N-\sum_{i=1}^3 x_i^N
   =s_{(K,1,0)}-s_{(K-1,1,1)}.
$$

To see this, multiply by the alternant with exponents $(2,1,0)$. The power sum adds N to each of those three exponents in turn. Sorting the resulting exponents contributes signs +, −, +. The first term cancels the alternant of $h_N$. The negative multiplicity is impossible. At K=1 the last alternant vanishes by repeated exponents. The character $\prod_i(1+x_i)$ then gives the exterior algebra, with the two occupied modes acquiring determinant −1 under their transposition.

## Robustness and limits

The nearest genuine character to f in normalized Haar $L^2(U(3))$ distance is $s_{(K,1,0)}$, exactly one unit away by character orthogonality. It adds $K(K-1)/2$ states. On the torus, the forbidden multiplicity equals the alternating sum of six Fourier coefficients at exponents $(K+1,2,1)-\sigma(2,1,0)$. To make it nonnegative at least one coefficient must change by $1/6$ or more, or $1/3$ with the exact occupation support because only three terms can survive. These are unnormalized trace units, not a fixed tolerance on detector probabilities. [Exact enumeration](audit.py) through K=64 [checks the decomposition](audit.log).

* Two modes admit every K. At total N from 0 to 2K the U(2) representation with highest weight $(\min(N,K),\max(0,N-K))$ exhausts exactly the allowed occupations once each.
* Dropping independent mode factorization permits the finite, globally truncated bosonic space $\bigoplus_{N=0}^K\mathrm{Sym}^N(\mathbb C^3)$. All sectors through K match the proposed capped character, and the single-particle rotations agree, yet two-particle exchange is positive for $K\ge2$. A two-body test cannot establish a high-occupation axiom.
* Even exterior exchange permits spinless modes with trivial internal rotations. A physical identification of a rotating doublet is still needed.

[Medina Sánchez and Dakić](https://arxiv.org/pdf/2306.05919), Eqs. 26–28 and Appendix B, address product characters for every mode count. The narrower point here is that a single U(3) suffices with finite K and unit single-particle multiplicity. No claim of priority.
