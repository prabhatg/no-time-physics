# Can motion starting at second order repair the mixed tangent?

**Conditional exclusion.** Let the bundle start with $t a$ for $a=a_{16}+3a_{21}+a_{24}$. Allow all nine shape coefficients to start at $t^2$ and permit arbitrary later coefficients of bundle and shape. In the classical model below, no ordinary jet solves both gradients through order seven. We do not locate the earliest possible failure for every moving jet. In fact one cannot even solve the bundle through seven and the shapes through six. The [fixed-shape argument](shapes.md) already fails at order six.

## Model and comparison

Work over the complex numbers. Use the invariant resolution at 0111, the moving tangent reference at each shape, zero charged fields, and no extra superpotential. Write $u$ for the 26 bundle coordinates, $v$ for eight tangential shape coefficients ordered $X_0,X_1,Y_0,Y_1,b_{01},b_{10},b_{22},b_{33}$ and $b_{00}$ for the remaining shape. Normalize the nonzero common trace factor to one.

Assume a regular cyclic reduction with the leading unsolved bundle class paired by Serre duality, and the mixed shape derivative paired as in the [twisted computation](shapes.md). Require $W(0,z)=W_u(0,z)=0$ for any geometry $z$. In particular one cannot add a shape-only constant. The integer below uses the chosen residue, parametrization and basis. Its nonvanishing is the invariant claim.

The [smooth comparison](../LAW-0148/review.md) uses a double Čech resolution enlarged by smooth forms, partition of unity, and equivariant linear splittings. Here replace $d$ by $d_z=d+\sum z_i U_i$. Each perturbation is global, has positive parameter order, is an odd derivation and has zero integrated trace. The same order-by-order gauge argument applies because at each new degree the equation for the unknown coefficient still uses $d$. In a cyclic model the functional is the integrated supertrace of $A d_z A/2+A^3/3$. Its bundle variation pairs with $d_z A+A^2$. The first obstructed curvature is unchanged by conjugations starting at positive order. Equivalently eliminate contractible modes with a cyclic splitting and use the resulting formal scalar on cohomology. We require this comparison in families, including its shape derivative. This is an analytical assumption for applying the calculation to an effective theory. No cyclic permutation of an intermediate ordered Čech residue is used.

## First velocities

Write $M(u)$ for the normal mixed response, $g=M(a)=e_{15}-2e_{23}+2e_{25}$. The order-two equation forbids a normal velocity. For tangential velocity $v$ and second normal coefficient $\nu$ the next bundle source is
$$
R(a,v)+B(a,v,v)+\nu g.
$$
Here $R$ has two bundle inputs and one shape, while $B$ has one bundle and two shape inputs. They include the negative primitives of the prior source. [The universal table](boundary/mixed.cpp) uses both products and both parts of the varying differential. Rows 3, 19, 13 and 22 give $-2b_{10},4b_{01},-10Y_0/3,2X_0/3$ respectively. Then $\nu=0$. The [fourth-order boundary calculation](boundary/order4.md) specializes polynomially at $x=y=1,u_{11}=u_{18}=0$ for this test, so the four remaining velocities can pass this early step. This specialization uses no inverse of $u_{18}$. The following higher-order argument sets those first velocities to zero. Extending it to nonzero velocities is an open problem.

## Elimination for delayed motion

Use the [LAW-0148 notation](../LAW-0148/README.md) $J=Dp(a)$, $K=\ker J$ in column form, $L$ the padded inverse, $F=Df_4(a)K$ and $D=KN$. The reduced bundle sign begins with $-p$. Let $C v=R(a,v)$ here with eight columns. For tangential shape $t^2 v$ the fourth bundle equation reads
$$
J b=C v+g m
$$
with $m$ the third normal coefficient. We have $K^T(C,g)=0$, $C^TLC=0$, $g^TLC=0$, $g^TLg=64/55$. The normal gradient at order three is $g^Tb$. Its constant vanishes on the fixed control and $t^2 v$ cannot yet enter directly, since shape derivatives of the scalar start with at least two bundle factors. Thus $m=0$. Write the normal shape as $t^4 n$.

At order five take $b=Ky+Vv$ with $V=LC$. In addition to the fixed terms $Fy-D^2p(a)[Ky,Ky]/2$, the source before subtracting $Jc$ is
$$
S v+ng + R'_u(a,v)Ky-D^2p(a)[Ky,Vv]
+R'_u(a,v)Vv+B(a,v,v)-D^2p(a)[Vv,Vv]/2 .
$$
[response.cpp](response.cpp) computes $S$ by shifting each input one order later and reading the linear sixth source, including its compensator. The last three terms sum to $-g b_{01}b_{10}$. All additional terms project to zero under $K^T$. Thus the two fifth constraints are unchanged. Write $b=Dz+Vv$, with 13 coordinates $z$ now reserved for the second bundle addition. Take $c$ equal to $L$ times the complete source plus a free kernel vector. [fast.py](fast.py) generates these coefficients. A term $t^3 v'$ in the shape adds $Vv'$ to $c$, equivalently substitute $v(t)=v+t v'+\cdots$.

## Why degree eight suffices

Take the smooth scalar on this family solved through bundle order five, initially with constant parameters. Write $P_j=[t^j]W$. Through scalar order eight it is independent of all further free choices. At fixed $z,v,n$ vary the kernel part of $c$ and the later additions, rebuilding the primitives. Along this variation curvature starts at six and the bundle change starts at three. At fixed shape, changing $z$ starts at two. Hence the coefficients below eight are independent of $z$ and
$$
\partial_z P_8=D^T R_6.
$$
These statements also follow by working modulo the next order in the smooth gauge argument. The same identities apply after substituting parameter series. A solution through bundle degree six can be used at a test point when differentiating in the shapes, because the otherwise free later choices can be taken to match that solution.

[full.cpp](full.cpp) computes the mixed linear and quadratic terms with all 22 parameters. It verifies each lifted equation through five on cochains, then pairs the sixth source in both orders. [tensors.cpp](tensors.cpp) supplies the unmixed terms. The only possible further contribution to the projected gradient is cubic. With $c_2$ the parameter-quadratic part of $c$, it is the projection of
$$
-p(b)-D^2p(a)[b,c_2]+R(b,v)+R'_u(a,v)c_2+B(b,v,v).
$$
It vanishes identically by [exact polynomial reduction](reduced.py). This degree bound follows by substituting the series into the reduced residual. A free fourth addition enters through $-J$ and drops out. Higher maps at degree six have at most two extra orders above their minimum fourth order. The normal term $t^4nM(u)$ contributes at most quadratically. Terms at cubic order in the residual are universal because the quadratic obstruction restricted to tangential shapes is zero.

Put $T=z_9$, $Y=(z_1,z_2,z_{10},z_{11})$, $\Delta=n-b_{01}b_{10}$ and $\ell=(-31,31,-32,24)^T/55$. Integration gives
$$
P_8=18T+\tfrac12Y^T H Y+T^2(z_1+z_2-X_1/3)+\Delta\ell^T Y+U_8(v,n),
$$
$$
275 H=\begin{pmatrix}-549&-276&-148&111\\-276&-549&148&-111\\-148&148&-96&72\\111&-111&72&-54\end{pmatrix}.
$$
The expression agrees with the independently polarized $X_1$ derivative at fixed geometry. We have **not** computed all the coefficients of $U_8$. The next argument is necessary to use the formula.

## The terms independent of the free bundle coordinates

Give weight one to $T,X_0,Y_0,b_{01},b_{10}$, weight two to the four $Y$ entries, $X_1,Y_1,b_{22},b_{33},n$. These are auxiliary Euler weights. They have no interpretation as dimensions of physical fields.

1. The scalar vanishes through degree six. At $v=n=0$ use the repaired solution through six, so even degree seven vanishes there. The normal derivative first enters the pulled-back scalar at order eight because its gradient through degree three is zero. Tangential gradients through degree three vanish. At degree four the possible changes from the fixed control are $C^T(b-b_{\rm fixed})$ and the derivative of $a^TB(a,v,v)/2$. Both vanish by the identities above and the [universal tensors](mixed.dat). The fixed value vanishes by the twisted test. Derivatives acting through the compensating bundle start only at scalar degree eight. This proves the claim for every $v,n$.
2. Rotate $x_0$ and $y_0$ together by a cube root of unity. The leading tangent has character 1, the top Laurent residue character $-2=1$ modulo three. Shape characters are 1 for $X_0,Y_0,b_{01},b_{10}$, 0 for the other tangents and 2 for the normal. The reported weights on the shape coefficients are precisely their orders in $t$ minus these characters. The chosen $J$ inverse respects the grading since each nonzero matrix pairing has complementary character. Equivalently choose an equivariant solve. A pure shape term of weight $d$ in scalar degree $j$ requires $j-d=1\bmod 3$. At seven this gives weight three for terms of degree one or two in the coefficients. At eight it gives weight four for degree two or three. The constant at eight is forbidden.
3. Linear terms of weight one at eight would spoil the argument. At the repaired fixed solution the derivative with respect to such a $v_i$ equals the order-six shape gradient, because the bundle solves through six and its parameter variation starts at two. Those four gradients all vanish by [the two ordered calculations](shapes.md). The known $z$ terms contain no such linear term at the origin of shape space. This fixes the four otherwise unknown coefficients.
4. The remaining risks are cubic terms of weight six at seven and quartics of weight seven at eight. Here use the lowest scalar, not phase counting alone. In reduced smooth coordinates the bundle begins with $t a$, the second coefficient is affine in the parameters, and the third has degree at most two. Its quadratic part comes from solving the projected fifth equation. At $z=n=0$ that part is $-Lg b_{01}b_{10}$ with the chosen free kernel zero. Regular coordinate changes preserving the reference and linear identification add at most a constant at second order and an affine term at third order. One may discard terms in $u$ from fourth order onward for scalar degrees through eight. The variation starts at four, the residual at six and the bundle Hessian at two, so even the quadratic error starts at ten.
5. With no normal shape, the lowest scalar has ordinary degree four. Its bundle derivative is $-p(u)+R(u,v)+B(u,v,v)$, with no integration constant by the reference assumption. Degree-five and higher scalar terms have parameter degree at most $j-5$ at order $j$, since each extra parameter costs at least one extra order. Therefore only the degree-four scalar can produce the two risky degrees. The tensors $R,B$ omit $X_1,Y_1,b_{22},b_{33}$ identically for **every** input. So do $Vv$ and the quadratic third addition. To reach degree $j-4$ every insertion must achieve its maximum parameter degree. Only weight-one shape variables can enter. A normal variable costs four orders and contributes at most degree three at eight through the leading cubic $b_{00}q(u)$. This proves the extreme weights are three and four respectively.

Consequently, in this chart the full scalar starts as $t^7 P_7(v)+t^8 P_8(z,v,n)$, where $P_7$ is weighted homogeneous of weight three and $P_8-18T$ of weight four. [The certificate](reduced.log) checks the known part of the identity, phase ranges and tensor absences. The scalar comparison and the bounds above are analytical.

## Later coefficients and the radial obstruction

Suppose both gradients vanish through degree six. Substitute $v(t)=v_0+t v_1+\cdots$, $n(t)=n_0+\cdots$. At a joint solution the parameter derivatives through scalar degree eight vanish since the parameter variations start at two or later. Thus, evaluated at the constant parameters,
$$
\nabla P_7=0,\qquad \nabla P_8+(\nabla^2 P_7)v_1=0,
$$
extending by zeros outside the eight tangents. Differentiating the Euler identity for $P_7$ shows that the Hessian term has zero contraction with the weighted Euler vector at this point. Also $P_7=0$ and $\nabla P_7\cdot v_1=0$. Therefore
$$
4P_8=54T,\qquad 18+2T(z_1+z_2-X_1/3)=0.
$$
In particular $T\ne0$. Taking the degree-seven coefficient of the derivative along the actual path gives
$$
\langle a,R_7\rangle=8P_8=108T\ne0.
$$
The shape velocity starts at order one in that derivative and its gradient vanishes through six. This rules out the seventh bundle lift conditional on joint success through six. It neither constructs a moving solution through six nor proves that degree seven is the earliest joint failure for delayed motion.

**Adversarial control.** On the slice $z_1=z_2=x$, $z_{10}=z_{11}=0$, add an allowed trial term $X_1^2/174$. At $x=1/3,T=1,X_1=29$ the active derivatives vanish. The scalar is $27/2$. A forbidden constant $-27/2$ would defeat the radial test without changing these derivatives. [Z3](solver.py) also drops individual Euler and stationarity hypotheses and finds countermodels. [Lean](Joint.lean) checks the last implications and the bounded modular alternatives. Neither verifies cyclic reduction.
