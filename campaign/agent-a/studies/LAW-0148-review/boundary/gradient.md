# All thirteen sixth-order equations on both seven-lift charts

These are **different tangents** from the LAW-0148 exclusion (ordinary series, this tangent, fixed 0111, classical). Use the classical fixed-0111 bundle problem and zero-based coordinates on the invariant quotient. The count seven refers to the combined first-order charged ranks $(3,2,2)$. The polynomial test below does not presume that a sixth-order jet extends to a physical vacuum.

## Charts and lifts

Use the surviving chart 17-1 from [the parent calculation](https://github.com/prabhatg/no-time-physics/blob/afb2b05b1b65e001d9275a62b1d7a29e5af14cee/campaign/agent-a/studies/LAW-0148/charts/README.md). Denote its nine coordinates by
$$
(u_0,u_6,u_8,W,r,k,x,v,y)=(a_0,a_6,a_8,a_{11},a_{12},a_{14},a_{16},a_{18},a_{24})
$$
where $a_i$ in this equation is a component of the tangent. Also set $a_{10}=-u_8$, $a_9=-W$, $a_{20}=4xv/(3y)$, $a_{21}=3y$, all other entries zero. Stay on $xyrv\ne0$. The product of the three maximal charged minors is $-x^2y^3rv$. We use $t$ as a deformation parameter only.

For chart 34-1, use the **same formulas** with the following pullback of its components $a'_i$:
$$
(u_0,u_6,u_8,W,r,k,x,v,y)=(a'_6,a'_0,a'_2,a'_5,a'_{18},a'_{20},a'_{23},a'_{12},a'_{25}).
$$
The other nonzero slots are $a'_4=-u_8$, $a'_3=-W$, $a'_{14}=4xv/(3y)$ and $a'_{15}=3y$. The sign on exchange includes the product of the two Čech degrees and exchange of the two cubic exterior generators. The top Čech sign and exterior sign cancel on the top residue. The simultaneous exchange of the projective factors, their chart directions and the two cubic equations preserves the total differential and product, reverses the deck generator, and preserves the residue. [The exchange computation](exchange.py) checks the involution on all 26 representatives, every cubic row and all 169 ordered products of the relevant input basis. Use the transported splitting on the second family. This is an exact symmetry reduction. It does not constitute two independent numerical runs.

Write the reduced obstruction as $-p+F_4+F_5+F_6+F_7+\cdots$. A homogeneous table is obtained by taking the degree-one representatives and recursively forming the negative primitive of every ordered product. The primitive is a fixed linear extension on nonexact inputs. At a solved jet the summed lower sources are exact, so these extended values agree with the usual primitive. In particular one cannot interpret an off-shell entry on its own as a cohomology class. The positive source is paired against the 26 degree-one representatives. [tree.cpp](tree.cpp) computes the degree-five through degree-seven terms by convolution. For equal halves it divides the symmetrized dual evaluation by two. The original splitting and ordered product are shared inputs.

To see why the truncation is complete, give cost one to the ten columns $0,6,8-10,11-9,12,14,16,18,20,24+3(21)$, where combinations mean linear combinations of basis vectors. Add columns $2,4,7,10,9,17,23$ at cost two and all remaining columns at cost three. They contain the supports of the first, second and third free additions, respectively. In degrees five through seven retain every monomial of cost at most seven. Later additions only enter the lower tensors and are handled there. Each stored record is an output index, sorted input indices and a signed coefficient scaled by $12^n$. [family.py](family.py) handles the triangular change of basis.

Let $J=Dp(a)$, $L$ be the padded inverse of the 11-column principal minor with determinant $-44000x^{10}y^{12}$ and $K$ be the remaining columns of $1-LJ$. The free slots are $(0,2,4,6,8,10,11,12,14,16,17,18,20,21,24)$. Write a free second addition as $b=LF_4(a)+Kh$. The two fifth constraints give
$$
h_{13}=3h_{14},\qquad h_4+h_5=\frac{WS}{6y}+
\frac{9Wk^2y-80x^2v^2}{54y^2}.
$$
Use $S=h_1+h_2$, $B=h_1-h_2$, $H=h_{10}$, $N=h_{12}$, and
$$
f=(h_0,h_3,-h_5,h_6,h_7,h_8,h_9,h_{11},h_{14}),\qquad
J_0=N-\frac4{3y}(v f_6+x f_7-xv f_8/y).
$$
There are thirteen parameters. Do not confuse $J_0$ with the matrix $J$.

For the third addition set $c=L[F_5(a)+DF_4(a)b-D^2p(a)[b,b]/2]$ initially. Write $R_6$ for the sixth source on this jet and $D$ for the 26 by 13 derivative of $b$. The source changes under $c\mapsto c+K\lambda$ by $(DF_4(a)-D^2p(a)[b,-])K\lambda$. Its projection by $K^T$ has rank two with off-diagonal pivots $2x^2y$ in slots 4 and 13. It is annihilated by $D^T$. Therefore $G=D^T R_6=0$ is necessary and sufficient. [gradient.py](gradient.py) solves the two rows and adds $d_4=L R_6^{\rm adjusted}$ to kill the image part.

## Result

Define
$$
Z=H-\frac{7ry-xu_8}{2},\quad z=\frac{Z}{xy},\qquad
p_0=\frac{23Wrv}{18y^3}-\frac14(r/x-u_8/y)^2+\frac{k^2}{2y^2}.
$$
The full gradient one-form is $G_S\,dS+G_B\,dB+G_J\,dJ_0+G_H\,dH$ with the tangent held fixed. This specifies **all thirteen entries** by the chain rule, including the three nontrivial $f$ derivatives before setting $G_J=0$.
$$
\begin{aligned}
G_S&=y^2[Z^2+p_0x^2y^2-3x^2(S+k^2)/2],\\
G_B&=x^2y^2(-273B+222J_0+1614yu_6)/550,\\
G_J&=3x^2y^2(37B-18J_0-116yu_6)/275,\\
G_H&=2y^2 Z(S+k^2)+18xy^5 .
\end{aligned}
$$
The transverse determinant in these coordinates is $27x^6y^6/275$. The earlier bound used $27y^4/275$ at $x=1$. That value corresponds to rescaling the last variable by $y$, not to the unscaled coordinate printed there. The earlier unit test at $y=1$ could not reveal the discrepancy. Both are nonzero on the required domain.

All solutions are
$$
B=-yu_6,\quad J_0=-17yu_6/2,\quad
S=\frac{2y^2}{3}(z^2+p_0)-k^2,\qquad z^3+p_0z+27/2=0.
$$
Thus every such tangent has a sixth-order bundle lift over the complex numbers. Each distinct root gives nine free second-order coordinates. There are three simple roots unless $16p_0^3+19683=0$, when two distinct roots remain, one double. No triple root of this **cubic** is possible. The gradient evaluated on the nine tangent derivatives is identically zero before imposing stationarity. In particular the reduced seventh scalar coefficient $\Psi$ vanishes, under the cyclic comparison.

## Independent filters

The [earlier reciprocal quartic](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/boundary/README.md) reduces to
$$
\frac{xy}{55}(-31B+24J_0+239yu_6)=\frac65xy^2u_6 .
$$
Hence joint success through bundle six and shape four requires and at these orders permits $u_6=0$ in transported coordinates. This means $a_6=0$ on 17-1 and $a'_0=0$ on 34-1. The nine free second coordinates remain available. This does not assert that the fifth-order shape gradient vanishes.

The [direct test](sample.cpp) uses $x=y=r=1,v=3$, other tangent coordinates zero and all thirteen free parameters zero. It solves on full cochains through five, then takes both residues at six before any elimination. [verify6.py](verify6.py) compares every row with the tensor expansion. The [exceptional test](normal.py) and [Lean file](Exceptional.lean) check the reduced identities separately.
