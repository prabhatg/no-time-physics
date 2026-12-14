# A finite branch from directed extensions at 0111

Use the ordered resolution and zero-based invariant basis of [LAW-0146](../LAW-0146/method.md). Write $\alpha=a\,a_{12}+b\,a_{13}+s\,a_{16}+r\,a_{17}$ at $F=x_1y_1+x_2y_2+x_3y_3$. Only the last three coordinates enter F. All four parameters are complex. The result below describes an actual family of bundles near the origin, without extrapolating the first derivative of a mass matrix.

## Why the twist terminates

In the two-column Euler–Jacobian monad let B be the subcomplex with the y Euler generator, y coordinates, y cubic and mixed normal. Let A be the quotient retaining the x Euler generator, x coordinates and x cubic. The untwisted differential is block triangular, including in the lifted Koszul module. The quotient A represents the pulled-back tangent of the x cubic surface S. The subcomplex B represents $[T_T|_X\to\mathcal O_X(1,1)]$ in degrees 0 and 1, with the tangent pulled back from the y surface T.

Every one of the four lifted cochains acts **only from A into B**. The code checks the support of every term, closure and all sixteen ordered zero products before cohomology. The original extension class $u:A\to B[1]$ therefore becomes $u+\alpha$ with no quadratic correction. Its shifted cone is a perfect complex over the affine parameter space. Equivalently, form the extension on the product with parameter space by taking the linear combination of pulled-back derived morphisms there. This gives a finite algebraic construction. All morphisms descend to the quotient because they are invariant. The K-class and determinant stay fixed.

On charged cochains let $L_\alpha$ denote left cup action. For the original Čech transfer with inclusion I, retraction P and contracting homotopy H, the new finite differential is exactly
$$D_\alpha=D+P L_\alpha I.$$
Indeed H preserves B, so $L_\alpha H L_\alpha=0$. [twist.py](twist.py) constructs all columns and checks square zero and character preservation. The four perturbations have 1, 1, 3, 3 nonzero finite entries respectively. [Rational rank checks](twist.log) include the origin, every axis, cancellation of a proposed rank-two lift when $b=0$, two nonunit rational points on the s line and two generic joint choices.

For all coefficients, the long exact sequence of the extension determines the ranks. $H^1(A)$ is the four-dimensional cubic-deformation space on S, and $H^2(B)$ is the seven-dimensional divisor space from T. Also $H^0(A)=H^3(B)=0$. These follow from restriction, Künneth and the positive mixed normal line as in [the earlier calculation](../LAW-0145/deformations.md). The untwisted connecting map is zero because the space of sections of the mixed normal contributes fifteen modes and each surface contributes four, accounting for all 23 modes. Consequently $H^1(V_0)\to H^1(A)$ is onto and $H^2(B)\to H^2(V_0)$ injects. The connecting map of the new extension is linear in its class and its rank equals that of the induced cup on the untwisted groups. Its only nonzero blocks in the transferred bases are
$$
L_{(1,8),(10,5)}=\begin{pmatrix}a&b\\ r&0\end{pmatrix},\qquad
(k=1)_{9,13}=-s,\qquad (k=2)_{10,12}=s.
$$
Set $\ell=2$ if $br\ne0$, otherwise $\ell=1$ if any of $a,b,r$ is nonzero, and zero otherwise. Set $k_s=1$ for nonzero s, zero at s=0. The character triples are
$$
h^1=(9-\ell,7-k_s,7-k_s),\qquad h^2=(6-\ell,4-k_s,4-k_s).
$$
This identity applies to hypercohomology everywhere, and to ordinary bundle cohomology on the locally free locus. For $s=2/7$ alone the triples are $(9,6,6)$ and $(6,3,3)$. At $(1/7,-1/5,2/7,1/3)$ they are $(7,6,6)$ and $(4,3,3)$. In the assumed supersymmetric gauge window the latter pattern gives $b_C,b_L,b_R=(18,21,21)$.

## Locally free locus and an actual bad fiber

On a contractible affine chart the cone reduces to the local monad. Evaluate the chart-degree-zero component after killing exterior generators on X. The new entries change only the x-coordinate contributions to the y and mixed normal rows. Euler injectivity is unchanged. Rank loss requires $d_yF$ proportional to the y Fermat row. In the conventions with cubic derivatives divided by three, rescale to $y_0=0$ and $x_i=y_i^2$ for $i=1,2,3$. The proportionality cannot be zero because the x cubic misses the remaining axis. Subtract the y cubic row from the mixed row and compare its x part to $x_i^2$. Neither a nor b affects this test.

* When $y_1=1$, write $y=(0,1,u,v)$ and $x=(w,1,u^2,v^2)$. The remaining x row is
$$
(2su^2v^2+r(v^3-u^3),\ 1,\ u+w(ru-sv^2),\ v-w(su^2+rv)).
$$
Equality with $(w^2,1,u^4,v^4)$ forces $rw=2(u^3-v^3)$, $sw=-3uv$ and $(2s^3+27)w^3=-54$. Eliminating w gives $27r^6(2s^3+27)=16(9-2s^3)^3$.
* Otherwise $y=(0,0,1,v)$ with $v^3=-1$ and $x=(w,0,1,v^2)$ with $w^3=-2$. The residual row is $(-2sv^2,0,1,v+2sw)$. Rank loss requires $2s^3+1=0$. For $v=-1$, $s=-w^2/2$ gives an actual singular fiber.

Both necessary conditions are checked by exact polynomial reduction with no divisions by possibly zero variables. Thus outside the union of these two exceptional loci the cone is a vector bundle of rank three. On the s axis all rational values are safe since neither $-1/2$ nor $9/2$ is a rational cube. The singular control is why a cochain square of zero alone cannot guarantee a smooth bundle for every parameter.

## Scope of the vacuum claim

At a fixed invariant interior polarization, slope stability of the irreducible tangent bundle is open in this family. Thus sufficiently small parameters, including nonzero rational choices in every displayed direction, give stable zero-slope bundles with a Hermitian Yang–Mills solution. Descent preserves stability here since a destabilizing subsheaf would lift. This supplies classical D-flatness at the charged origin and integrability supplies bundle F-flatness. The size of the stable neighborhood is unknown. The finite test values certify cohomology and local freeness, without claiming stability at any particular order-one coefficient.

Upper semicontinuity excludes $s\ne0$ from the closure of the specified generic family that retains seven copies in each colored sector. This alone does not exclude all other continuations, establish a unique stabilized complex structure, or fix a physical mass scale. Conversely, a first-order rank alone would not exclude obstructions. The directed extension is what makes the nonzero colored response exact here.
