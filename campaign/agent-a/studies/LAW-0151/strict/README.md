# Independent charged-transfer attack at fixed 0111

**VERIFIED within the stored resolution.** Every zero-square combination of the 26 chosen invariant neutral representatives leaves at least ten vectorlike pairs. The result includes arbitrary formal paths through zero in this linear span satisfying the exact raw square equation. It does not classify deformations requiring other cochains to cancel the square, nonzero charged fields, or geometry motion. The strict condition depends on representatives.

## Selecting an orientation

**VERIFIED.** Let the deformation be $a=\sum a_i A_i$ in the ordered 0111 basis over a characteristic-zero field or its power-series ring. The representatives are closed. [strict.cpp](strict.cpp) forms all 351 coefficients of $a^2$ in the ordered Laurent algebra, adding both orders for distinct indices. There are 259225 nonzero raw rows. Removing proportional rows leaves 553 of rational rank 211, including 193 single-product rows after reduction. These are strict cochain equations, stronger than vanishing of the quadratic class.

**VERIFIED.** [classify.py](classify.py) checks the pure squares killing every coordinate outside
$$
X=\{1,2,3,4,5\},\quad Y=\{7,8,9,10,11\},\quad
F=\{12,13,16,17\},\quad B=\{18,19,22,23\}.
$$
Every product across $F$ and $B$ vanishes separately. Thus only one direction of transfer is possible over a domain. The singles alone need not characterize the full strict locus. Each pure four-dimensional family does satisfy all the equations. Z3 tests necessary support constraints and the two saturating supports. [Lean](Mass151.lean) checks the domain argument, count, complementary valuation and pivot arithmetic.

## Exact rank and protected modes

**VERIFIED.** In the ambient complex, the charged map has 64 columns and 22 rows. At the origin eight columns are units. Incoming degree-zero boundaries have rank 33 and the composition vanishes. At nonzero formal amplitude the 33 independent boundary columns persist locally, with at most 33 possible from the two other unit arrows into degree zero. Hence quotienting by those columns does not change image ranks. The residual input and output counts at the origin are $(9,7,7)$ and $(6,4,4)$ in L, Q, Qc order. Q uses geometric character 2.

**VERIFIED.** Split the monad vertices into $x=(0,2,3,4,5,10)$, $y=(1,6,7,8,9,11)$ and terminal 12. The internal differential preserves each side or terminates at 12. The alternate contraction preserves vertices. The $X,Y$ shifts end at 10 or 11 respectively. The $F$ maps go from $x$ into $y$ or 12, and $B$ in the opposite direction or to 12. [cross151.cpp](cross151.cpp) verifies that any shift as the first insertion has zero correction to the lift on all 64 columns. After a directed insertion the only further possible term is a shift on the target side. All 40 possible ordered cross terms have zero projection on all 64 columns. No longer path remains. These assertions use the explicit representatives and this contraction.

**VERIFIED.** The unit minor on columns 0–7 and rows $(2,6,9,11,12,16,19,21)$ has determinant one, and its rows vanish on the other columns. After removing it the following are the only nonzero blocks, with independent colored slots:

| Support | L | Q | Qc |
|---|---|---|---|
| $F$ with allowed shifts | $\begin{pmatrix}a_{12}&a_{13}\\a_{17}&0\end{pmatrix}$ | $a_{16}$ | $-a_{16}$ |
| $B$ with allowed shifts | $\begin{pmatrix}a_{18}&a_{19}\\a_{22}&0\end{pmatrix}$ | $-a_{23}$ | $a_{23}$ |

The exact labels are in [results.log](results.log). The remaining rows have no partner in the image. Protection comes from directed support, closed columns and these transfer zeros. With just internal shifts all fourteen pairs survive. The same computation covers both orientations independently of symmetry transport.

**VERIFIED.** For L write the three entries as $p,q,r$ in reading order. Its first Smith order is $m=\min(\nu p,\nu q,\nu r)$ from the ideal of entries. The second is $\nu q+\nu r-m$ from the determinant if $qr\ne0$ and is absent otherwise. Both are absent when all entries vanish. The colored orders equal the valuation of their common amplitude. Thus positive lifts can occur late. For example $(a_{12},a_{13},a_{17},a_{16})=(t,t^2,t^3,t^4)$ has L orders 1 and 4, and both colored orders 4. Every nonzero common-amplitude ray on all four entries reaches $(4,3,3)$ surviving pairs with all lifts first order. Equal colored orders do not fix the ratio of physical masses.

## Cubic controls outside the strict locus

**VERIFIED.** The assigned control has leading $A_{16}+3A_{21}+A_{24}$. At each of orders two and three take the negative primitive of the lower products. Mode 0 adds nothing. Mode 1 adds $3\theta(A_2+A_4)/2-3\theta^2(5A_7/2+A_{17})/2$ at two and $-3\theta A_{23}/2$ at three, where $\theta^3=2$. The End equation is reapplied before transfer.

**VERIFIED.** [alt151.cpp](alt151.cpp) uses $1\otimes H_y+H_x\otimes i_y p_y$ with a Koszul sign in the first term, preferring vertices 2,1,3,0. The charged projection and lift are recomputed on all columns. The rational regular representation of $\mathbb Q[\theta]$ triples every rank. We check the preceding composite through degree three. The full lower block Toeplitz L ranks for lengths one to four are $(4,9,15,21)$ and $(4,9,16,24)$ respectively. Colored ranks are $(2,6,10,14)$ each. The column $e_{52}+te_1$ gives exactly $3\theta t^3 e_{10}$ modulo $t^4$ in mode 1 and zero in mode 0. Appending $t^3 e_{10}$ to the earlier-image columns raises their rank by one in either case. Thus the pivot survives lower quotients only in mode 1. The resulting truncated pair counts are $(4,2,2)$ and $(2,2,2)$ respectively. No physical spectrum follows on an obstructed jet.

## Reproduction and independence

**VERIFIED.** Run `bash replay.sh` with GNU C++17, Lean 4.19, Python 3.12, SymPy and z3-solver. The reviewer knew the target cubic pivot and prior floor. [ambient.py](ambient.py), [export.py](export.py) and the used prefix of [cochain.hpp](cochain.hpp) come from the [prior charge calculation](https://github.com/prabhatg/no-time-physics/tree/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/charged). The ordered product, internal differential, neutral splitting and charged input ordering are shared. The new charge contraction, rank implementation, strict-locus reduction and cross-term analysis read no prior charged outputs. This is an independent computational attack with shared geometric assumptions.
