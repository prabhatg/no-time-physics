# The root-normal overlap spectrum

**Analytical result.** For the free massless nearest-kernel D4 overlap in the one-zero range $r>0$, $0<\rho<2r$, the standard fermionic site test with integer time $t=x_0+x_1$ passes exactly for

$$
r\ge\sqrt2,\qquad 3\rho\le\max_{x>1}
h_r(x),\qquad h_r(x)=\sqrt2(x+2)\sqrt{x^2-1}-r(x-1)(x+5).
$$

This statement concerns the full free covariance on either side of the site plane, including the antiparticle sector. It does not assert a positive one-layer translation, positivity in a gauge background or an interacting chiral theory. A coordinate-normal site test can fail on the very same action. The derivation below uses exact symbolic identities, a separate sufficient-region certificate and an analytical spectral argument. It is not a full Lean proof.

## 1. Normalization and reflection

Use the [nearest Wilson kernel](../LAW-0296/rival.md) with dimensionless momentum, $d_i=\sin p_i\sum_{j\ne i}\cos p_j/3$ and $W=2-\sum_{i<j}\cos p_i\cos p_j/3$. Take $A=rW-\rho+i\gamma\cdot d$, $D=\rho(1+A/\sqrt{A^\dagger A})$. Set $p=(\omega+u,\omega-u,v,w)$, $q=\cos u$, $b=\cos v$, $c=\cos w$, $X=\cos\omega$, and $N=(1,1,0,0)/\sqrt2$. At fixed tangential momentum, site reflection swaps and negates the first two coordinates and sends $\omega$ to $-\omega$. The spatial plane waves use actual tangential projections, so alternating slice offsets are already included.

Define $R=-q(b+c)$, $Y=X-R$ and

$$
B=3(rW-\rho)=r(7-q^2-bc-X^2+2RX)-3\rho,
$$
$$
3d_N=\sqrt2\sin\omega\,Y,\qquad
3d_\perp=(\sqrt2\sin u\,[q+X(b+c)],\ \sin v\,[2qX+c],\ \sin w\,[2qX+b]).
$$

The transverse basis starts with $(1,-1,0,0)/\sqrt2$. Put $V=9d_\perp^2$, $T=B^2+V+2(1-X^2)Y^2$. Continue these polynomials bilinearly. On the real Brillouin torus $T>0$ by the zero classification, and the root is the positive one there. The inverse is

$$
D^{-1}=\frac{1}{2\rho}\left(1-\frac{3i\gamma\cdot d}{\sqrt T+B}\right).
$$

Use the Fourier convention $e^{ij\omega}$. For the reflected covariance $D^{-1}\gamma_N$ the required separations are $j=i+l$ with $i,l\ge1$. The contact term drops. Work first at generic spatial momentum away from the physical zero. All site tests use finite wave packets, and the isolated massless singularity is locally integrable.

## 2. A spectral criterion with a matrix sign

Suppose $r>\sqrt2$ and for every spatial momentum there is a point on each of the two rays

$$ X>\max(1,R),\qquad X<\min(-1,R) $$

where $T<0$. The leading coefficient of T is $r^2-2>0$. Also $T(R)>0$ because $B(R)>0$. Indeed $q^2+bc-q^2(b+c)^2\le1$, using $bc\le (b+c)^2/4$ and checking $q^2=0,1$. Thus the four roots are simple and real, with two on each ray. They bound two disjoint cuts.

Let $H(z)=(\sqrt{T(z)}+B(z))/(z-R)$ and $F=1/H$. Continue the root from the central interval. The upper boundary value of the root on each cut is $-i\operatorname{sgn}(x)\sqrt{-T(x)}$. Consequently $\operatorname{Im}H(x+i0)<0$ on both cuts. Its real pole at R has positive residue. At infinity its linear coefficient is $-(r+\sqrt{r^2-2})$. Subtract this linear polynomial part and the pole, then use the Cauchy formula around the cuts. Each of the linear, pole and cut terms has nonpositive imaginary part in the upper half-plane, and the linear term is strict. Thus H has no nonreal zero. On each real gap its derivative is strictly negative, so a zero there is simple.

It follows that F has positive imaginary part in the upper half-plane and vanishes as $1/z$ at infinity. The same Cauchy formula gives

$$
F(z)=\int\frac{d\mu(x)}{x-z},\qquad
\mu'(x)=\frac{|x-R|\sqrt{-T(x)}}{\pi[B(x)^2-T(x)]}\quad\text{on the cuts}.
$$

For a gap zero $H(x)=0$ add a positive atom $-1/H'(x)$. If B vanishes at a simple cut endpoint, F has at worst an integrable inverse square root. There is no atom at R. The open unit interval contains no poles at generic spatial momentum since the only free overlap zero is at the origin. If $|x|>1$ and $x(x-R)\le0$, then $-x^2+2Rx\ge x^2>1$, so $B(x)>0$ and the central real branch cannot give a pole. Thus on the support, $\operatorname{sgn}x=\operatorname{sgn}(x-R)$.

For the full matrix use $1/(\sqrt T+B)=F(z)/(z-R)$. Because $F(R)=0$, the spectral measure for this last function is $d\mu(x)/(x-R)$. Write $s=\operatorname{sgn}x$, $L=\sqrt{x^2-1}$ and $\lambda=x-sL$. The reflected Fourier matrix for $j\ge2$ is

$$
\frac1{2\rho}\int \lambda^j
\frac{s}{(x-R)L}
\left[\sqrt2\,s L(x-R) I-3i\gamma_\perp\cdot d_\perp(x)\gamma_N\right]d\mu(x).
$$

This follows from the inside-unit-circle pole of $1/(x-\cos\omega)$. The trigonometric numerator has degree at most two, so no origin residue is left at these separations. The Hermitian spatial term squares to $V(x) I$. On a cut $T\le0$, and at a pole $T=B^2$, hence $2L^2(x-R)^2\ge V(x)$ in both cases. The bracket and the scalar prefactor are positive semidefinite and nonnegative respectively. The factors $\lambda^{i+l}$ are outer products even at negative λ. The reversed covariance with the fermionic minus sign reverses the spatial term, which gives the same test. By free Wick contraction the reflected norms of normal-ordered products are Gram determinants. This proves site positivity. Two layers give a nonnegative spectral factor $\lambda^2$. A negative λ alone does not signal a negative norm.

## 3. Two independent sufficient-region checks

**Bernstein certificate.** [window.py](window.py) and [its log](window.log) cover the spatial cube by exact rational subdivision. On each leaf the program verifies one fixed $X>1$ with $X-R>0$ and strictly negative T throughout the leaf and at all four parameter corners. Convexity of $B^2$ in $(r,\rho)$ extends the sign through the rectangle $3/2\le r\le2$, $0<\rho\le1/10$. The left ray follows by $X\to-X$, $q\to-q$. The corner $\rho=0$ is used only for the polynomial inequality. This is already sufficient to exhibit a positive region independently of the sharp reduction below.

**Analytical reduction to zero spatial momentum.** Rotate variables to $a=q$, $b'=\cos((v+w)/2)$, $c'=\cos((v-w)/2)$. In this subsection alone drop the primes on the new b and c and put $x=X$. Define

$$
S=x^2+a^2+b^2+c^2+4xabc,\qquad
D_*=\sum_{y\in\{x,a,b,c\}}(1-y^2)(y+2\!\prod_{j\ne y}j)^2,
$$

where the sum and product count the four positions including repeated values. Then $3W=8-S$ and $9d^2=2D_*$. Hold $S>8$ fixed and solve for the positive x. It obeys $x>1$ and $x+2abc>0$. The maximum of $D_*$ occurs at $a=b=c=1$.

To see this put $A_1=a^2+b^2+c^2$, $J=a^2b^2+b^2c^2+c^2a^2$, $C=(abc)^2$, $t=xabc$. Expansion gives

$$
D_*=S-S^2+(12+4S)t+(2A_1+4J)(S-A_1-4t)+2J+4C-16t^2.
$$

At fixed magnitudes the two values of t have sum $-4C$. The secant slope for $D_*$ as a function of t is $12+4S-8A_1-16J+64C$, at least 12 by checking the eight vertices in the squared variables at $S=8$. Thus one may take $a,b,c\ge0$. At fixed S,

$$
(x+2abc)\partial_a D_* =4(x^2-a^2)
\left[bc(a^2+x^2+3-b^2-c^2-4b^2c^2)+ax(1+2b^2+2c^2-4b^2c^2)\right].
$$

The bracket is bounded below by $bc(a^2+x^2+ax-3)\ge0$ since $a^2+x^2+4ax\ge S-2>6$ and $a^2+x^2\ge2ax$. Permute a,b,c to finish. [Exact identities and bounds](identity.py) use a different computation from the Bernstein boxes.

At $a=b=c=1$ use $x_0>1$ with $S=x_0^2+4x_0+3$. There
$$
T_0(x_0)=[r(1-x_0)(5+x_0)-3\rho]^2-2(x_0^2-1)(x_0+2)^2.
$$
It is negative precisely when $3\rho<h_r(x_0)$. The fixed-S comparison keeps B constant and can only decrease T, giving the required right point at every spatial momentum. Reflection in X and a supplies the left point. For instance $x_0=7/6$, $r=2$, $\rho=1/10$ gives $T_0=-27437/16200$.

## 4. Necessity, including the boundary

Site positivity forces the normalized spin trace at positive times to be a positive Hankel sequence starting at separation two. Write the Fourier coefficients of $-i\sin\omega F(\cos\omega)$ as $f_j$, suppressing the positive factor $\sqrt2/(2\rho)$. By the Hamburger moment theorem, $f_{j+2}=\int z^j d\nu(z)$ with $\nu\ge0$. Exponential decay at gapped spatial momentum forces support in a compact subset of $(-1,1)$ by the even moments. Summing the sine series gives
$$
F(X)=2f_1+2\int\frac{2X-z}{1-2Xz+z^2}\,d\nu(z).
$$
This continuation has no off-real branch point. Therefore a simple nonreal zero of T away from $Y=0$ excludes positivity. Such a zero persists under small spatial changes, which avoids relying on a measure-zero fiber.

* For $r<\sqrt2$ take the original $q=b=c=0$. Then $T=[r(7-X^2)-3\rho]^2+2X^2(1-X^2)$. The polynomial in $X^2$ has strictly positive constant and negative leading coefficient. Its negative root gives a simple imaginary pair in X.
* For $r\ge\sqrt2$ and $3\rho>\max h_r$, the zero-spatial polynomial $T_0$ has no root for $x>1$. It is positive on $[-2,1]$. On $[-2,-1]$ the squared scalar exceeds $4r^2$ while the magnitude of the negative term is at most 6. For $z=-x-2>0$, $K=9r-3\rho>0$,
$$
T_0=(r^2-2)z^4-8z^3-(6+2rK)z^2+K^2 .
$$
For $r>\sqrt2$ there are exactly two positive z roots by signs at zero, $\sqrt{K/r}$ and infinity and Descartes' rule. For $r=\sqrt2$ the cubic has exactly one positive root. In both cases a simple complex pair remains. The gapped-neighbor argument applies despite the massless pole at zero spatial momentum.
* Equality $3\rho=\max h_r$ and the line $r=\sqrt2$ inside the region follow by limits from strict positive parameters. For each gapped fiber the real-frequency covariance is continuous in the parameters. The free massless singularity is isolated and of order $1/|p|$ with bounded coefficient on compact subsets of the one-zero range. Finite test Gram matrices are therefore continuous. The positive cone is closed.

The maximum is unique. The derivative starts positive infinite and ends negative. Moreover $h_r''=\sqrt2(2x^3-3x-2)/(x^2-1)^{3/2}-2r<0$ by $(1-1/x^2)^{3/2}\ge1-3/(2x^2)$. The [Arb log](identity.log) encloses $\rho_*(r)$ at $r=\sqrt2,1.5,2,3$ as approximately 0.416151, 0.383179, 0.268125, 0.171590 respectively. The zero-spatial test is decisive here only after proving the global fixed-S inequality.

## 5. Neutral probes

In an excluded case a negative one-particle Gram direction can be paired with a positive antiparticle direction to give a negative **globally neutral** reflected norm. At small spatial momentum a positive direction exists from the physical Dirac pole. For example, in the zero-spatial trace the $1/(i|n|\omega)$ singularity contributes $1/(2|n|)$ at large positive separation in the symmetric Fourier prescription, with the smooth remainder tending to zero. The trace at fixed positive separation is continuous in the small spatial limit by the sine factor and Dirac normalization. A sufficiently narrow packet therefore has positive norm. Normal-order a bilinear of the two smeared fields on the positive side. Wick contraction across the reflection leaves the product of their two norms since anomalous contractions vanish by charge symmetry. An overall disconnected subtraction is necessary. This argument uses the free global charge. A separated bilinear in a dynamical gauge theory needs transport or dressing and has not been shown to give the same sign.
