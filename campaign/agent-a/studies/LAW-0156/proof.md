# Exact bicubic example

**VERIFIED design.** The graph and shared-field tests are in the [protocol](protocol.md). Following [0911.1569v1, §5.1](https://arxiv.org/abs/0911.1569), take $A=\mathbb P^2_x\times\mathbb P^2_y$, $X=(P_{3,3}=0)$ and
$$
0\longrightarrow V\longrightarrow B=\mathcal O(1,0)^3\oplus\mathcal O(0,1)^3
\xrightarrow{f}C=\mathcal O(1,1)\oplus\mathcal O(2,2)\longrightarrow0 .
$$
We use this sequence on $X$, and on $A$ when the maximal minors have no common zero there. Put $\omega^2+\omega+1=0$. Direct substitutions shift both triples by one, and phase $x_i,y_i$ by $\omega^i,\omega^{-i}$ respectively. A character $ab$ means eigenvalues $\omega^a,\omega^b$. The substitutions commute on balanced polynomials, preserve the residue and give the specified linearization of $C$. On the two triples in $B$ use the column action induced by the first row below. The projective commutators cancel, and permutations of length three and the phase triples have determinant one. The equivariant determinant of $V$ is trivial.

## Explicit input

**VERIFIED exploratory witness.** Parameter order is $a,b,c_1,\dots,c_6,d_1,\dots,d_6$ in (5.26). The first and fourth columns of $f$ are
$$
\binom{y_0}{x_2y_1^2+2x_1y_2^2+x_0y_1y_2},\qquad
\binom{x_0}{x_0^2 y_0+x_0x_1y_1+x_0x_2y_2+x_1x_2y_0+2x_2^2y_1+2x_1^2y_2}.
$$
Within each triple shift indices by $0,2,1$. For every monomial in each simultaneous cyclic orbit, put the same coefficient in $P$, counting singleton orbits once. The following rows give all inputs in [machine order](bases.json), with exponents in $x_0,x_1,x_2,y_0,y_1,y_2$ order. The last column is the primitive integer normal for the weak jump.

| Orbit representative | $w$ | $n$ |
|---|---:|---:|
| 300300 | −3 | 578686 |
| 300111 | 2 | 23392 |
| 300030 | 6 | 67987 |
| 300003 | 8 | 108720 |
| 210210 | 4 | −94366 |
| 210102 | 9 | 51790 |
| 210021 | 2 | −40794 |
| 201201 | 4 | −73710 |
| 201120 | −11 | −28518 |
| 201012 | 1 | −80948 |
| 111300 | −9 | −68672 |
| 111111 | −7 | 21632 |

**VERIFIED geometry and stability.** [Run](math156/test.log) on nine affine charts and all 36 possible fixed points. A good reduction at 10009 certifies smoothness and freeness in characteristic zero by properness. The revised $f$ is surjective even on $A$, also checked at 10007. At equal polarization the determinant-section test for ranks one through three gives a stable slope-zero bundle. On the cover $c_1=0$, $c_2(V)=(18,18)$ in intersection coordinates, $c_2(TX)=(36,36)$ and $\int c_3(V)=-54$. The effective numerical gap is $6H_xH_y$. The index −27 divides by nine to −3. The [proof and qualifications](physics156/README.md) include all potentially destabilizing twists. We do not infer a complete anomaly-free hidden sector or a moduli potential.

## Wilson and spectrum check

**VERIFIED.** Use the torus of Spin(10) with three color weights $t$ and two weak weights $h$ on the five. The unbroken nonabelian roots are exactly those of the Standard Model when $t,h$ are independent in $\mathbb F_3^2$. The physical example uses $t=21,h=20$. This gives the printed (5.40) spinor and the **induced** vector. In order $Q,u^c,d^c,L,e^c,N^c$ the Wilson weights are $21,22,02,00,20,10$. The up and down Higgs weights are $20,10$. The pair of lists (5.40) and (5.41) as printed would not conserve even the up Yukawa character. The [audit](physics156/wilson.log) includes that negative control. A simultaneous change of generators on all fields is harmless.

**REFUTED in these conventions.** A single ten cannot be counted again as its dual to obtain two different doublets. The determinant identifies $W=\wedge^2V$ with its dual equivariantly. Free Lefschetz and Serre duality force equal multiplicities of opposite characters in its first cohomology here. A sole mode must be trivial. In (5.27) we follow the cyclic completion of columns 1 and 4, fixing the apparent $x_1 y_0^2$ sign discrepancy in column 2. The old parameter vector is in [pairing.py](pairing.py). For two deterministic equations and an independent smooth shape it yields only a trivial character. Even without assuming ambient surjectivity for that old map, the polynomial quotient for both weak targets requires $w_0=0$ by [direct elimination](math156/lift.py). Then the coordinate vertex $([1:0:0],[1:0:0])$ belongs to $X$ and is fixed. This rules out tuning that cyclic map by shape alone for the stated projection. It does not classify other maps.

**VERIFIED revised spectrum.** The family space is three copies of the regular representation. The only two $H^2(W)$ characters are 10 and 20. Thus downstairs there are three $Q,u^c,d^c,L,e^c,N^c$, one $H_u,H_d$ pair and no colored Higgs or conjugate families. The gauge algebra includes an extra Abelian factor conventionally described using $B-L$. This is the charged spectrum. Neutral moduli and the hidden sector are not counted as measured particles.

## Actual charged products

**VERIFIED.** Use the graded exterior resolution of $B\to C$ as in [0904.2186](https://arxiv.org/abs/0904.2186). The higher cohomologies of its terms for powers one and two vanish on $X$ by restriction and the product formula. Hence
$$
H^1(V)=H^0(C)/fH^0(B),\qquad H^2(W)=H^0(S^2 C)/fH^0(B\otimes C).
$$
A pair of degree-one representatives multiplies symmetrically into $S^2C$. The two antisymmetries of the form and fiber cancel. The first quotient has dimension $45-18=27$. In the second there are 361 ambient coordinates. Modding out by the monad and $P$ multiples has rank 359 on the witness. Serre duality pairs each surviving output with the opposite Higgs character. This is a product calculation. No unknown texture entries were assigned random coefficients.

**VERIFIED algorithms.** [pairing.py](pairing.py) works in $\mathbb Q(\omega)$ by phase selection and shift coinvariants. Within character $ab$, represent a cyclic orbit by its lexicographically largest exponent tuple $r$, and replace its $j$th rotation by $\omega^{aj}r$. For a product project one input by the normalized orbit sum, then take output coinvariants. The other projector is automatic because the output has the sum weight. The [independent evaluator](math156/README.md) first eliminates full monomial relations and only then projects. The two basis conventions differ. Both verify the ranks, including the independent reductions at 10009 and 10039.

**VERIFIED output key.** In [couplings.csv](couplings.csv) and [exchange.csv](exchange.csv), a row stores $(a+b\omega)g/d$. In bases.json a pair denotes rational coefficients of $1,\omega$ directly. Family representatives list the $C$ summand (0 or 1) and exponents. Dual arrays are normalized at their first nonzero coordinate. Qu, Qd, Le, LN use the displayed order of fields for rows and columns. QQ, QL, ue, ud are ambient factors for [color exchange](exchange.md). The final two blocks use row pairs $01,02,12$ and lexicographic column pairs $00,\dots,22$. The first CSV gives their mixed minors, the second includes the common trace and inverse mass factor in one normalization.

**VERIFIED result.** Each projected charged Yukawa has a nonzero determinant. In the rank-five description the down product takes one $V$ index, another $V$ index paired with the trivial direction, and two $V$ Higgs indices. The nonzero integral rules out a common proper supporting subbundle for these representatives. Two matter five-bars would repeat the trivial direction. In the Spin(10) language the same trilinear is also excluded by $B-L$. **UNRESOLVED** The rank statement survives positive kinetic normalization. The displayed coefficients alone cannot fix physical mass ratios.
