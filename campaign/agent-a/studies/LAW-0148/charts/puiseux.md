# A stronger local test of ramified paths

**Conditional analytical conclusion.** In the same smooth cyclic comparison used for the ordinary radial obstruction, the full chart data exclude even a formal path with leading term $s^m a$ for any positive integer $m$ at fixed 0111. This additional derivation uses the quartic and fifth tables on a neighborhood. The two matched countermodels agree on ordinary jets but lack this extra agreement. This extension merits independent review.

## Why a scalar on the chart suffices

Work over the complex numbers, formally at the origin. Use the equivariant smooth resolution, cohomology identification and calibrated trace of the ordinary obstruction argument. In particular the invariant degree-one classes span the smooth degree-one cohomology, and their trace pairings detect the degree-two cohomology. For this comparison one can first pass to individual ambient line bundles, where ordinary Laurent representatives give projective-space cohomology and its top residue, then use the bounded internal filtration. Choose an equivariant linear splitting into exact elements, representatives and a complement to cycles. Let $i$ include the representatives and $h$ invert $d$ on exact elements and vanish on the two other summands.

Use the unique formal slice $B(u)=i(u)-h(B(u)^2)$ and the smooth scalar
$$
V(u)=\operatorname{Tr}(B\,dB/2+B^3/3).
$$
An actual formal solution can be framed onto this slice by removing its exact degree-one part at each order. The first nonzero curvature of a slice jet is closed by the Bianchi identity and has no exact part by construction. The gradient of $V$ at that order pairs it with $i$. Thus first obstructions can be computed by the archived Čech formulas after matching the lower jet. Changing a free coefficient by a kernel vector must be accounted for at each step. No cyclicity of intermediate Čech products is assumed. An exact arc is critical and $V$ vanishes along it, by formal differentiation and the initial value.

## Two regular eliminations

Take $t=u_{16}$ and $X=u/t$. After an invertible change of local parameter, $t=s^m$. Work near $X=a$. Keep $x=X_{16}$ temporarily free in coefficient identities, then set $x=1$. Write $y=X_{24}$, $H=X_{17}$, $A=X_2$, $C=X_4$, $V_1=X_{18}$, $N=X_{20}$ and $W=X_{11}$. Here $y$ is near 1.

1. The leading potential has degree four and gradient $-p$. Solve eleven normal gradient equations after removing their common scaling. The chart principal minor is a unit at $a$. The chart parametrization solves the entire leading gradient with 15 free coordinates, so this potential vanishes there by homogeneity. The derivative of the next scalar coefficient is the pullback of the quartic obstruction. The freedom in the second jet adds an image of the cubic Jacobian, killed by this pullback.
2. In those coordinates, the rows indexed 10 and 21 solve the next two normal gradient equations. The first is $2x^2y(X_{21}-3y)$. After $X_{21}=3y$ the second is $-x^2[W(A+C)-6y(X_8+X_{10})]/3$. Both pivots are units. Write $S=A+C$, $B_1=A-C$ and $J_1=N-4xV_1/(3y)$. The reduced coefficient at order five is $y^2H^2S$, as checked by all its derivatives and homogeneity.
3. At $H=0$ the quartic obstruction is cancelled. The pulled-back fifth response gives the derivative of the sixth scalar coefficient there. A different second coefficient changes it by the projected matrix $P$ from the chart calculation. The $S,B_1,J_1$ rows annihilate $P$ and its $H$ row vanishes at $S=0$. At $S=B_1=J_1=0$, the chart compensation cancels the entire fifth response. Pulling back along this critical submanifold kills the changes from the quartic Hessian. Thus the sixth coefficient is constant there, and homogeneity makes this constant zero. Equivalently, rescale all chart coordinates before fixing $x=1$. Order-by-order elimination preserves homogeneity since rescaling $X$ amounts to rescaling $t$.

[The algebra check](puiseux.py) imports the exact chart calculation and verifies the projected identities. In particular, after $x=1$ the reduced scalar takes the form
$$
t^5 y^2H^2S+t^6\left[\tfrac12 L^T QL+HS\alpha+H^2\beta\right]+t^7 C_7+t^8 C_8+\cdots,
$$
where $L=(S,B_1,J_1)$ and the remaining coordinates $f$ are centered at $a$, including $y-1$. All coefficients are regular. The $S$ block of $Q$ is $-3y^2/2$, with no mixed entries. Its other block has determinant $-18y^4/275$. The functions $\alpha,\beta,C_i$ may depend on the transverse coordinates. Only divisibility of the $H$ derivative by $S$ at $H=0$ is needed.

## Valuation argument

Use order in $s$ with $\operatorname{ord}(t)=m$. The $B_1,J_1$ gradients imply $(B_1,J_1)=O(H,t)$ by the invertible block. Suppose $r=\operatorname{ord}(H)<m$. The $S$ equation has terms $y^2 H^2-3ty^2 S/2+O(tH,t^2)=0$. It forces $\operatorname{ord}(S)=2r-m$. A nonpositive result is impossible. Otherwise $S$ dominates $H$. In the $H$ equation the term $2y^2HS$ strictly precedes $tS,tH,t^2$, which is impossible too. Hence $H=O(t)$ and all of $L=O(t)$.

Set $(H,L)=t\ell$. The reduced scalar becomes
$$
t^7\Psi(f)+t^8 E(\ell,f)+O(t^9),\qquad \Psi(f)=C_7(0,0,f).
$$
At $f=0$ the order-seven scalar is zero and $E(\ell,0)$ is the ordinary eighth scalar on the corresponding second coefficients. To see this, the transverse terms in this path start at order two in $u$. The eleven cubic normal gradients and the two quartic normal gradients have been solved. The remaining gradients through order five vanish by the displayed scalar and its derivatives, including the longitudinal derivative in the original free chart. Equivalently the second coefficient is in $\ker J$ and satisfies the two fifth-order conditions. There is no constant shift of this coefficient from the two eliminations since the quartic and fifth sources vanish at $a$. Moving to the Čech splitting adds no second-order class by the absence of weight $2\operatorname{wt}(a)$. Changes starting at third order between two paths solved through degree five only change the scalar at degree nine or above. Indeed the first variation starts at $6+3$, and the quadratic difference at degree eight pairs a kernel change with the cubic Jacobian. The degree-seven scalar vanishes because the sixth source pairs to zero with $a$. Thus only the restriction of the ordinary eighth scalar to the active coordinates is needed.

At leading order the active gradients require $\partial_\ell E(\ell(0),0)=0$. The flat gradients imply $\Psi_f(f(s))=O(s^m)$. Since $f(0)=0$, differentiation in $s$ gives $\Psi(f(s))=O(s^{m+1})$ using $\Psi(0)=0$. Vanishing of the scalar now requires $E(\ell(0),0)=0$. This contradicts the ordinary critical-value identity. On this restriction $Y=(A,C,0,N)/t$ and $T=H/t$ at the origin. The scalar is $18T+Y^TMY/2+T^2(Y_1+Y_2)$. The active $T$ derivative forces $T\ne0$. The weighted Euler identity uses only active derivatives because all other weighted coordinates vanish. It gives $8E=108T$.

This argument leaves other projective directions, moving geometry and the comparison to a physical vacuum open. Its essential additional inputs are the regular slice comparison, the full chart derivatives and the flat-gradient condition. A failure of any of these would reopen the ramification question.
