# Why the scalar continuum limit is singular

[Protocol](forecast.md) · [Follow-up](extension-plan.md) · [Class test](rival-plan.md) · [Arb series](spectrum.py) · [Global bounds](winding.py) · [Signed layers](signed.py)

## The generating rule

Use signature −+++, c_light=ℏ=1. Put lengths in units of ℓk, density ρ=r⁴ with r=ℓk/ℓ. Reserve c for √6/(2π). On a finite order, let $n_{ij}$ count events strictly between $j\prec i$. All other pairs have zero weight. Set

$$X_{ij}=\frac{w(n_{ij})}{2\pi\sqrt6\,r^2},\qquad
G=F(X)=D I+X+c\log(I+U X),\qquad K=G^{-1}.$$

Take $D=\sqrt6/4$ and $U=0.344043410837\ldots$ from [LAW-0301](../LAW-0301/matter.md). U here is a dimensionless squared mass endpoint. Both functions are exact polynomials modulo $X^N=0$. Sources J produce records φ=GJ. Our proposed gravity statistic uses the same K acting on 1. Bare links have $w(0)=1$ and all other entries zero. The second rule replaces the first two entries with 3, −4. The weights depend only on the order. Positive and negative weights refer to amplitudes.

This extends the causal-set propagator construction reviewed by [Nomaan X, Dowker and Surya](https://arxiv.org/abs/1701.07212). The logarithm integrates the retarded massive responses $X(I+sX)^{-1}$ from 0 to U. No independent mass-by-mass inversion is needed. Full quantum dynamics and a positive Hilbert space would require more than a retarded matrix.

**Mean identity.** In a finite causally convex Minkowski region, condition on the endpoints. Along a chain the open successive intervals are disjoint and contain no other forced chain point. Poisson factorial integration therefore replaces each power of X, acting on a deterministic input, by the same convolution power of the mean kernel. Include ρ once per summed event. With $a=\pi/24$, $v=a r^4\tau^4$ and τ timelike separation, the kernel inside the past cone is

$$L=\frac{r^2}{2\pi\sqrt6}e^{-v}P(v),\qquad P=1\ \text{or}\ 3-4v.$$

The factorial bound from integration over ordered times on a finite slab dominates geometric coefficient growth, even with absolute weights. This argument applies to K too. A generic expectation of an inverse would not factor. For a spatially homogeneous input on the full past, take the Laplace transform first at sufficiently large positive real part. Absolute convergence there defines the analytic germ. Continuation tests whether a tempered retarded mean can exist. The test is independent of diagonalizing any finite triangular matrix.

## Spectral obstruction

With $z=|\mathbf k|^2+p^2$ for Laplace variable p, the hyperbolic radial transform gives $x_r(z)=x_1(z/r^2)/r^2$ with

$$x_1(w)=\frac{2}{\sqrt{6w}}\int_0^\infty t^2 K_1(t\sqrt w)e^{-at^4}P(at^4)\,dt.$$

At zero spatial momentum integrate the rapidity using $\int_0^\infty e^{-q\cosh u}\sinh^2u\,du=K_1(q)/q$. Use the principal square root. Both weights have the same massless residue since the half-order gamma moment multiplies by $3-4/2=1$. Both recover $x_r(z)\to1/z$ at fixed positive z in the dense limit. LAW-0301's positive continuum function follows.

For any finite r and positive z, $0<x_r\le4r^2/(\sqrt6 z^2)$ on bare links by dropping the exponential. The signed kernel has the absolute upper bound three times as large since $|(3-4v)e^{-v}|\le3$. Its transform is positive on the positive axis by integrating $d(t^3 e^{-at^4})$ against decreasing $K_1$. Therefore $0<F(x_r)-D\le(1+cU)x_r$. A positive Källén–Lehmann representation with this contact and a unit massless atom requires $F-D\ge1/z$. This fails for **every finite density**. At r=1.5 and z=10 the dimensionless quantity $z(F-D)$ is .299625 for links and .698795 for signed layers. At r=4 the signed result is 1.14243, yet higher momentum must fail. See the [full grid](spectrum.log).

This test assumes a continuum translation-invariant spectral representation up to arbitrary spacelike momentum. It does not exclude a limited-band effective description or a quantum theory defined differently on each order. More generally a uniformly bounded interior retarded function with no light-cone distribution has transform $O(z^{-2})$ on the positive axis by the same integral. No finite collection of bounded Poisson layers followed by a dressing analytic at zero can supply the missing $1/z$ tail.

## Uniform complex count

The following is an analytical argument with interval-certified inequalities. It distinguishes a failure of positivity from a growing response. The [Bessel series](https://dlmf.nist.gov/10.31) gives

$$x_1(w)=1/w+\sum_{k\ge0}(b_k+c_k\log w)w^k.$$

For $u=(k+2)/2$, define $A_k=\Gamma(u)/(4\sqrt6\,a^u 4^k k!(k+1)!)$ and $H=1$ or $3-4u$. Then $c_k=A_kH/2$ and

$$b_k=A_k\left[\frac{H'}4+H\left(\frac{\psi(u)-\log a}4-\log 2-\frac{\psi(k+1)+\psi(k+2)}2\right)\right].$$

On bare links $c_0=c,\ b_0=-b$ with b from LAW-0301 by the digamma recurrence. The log term in F at small z has coefficient $c(r^{-2}-1)$. It cancels at r=1. Switching layers changes $c_0$ to −c. This motivates the two linear constraints on signed weights, unit residue and reversed log coefficient.

For k≥96 bound both series coefficients with the gamma factors above. The padded majorant $128(k+1)^4 A_k 21^k$ covers each tail term and derivative used here. For the lip polynomial only its real variable and derivative enter. For the complex local disks $|w|>.0003$, $|w|<21$, $|\log w|<13$ and one may use $k\,21^{k-1}$ for the differentiated power. The digamma recurrence gives $|\psi|\le k+2$ at these arguments. The two-step ratio is below $21^2\,8/(2\cdot97^3)<1/2$ by the gamma recurrence. Twice the first two bounds sum to less than $8\times10^{-120}$. Absolute convergence on compact subsets justifies the series integration. The [local test](spectrum.py) compares the linear term on a radius $10^{-16}$ circle against the center residual and derivative variation, including both tails. The failed Newton trials for signed weights are retained. The global count below resolves them.

For $E\ge.52$ count the solutions $x_r(z)=-E$ in the upper half-plane with $w=z/r^2$. On a semicircle use

$$Q(w)=w(E r^2+x_1(w)),\qquad Q(0)=1.$$

A [Bessel integral](https://dlmf.nist.gov/10.32) gives $|K_1(q)|\le1/|q|+\sqrt{\pi/(2|q|)}$ for Re q ≥ 0. Indeed use the representation with prefactor $\sqrt{\pi/(2q)}e^{-q}\,2/\sqrt\pi$ multiplying $\int_0^\infty e^{-t}\sqrt t\sqrt{1+t/(2q)}\,dt$, bounding the last square root by $1+\sqrt{t/(2|q|)}$. Thus $|x_1(w)|\le B_0/|w|+B_1/|w|^{3/4}$. Integrate the two powers against the absolute radial weight, splitting the signed case at v=3/4.

| Layers | Exterior radius | Upper bounds on B₀, B₁ | Bound on exterior |
|---|---:|---|---:|
| [Links](winding.log) | 6 | 1, 1.308 | .508 |
| [Signed](signed.log) | 18 | 2.406, 3.161 | .496 |

No zeros lie outside. The upper arc goes from positive to negative real w with Q within a right angle of w. On the return lip $w=-t+i0$ the imaginary part of Q equals $-\pi t\sum c_k(-t)^k$. The positive return segment has Q positive. Indent zero by continuity of Q. Count crossings of the negative real axis, downward positive. To count net crossings, deform the arc image within the right-angle bound to a linear change of argument between its endpoints. This preserves winding.

* Links have strictly positive lip polynomial on [0,6]. Every degree-95 Bernstein coefficient exceeds .04 with the tail. The arc ends below the negative ray, and the lower return goes to 1. Total winding one.
* Signed layers have signs −,+,−, with roots $t_1=1.51021464422\ldots$ and $t_2=13.63165705455\ldots$. Bernstein bounds on three intervals and derivative signs on the two gaps isolate them. The values of $-\Re x_1$ there are $A=1.523632061615\ldots$ and $-.233823642714\ldots$. The arc ends above the ray. Returning from 18, the crossing at the larger root contributes +1. The smaller contributes −1 only for $E r^2>A$. Equality is a boundary zero. Thus there is exactly one simple upper root below threshold and none above it.

For F use $E=1/U=2.90660995\ldots$ for the logarithmic endpoint. For its inverse use the unique q satisfying $D-q+c\log(1-Uq)=0$, giving $q=.53334246686\ldots$. The principal F as a function of x has imaginary part of the same sign as Im x, and is strictly increasing on the real domain. For links the preimage of the principal cut is a single simple slit indexed by $E\ge1/U$, ending at w=0 as E grows, by uniqueness and the exterior and lip bounds. The inverse pole at E=q lies off this slit and is accessible from positive w. For signed layers the slit has no upper point. Complex conjugation supplies the lower half. At zero spatial momentum the upper root gives $\Re p=\Re\sqrt z>0$.

| r | Bare matter branch growth | Bare inverse pole growth | Signed inverse pole growth |
|---|---:|---:|---:|
| 1 | .113809 | .523741 | .624758 |
| 1.375 | .068087 | .453542 | .347291 |
| 1.5 | .058061 | .427066 | .223029 |
| 4 | .008027 | .105131 | absent |
| 16 | .000485 | .006253 | absent |

Units are inverse ℓk. A logarithmic branch is not a pole. Differentiating F with respect to U gives $c x/(1+Ux)$ with a simple pole. No dominant late growth on a typical realization is inferred. For signed layers the inverse threshold is $\sqrt{A/q}=1.690195607746\ldots$. Absence of off-axis singularities alone does not prove a positive quantum theory.

## Beyond a single fit

Replace the log by $\int_{[0,U]} x/(1+sx)\,d\mu(s)$ for any nonnegative measure of mass at most cU. For a zero at x=−E the increasing function $E+\int E/(1-sE)\,d\mu$ reaches D by E=D. Hence

$$D\ge E\ge\frac{D}{1+cU/(1-UD)}>.5234.$$

The same inverse obstruction holds for the **entire class** on bare links, including zero extra mass. The cut of any member is contained in the preceding slit. This assertion is about the inverse. The logarithmic endpoint requires the specified flat mass measure. [Lean](Links.lean) checks the finite weighted bound and scalar consequences. The integral extension, analytic continuation and argument principle are written proofs.
