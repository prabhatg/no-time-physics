# Adversarial check of a positive directed response

I received the two singular-filter formulas, charged observables and the leakage question. I obtained the following construction before evaluating data. Ordinary weak mixing fixes V up to independent left and right diagonal phase matrices. The question is which representatives survive the directed law. The existence proof concerns an unrestricted complex upper-triangular matrix with strictly positive diagonal. A specific generator can impose additional restrictions.

## The hidden phases

Let $T=L U R^\dagger$, $Y_d=R D L^\dagger$ with positive diagonal $U=(u,c,t)$ and $D=(d,s,b)$ in matched ascending order. In the common basis obtained by conjugating by L we have $T=U V^\dagger$, $Y_d=V D$, where $V=L^\dagger R$. Write $P=uct$. The eigenvalues of T are positive iff T has a unitary Schur representative of the stipulated form. Hence $\det V=1$. Both $A=\mathrm{tr}(T)$ and $B=\mathrm{tr}(T^{-1})$ are real and positive.

Let $V_0$ be any measured representative. Put $r_i=|(V_0)_{ii}|$, $\beta=\arg(\prod_i (V_0)_{ii}/\det V_0)$ and $z_i=\mathrm{Im}(V_{ii})$. From the two trace conditions $\sum u_i z_i=\sum z_i/u_i=0$. Thus

$$z=\rho(-p,1,-q),\qquad
p=\frac{u(t^2-c^2)}{c(t^2-u^2)},\qquad
q=\frac{t(c^2-u^2)}{c(t^2-u^2)}.$$

Assume $0<u/c,c/t<.01$, $r_i>.9$ and $|\beta|<.1$. Then $p,q<.01$ and $|\rho|\le1$. The absolute values of the real parts of the first and third diagonal entries exceed .89. Positivity of B and A respectively forces both real parts positive by hierarchy. Set $a=p r_2/r_1$ and $b_0=q r_2/r_3$. With $x=\arg V_{22}$ the diagonal phases must be

$$(-\arcsin(a\sin x),\ x,\ -\arcsin(b_0\sin x)).$$

Their sum is $\beta$ modulo $2\pi$. The outer phases together have magnitude below .023, forcing $|x|<.123$ and the principal branch for the sum. On $[-\pi/2,\pi/2]$ its derivative is at least $1-a-b_0>0$ since $|\cos x|\le\sqrt{1-a^2\sin^2 x}$, and likewise for $b_0$. Its range contains the allowed $\beta$. This specifies one solution. Multiplying columns of $V_0$ to set these phases achieves determinant one by definition of $\beta$. The only remaining row and column freedom preserving all three diagonal entries is diagonal conjugation.

**Existence check.** The characteristic polynomial $f(X)=X^3-A X^2+PB X-P$ has $f(0)<0$,

$$f(2u)/P>2(.89)-1-4u(u+c+t)/(ct)>0,$$
$$f(t/2)/(t/2)^2<t/2-.89t+2(ct+ut+uc)/t<0.$$

Finally $f(+\infty)>0$. The spectrum is positive and simple. This proves sufficiency, including the part that does not follow just from a real characteristic polynomial. It does **not** identify the Schur basis, the order of its diagonal roots or a unique microscopic graph.

## Leakage and counterexamples

The product $T Y_d=U D$ in this basis is positive already, without any triangular assumption. Its determinant phase vanishes but a bare vacuum angle is independent. For a real reciprocal admixture $T+e Y_d$, $Y_d+e T$, the determinant phase derivative at zero is

$$C=\sum_{ij}(d_j/u_i-u_i/d_j)\,\mathrm{Im}(V_{ij}V_{ji}).$$

For $i\ne j$, the determinant-one cofactor identity gives $V_{ij}V_{ji}=V_{ii}V_{jj}-\overline{V_{kk}}$ for the third index k. Using the two orthogonality conditions on z yields

$$C=\sum_j z_j\left[d_j\left(B-\frac{u_j^2}{P}\right)-\frac{A-P/u_j^2}{d_j}\right].$$

This is a local derivative. For a finite test use the product of determinants directly. If $F(e)=\det(T+eY_d)$ then the second determinant is $e^3 F(1/e)$ continued through zero. An apparent phase of the determinant at a zero is undefined.

* **Sign rival.** Flip two entries of D. All charged masses, left mixing, positive T and the product determinant survive. Right-current moduli are unchanged, yet those two j terms in C change sign. The lost premise is positivity of the down filter. Arbitrary determinant-one output phases give a continuous extension.
* **Pairing rival.** An arbitrary positive spectral function need not preserve the ordering. With a pair permutation S, $Y_d=R S D S^T L^\dagger$ one finds $V_R=S V_L^\dagger S$ in the paired convention. This changes the phase problem as well. The sufficiency proof above only covers matched ascending order.
* **Missing phase resource.** A three-site cover chain where $T_{13}$ is a real multiple of $T_{12}T_{23}$ is rephasable to a real matrix by diagonal conjugation. Its two singular bases can be real, so the CKM Jarlskog invariant vanishes. A nonzero invariant requires a relative phase from an independent path or equivalent physics. Causal direction by itself does not provide it.

## Central check after lock 3582d0e

I transcribed the two relevant columns of the inherited charged table and interpolated them independently. [The checker](math414.py) uses mpmath for Schur decomposition, rephasing, derivative and singular-vector tests. [Its output](math414.log) gives $C=2.557997772264$ with signed phase $2.557805316638\times10^{-6}$ at $e=10^{-6}$. Charged changes at both signs are below .009 quoted errors. Flipping the first two gains gives $C=-2.720405879654$. The positive intensity rival $Y_d=V D V^\dagger$ instead gives $C=\sum_i z_i(d_i/u_i-u_i/d_i)=.00042057016$ with the same charged data and zero initial determinant phase.

## Exploratory counterexample with two relative phases

Changing an **absolute** mass convention does not erase the predicted slope. Changing the **relative** singular filter does. Put

$$M=V D\,\mathrm{diag}(e^{ih},e^{ik},e^{-i(h+k)}).$$

This preserves $MM^\dagger$, $M^\dagger M$, the down determinant, the left weak current and the moduli of the right weak current. It changes the right weak phases. For $P=\det T$, $Q=\det M$, the determinant of the mixed vertex is

$$F(e)=P+eP\,\mathrm{tr}(T^{-1}M)+e^2Q\,\mathrm{tr}(M^{-1}T)+e^3Q.$$

Requiring the two mixed coefficients real uses two conditions. At the central inputs one root is $h\simeq-.0011304507832$, $k\simeq-.03943532484657$ radians. This gives *exactly zero* determinant phase throughout the tested leakage range. This is a counterexample to inferring the stress response from the two intensity matrices, outside the stipulated positive reverse filter. It was constructed after seeing the response. No naturalness or loop stability follows.

**Existence certificate.** The final part of the checker uses Arb at 256 bits. Enclose the central $\rho$ between trial endpoints by opposite signs of $\mathrm{Im}(\prod V_{ii}-\prod (V_0)_{ii})$ on the positive real branch. Here $\det V_0=1$ and the two products have equal moduli. The entries $V_{ij}V_{ji}$ then follow by cofactors alone. Let G be the two imaginary traces as a function of $(h,k)$. The code computes the second as minus the imaginary part of a conjugated sum. With W the inverse Jacobian at the numerical center, the infinity norm of $W G$ there is below $10^{-22}$ and $\|I-WG'\|_\infty<10^{-7}$ on a closed box of radius $10^{-15}$. Thus $x\mapsto x-WG(x)$ is a contraction from the box to itself and G has a zero there. Both real traces have magnitude below 62, and $P/Q,Q/P<1000$. Each normalized cubic (direct and reversed) differs from one by at most $62|e|+62000|e|^2+1000|e|^3<1$ at $|e|\le10^{-4}$. Both determinants are positive throughout. The same central Arb calculation separately bounds the original positive-filter slope to within $10^{-12}$ of the quoted value. No interval over charged uncertainties is claimed for the two-phase rival.
