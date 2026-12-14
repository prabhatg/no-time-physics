# First motion of the geometry at the mixed tangent

**Domain.** Ordinary joint series with mixed tangent $a=e_{16}+3e_{21}+e_{24}$ at 0111. Shapes may move. We assume the classical invariant holomorphic equations with zero charged fields, the regular equivariant cyclic comparison in families and the mixed Hessian interpretation in [the parent analysis](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/moving.md). The moving reference has $W(0,z)=W_u(0,z)=0$. Strip off the common trace normalization. The variable $t$ is formal amplitude.

**Result.** The first $X_1$ velocity vanishes in the fifth bundle equation. Under the comparison assumptions even the other velocities cannot yield simultaneous stationarity through degree seven. The argument uses the eighth scalar coefficient and no eighth bundle equation.

## 1. The earlier obstruction

Use the [parent input tables](https://github.com/prabhatg/no-time-physics/tree/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/boundary) mixed.dat and order4.dat. All indices start at zero. The quadratic equation forces zero normal velocity in $b_{00}$. At three the bundle kills the first velocities of $X_0,Y_0,b_{01},b_{10}$ and the second normal coefficient. Denote the four delayed second coefficients by the same labels. Write
$$
(X_1,Y_1,b_{22},b_{33})=t(\xi,\eta,j,k)+O(t^2).
$$
The cubic normal gradient and fourth bundle equation set the third normal coefficient to zero, leaving $b_{00}=t^4n+\cdots$. This uses the shape assumption. Temporarily hold all displayed coefficients constant. Later changes enter by series substitution.

Let $J=Dp(a)$ for the reduced fixed-shape cubic $-p$, $K$ its fifteen null columns in the archived ordering and $L$ its padded principal inverse. At fourth order the second closed addition is $b=L(E+C)+Kh$. Here $E$ is the fourth source from first velocities, and $C$ is the cubic mixed response on delayed tangential coefficients. The particular part is
$$
2b_{01}e_1-X_0(e_3+e_5)/3+(2b_{10}-\eta)e_7-2Y_0e_9/3+\eta e_{22}/3+\xi e_{23}/6 .
$$

[init.py](init.py) checks $Jb=E+C$. [jet.cpp](jet.cpp) takes the negative primitive of
$$
R_m=\sum_{i=1}^{m-1}A_i A_{m-i}+\sum_{s,\ell} z_{s,\ell} U_s A_{m-\ell}
$$
and adds the free representatives. Each $U_s$ changes both Koszul contraction and the monad gradient. Lower equations are reapplied on full cochains. Both terminal residues are computed separately. The 1,144 candidate fifth monomials give [142 nonzero entries](five.dat). A row lists the output, numerator and sorted parameter indices into $(X_0,X_1,Y_0,Y_1,b_{01},b_{10},j,k,n,h_0,\ldots,h_{14})$. Divide by $12^5$. Zeros are implicit.

Let $T=h_{10}$, $D_0=h_{13}-3h_{14}$ and $H=h_4+h_5$. Two [projected rows](five.log) are
$$
(K^TR_5)_9=\xi^2/6,\qquad (K^TR_5)_{10}=-2\xi T/3 .
$$
The third addition contributes $-Jc$, annihilated here. Delayed tangential coefficients add image columns or shift the fourth particular solution. Thus over a field $\xi=0$ and the remaining constraints are exactly $H=D_0=0$. The row calculation needs no cyclic permutations of ordered Čech products.

## 2. Reconstructing the scalar through seven

Let $P_m=[t^m]W$ on the family solved through bundle degree four. At fixed shapes a bundle change starting at one pairs with curvature starting at five. Thus the scalar begins at six, subject to the endpoint check below. Six is independent of $h$. At seven all fifteen derivatives in $h$ equal $K^TR_5$. Integrating gives
$$
\begin{aligned}
P_6 &= \xi^2/12,\\
P_7 &= D_0(2H+\xi h_6/9+\xi Y_0/27)
 +\xi^2(h_9/6+h_{13}/9-h_{14}/6)\\
 &\quad+\xi(\eta^2/54-T^2/3)\quad \pmod{\xi^2\mathbb C[\mathrm{shapes}]} .
\end{aligned}
$$

This is a normal form. The congruence concerns only the shape-dependent integration constant. If it contains $\xi^2 l$, shifting the next $X_1$ coefficient by $6\xi l$ changes the scalar at seven by exactly that term via $P_6$. We choose the representative with that term removed. We have not computed the raw off-shell coefficient in a prescribed frame. All $h$ derivatives, the restriction to $\xi=0$ and the first derivative there are exact. The surviving eighth coefficient is unaffected.

For the constants vary the leading bundle amplitude to $\lambda a$ at fixed shapes, putting $h=0$ and $b=\lambda LE+LC$. The first radial contraction gives $a^TR_5=\xi^2/3$. This term has four bundle powers under scaling, giving the divisor four. For seven work modulo $\xi^2$, with $h_4=-\xi Y_0/54$ and all other free parameters zero. Now the fifth projection vanishes and $c=LR_5$ solves the image part. The [dual-number run](nil.py) gives $a^TR_6=2\xi\eta^2/27$. This monomial also has four bundle powers, fixing the coefficient $\xi\eta^2/54$.

Indeed each term of order $i$ and total shape cost $d$ scales as $\lambda^{i-d}$ by recursion. The auxiliary $h_4$ scales as $\lambda^{-1}$. To evaluate the endpoint, drop that correction because its scalar derivative is $2D_0=0$, and drop all third additions since $3+5=8$. This leaves a regular family through the required scalar orders. At $\lambda=0$ the bundle starts at two. The normal cubic starts at eight. The lowest tangential quartic omits all four first velocities. The remaining possible term through seven is quadratic in bundle and cubic in first shapes. [passive.cpp](passive.cpp) solves linear bundle transport on all 26 generators through three shape insertions, checking 104, 260 and 520 full equations. This excludes that integration constant. [scalar.py](scalar.py) checks the fifteen derivatives and both contractions.

The $X_1$ derivative includes **both** $-T^2/3$ and $+\eta^2/54$ at $D_0=\xi=0$. A later coefficient also enters. [A rival calculation](rival.py) exhibits a separate pitfall. Even if one retained only $-\xi T^2/3$ at seven, a third-order shift $T(t)=27t/\xi$ could cancel the constant 18 in the next derivative. That hypothetical escape fails the actual fifth row.


## 3. The next necessary equations

Set $\xi=H=D_0=0$ and let $\chi$ be the second coefficient of $X_1$. Use $c=LR_5$ at $\chi=0$. A later $X_1$ adds $\chi e_{23}/6$ to $c$. Additional kernel freedom at three pairs to zero through scalar eight since the fifth class vanishes. Varying later additions starts at four with residual starting at six. Consequently the scalar on this family through eight is independent of these choices. The change with $\chi$ is exactly $\chi\partial_\xi P_7+\chi^2/12$, by substituting $\xi=t\chi$. The other higher shape coefficients are covered by substituting series into the constrained family. Lower scalar coefficients vanish identically there. This is why the Hessian correction from $P_6$ matters and further shifts do not.

Put $P=h_1+h_2$, $Q=h_1-h_2$, $Z=h_{12}-4h_{11}/3$, $N=n-b_{01}b_{10}$. [The sixth tensor](six.dat) retains every free second addition on the fifth locus. Divide each entry by $12^6 275^2$. In [dual.dat](dual.dat) divide in addition by three for a single $\xi$ insertion. The third denominator is cleared by 275 per block of three orders. Signed overflow traps, division checks, full primitive checks and paired terminal residues are enabled.

If $D$ differentiates $b$ in the remaining thirteen free directions, then $\partial_h P_8=D^TR_6$ in those coordinates at $\chi=0$. These rows are integrable. [solve.py](solve.py) integrates them and checks the symmetric Jacobian. [The additional mixed calculation](normal.md) fixes the $n$ derivative. All three transverse equations are solved by
$$
P=2T^2/3-4\eta^2/27,\quad Q=-N-\eta T/3,\quad Z=N/6-19\eta T/18 .
$$
The remaining projections require
$$
\begin{aligned}
0&=9N+2\eta T,\\
0&=9\chi-18T^2+\eta^2,\\
0&=2430+54N\eta-58\eta^2 T+180 T^3-90T\chi .
\end{aligned}
$$
The three lines are respectively the normal shape, delayed $X_1$ and $T$ equations. Substitution gives
$$
\boxed{2T\eta^2=81.}
$$
For instance $\eta=3,T=9/2,N=-3,\chi=79/2$ passes these rows. They alone furnish no exclusion. After eliminating these transverse, normal and delayed variables, the known scalar is
$$
P_8=18T-\frac{2}{9}\eta^2 T^2+\frac{5}{324}\eta^4
       + R(\eta,j,k,X_0,Y_0,b_{01},b_{10}).
$$
Only the weight of $R$ will be used. Its quartic coefficients have not been computed. The $T$ derivative above is a necessary equation, regardless of $R$.

## 4. Why the remaining scalar cannot rescue the direction

Use the simultaneous missing-coordinate phase of [the parent proof](https://github.com/prabhatg/no-time-physics/blob/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149/moving.md). The tangent and residue have character one. The Euler weight is order minus character, choosing $\eta,j,k$ and the four delayed tangents to have weight one, $\chi,n$ weight two. The calculated bundle-dependent part has $T$ of weight one and $P,Q,Z,N$ of weight two. At scalar order eight the weight must be one modulo three.

At zero free second coordinates the bundle coefficients at one, two and three have respective shape weights at most zero, one and two. This follows explicitly from the particular solutions, including the $\chi$ change. A regular equivariant coordinate change fixing the moving reference preserves the cost deficit of at least one per bundle factor. Orders four and higher can be discarded for this scalar computation. Their linear contribution starts at ten, and even a quadratic variation at four has a Hessian of positive order. The scalar has at least two bundle insertions because the reference and its first derivative vanish. So the pure shape remainder has weight at most six. The only possibilities are one and four.

To test the linear terms use the original fixed solution through six with $\theta^3=2$, $h_1=h_2=3\theta/2$, $T=-3\theta^2/2$, other slots zero. Varying a shape changes the compensated bundle only from degree two, paired with residual starting at seven. Thus at scalar degree eight it suffices to read the fixed shape gradients. The derivatives of the already integrated part in those directions vanish there.

- The [second contraction](../alternate/README.md) gives zero at six in $X_0,Y_0,b_{01},b_{10}$.
- For $\eta$ one needs the **seventh** shape coefficient. [extend.py](../alternate/extend.py) extends the opposite contraction by one degree using the full fixed sixth solution. [Both orders](../alternate/eta_check.log) give bare derivative coefficients $-271/3,-1472/3$ at degree six. Subtracting lower twisted boundaries cancels each exactly. The descent solves all lower coefficients and never uses a cyclic rearrangement of a bare residue. This step assumes the mixed pairing on the solved jet.
- For $j,k$ the operators have zero five-component weight. With only those shapes turned on at zero free additions, $b=c=0$. A linear term would require a sum of seven tangent weights equal to the top weight. [The basis check](scalar.log) excludes all eight multiplicities.

Therefore only weight four remains in $R$. Let $\mathcal E$ be the weighted Euler derivative. Direct differentiation and homogeneity give $4P_8-\mathcal E P_8=54T$.

If both gradients vanish through seven, differentiation along the series gives $W=O(t^9)$ and $P_8=0$. Parameter variations begin at order one or later, so $\mathcal E P_8=0$ too. For this derivative choose the otherwise irrelevant later bundle additions to match the hypothetical solution. The Euler identity forces $T=0$, contradicting $2T\eta^2=81$. This excludes **joint** success through seven. With a first velocity, a seventh shape term can enter the radial derivative. We make no blanket claim that bundle seven and shape six alone are impossible.

[Lean](../Joint150.lean) checks the linearized elimination on cleared components, phase bound and characteristic-zero implication. [Z3](../proof.py) tests real polynomial consequences and shows how a missing linear slope would defeat the inference. Neither verifies the analytical comparison. Moving the reference, changing the superpotential, ramification and other tangents require separate analysis.

