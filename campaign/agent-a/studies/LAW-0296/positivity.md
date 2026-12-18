# Can a longer symmetric fermion stencil restore positivity?

**Conditional analytical no-go.** On the even-sum D4 lattice consider one free Dirac spinor per site with finite support, translation invariance, full signed permutation and half-Hadamard symmetry, real scalar and radial vector hops

$$D(p)=m_0+\sum_{r\ne0}(b_r+a_r\gamma\cdot r)e^{ip\cdot r}=W(p)+i\gamma\cdot d(p).$$

Coefficients are constant on point-group orbits. Require a nonzero ordinary Dirac derivative with positive continuum normalization. Assume either a gap or only a simple physical massless Dirac zero at the origin. With the standard normal-gamma site reflection there is **no reflection-positive kernel of this form**, for either normal $n=e_0$ or $e_0+e_1$ and their point-group images. The proof below reduces arbitrary finite range to four shells. The radial assumption matters at long range. Multiple flavors with matrix hoppings, higher Clifford terms, nonlocal actions, other notions of positivity or a requirement only on interacting neutral composites are outside the result.

[Related work by Kulkarni](https://www.idrive.com/ssmtheory-physics/reflection-positivity-on-the-d4-lattice) discusses the two normal classes, one-sided propagation and numerical searches through four shells in rotated coordinates. We use an independent high-frequency support argument and an exact elimination. We make no priority claim. The gauge action itself passes the coordinate-plane [site test](gauge.md).

## 1. A positive finite-range propagator bounds the Fourier support of its denominator

Take time label $t=n\cdot x$, momentum $p=\omega n+k$, $k\perp n$, normal matrix $\gamma_N=\gamma\cdot n/|n|$, and $X=\cos\omega$. Let h be the largest temporal hop, which is positive by symmetry. Spatial plane waves are evaluated at the actual spatial projections of the sites on each slice. Their offsets cancel against the momentum factors in the convolution. Reflection maps the slice to its opposite with the same projections. Thus at each generic gapped k positivity of the reflected covariance requires the scalar Hankel matrix $[f_{i+j}]_{i,j\ge1}$ to be positive semidefinite, where

$$ f_j=\int_{-\pi}^{\pi}\frac{d\omega}{2\pi} e^{ij\omega}
 \frac{-i\sin\omega\, N(X)}{T(X)},\qquad
 T=W^2+d^2,\qquad d_N=\sin\omega\,N(X).$$

This is the normalized spin trace after multiplication by $\gamma_N$. The temporal reflection in the point group gives the even and odd polynomials. The degree of N is at most h−1. Infinite-volume plane waves can equivalently be approached by packets. The trace is nonzero as a function of frequency for generic k by the Dirac normalization.

A rational Laurent function without poles on the contour gives exponentially decaying Fourier coefficients satisfying a finite recurrence after finitely many terms. Thus the Hankel matrix has finite rank. Give formal vectors $e_i$ the indicated Gram matrix and quotient its null space. Index shift is symmetric by the Hankel property and therefore well-defined even on the quotient. Its finite-dimensional spectral resolution gives $f_{j+2}=\sum w_s z_s^j$ for $j\ge0$, $w_s>0$, real $|z_s|<1$. Summing the sine series gives

$$\frac{N(X)}{T(X)}=2 f_1+\sum_s 2w_s\frac{2X-z_s}{1-2Xz_s+z_s^2}.$$

An atom at zero contributes a linear term. For nonzero atoms the proper fraction is $(w_s/z_s^2)/(X_s-X)$ with $X_s=(z_s+1/z_s)/2$. The coefficients of $1/X$ all have the same sign. A nonzero ratio cannot decay as $1/X^2$ or faster, even with cancelled poles. Hence **$\deg_X T\le h$**. Fourier coefficients above h vanish identically since they vanish at generic k.

## 2. Why the top hop cannot hide from the zero-spatial-momentum test

Write the highest harmonics of W and $d_N$ as $w(k)\cos(h\omega)$ and $f(k)\sin(h\omega)$. Reflection pairs and radial hopping give the spatial vector harmonic $-(|n|/h)\nabla_k f\,\cos(h\omega)$, up to the choice of Fourier sign. Indeed the sum of the forward vector coefficients normal to the slice is proportional to the same scalar generating function whose tangential derivatives give the spatial components. The coefficient at frequency 2h in T must vanish, so

$$ w^2+\frac{|n|^2}{h^2}|\nabla_k f|^2=f^2.$$

If f vanished at any real k, integrating $|\nabla f|\le h|f|/|n|$ along straight lines would force it to vanish everywhere by Grönwall's inequality. Then w and all highest hops would vanish, contradicting h. In particular $f(0)\ne0$. When h is odd, shifting spatial momentum by $\pi(0,1,1,1)$ for the first normal or $\pi(1,-1,0,0)$ for the second reverses f by the parity of each hop. This would force a zero. Therefore h is even.

## 3. The spin-resolved width bound

At k=0 all transverse components vanish by the stabilizer of the normal. Put $z=e^{i\omega}$ and choose $\sigma=\pm1$ so that $D_\sigma=W+\sigma i d_N$ has nonzero coefficient at $z^h$. Its partner is $D_\sigma(1/z)$. Since $T=D_\sigma(z)D_\sigma(1/z)$ has degree at most h, the lowest exponent l in $D_\sigma$ is nonnegative. Write $D_\sigma=z^l Q(z)$, $Q(0)\ne0$.

The two reflected spin covariances are $\sigma/D_\sigma(z)$ and $-\sigma/D_\sigma(1/z)$. For a massless mode use differences of adjacent time tests before taking $k\to0$. This multiplies the Fourier integrand by $(z-1)^2$, removes the origin pole, and is dominated near zero by a constant times $\omega^2/\sqrt{\omega^2+|k|^2}$. The same filter can be used in the massive case. The shifted Hankel representation still applies.

* Every nonzero root r of Q strictly inside the circle contributes in the first channel. Every root outside contributes at its reciprocal in the second. Real exponential sums require simple real roots. A repeated root would give a polynomial times an exponential, and a nonreal root a nonreal pole of the generating function. The filter cancels only the physical root 1. That root is simple with $D_\sigma'(1)=\sigma|n|$ in normalized units.
* For a simple root the sign of the weight in either channel is the sign of $\sigma r/D_\sigma'(r)$, since the derivative in the reciprocal channel reverses the spin sign. The filter multiplies the weights by positive squares. Thus there can be at most one root on each side of zero. Consecutive roots of the same sign would have opposite derivative signs. This gives $h-l\le2$.
* A pole at zero of order l in the first channel contributes contact coefficients through separation l, the last being $\sigma/Q(0)$. After subtracting nonzero spectral atoms only an atom at zero can remain. It contributes at separation 2 only among separations ≥2. Hence $l\le2$.
* If $h=4$ then $l=2$ and Q has two roots of opposite sign. Positivity at the positive root requires the leading coefficient of Q to have sign σ. Then $\sigma/Q(0)<0$, impossible for the weight of the zero atom. The even positive h must therefore be 2.

## 4. Exact elimination of the remaining hops

For the coordinate normal, symmetry now bounds each coordinate by 2 and the sum of absolute coordinates by 4 using the half-Hadamard rotation. Even parity leaves only squared norms 2, 4, 6, 8. For the root normal the sum of the two largest absolute coordinates is at most 2, leaving just norms squared 2 and 4. Each such shell is a single orbit. In particular $2000$ and $1111$ are interchanged up to signs. Denote the shell coefficients by $a_j,b_j$ for squared length $2j$.

The Fourier coefficient of T at displacement v above the maximum hop height is

$$0=\sum_{r+s=v}(b_r b_s-a_r a_s\,r\cdot s).$$

The on-site term cannot enter. [Exact enumeration](support.py) lists a sufficient set of displacements for both normals in [support.log](support.log). For highest shell j=1,2,3 the self-pair imposes $b_j^2=2j a_j^2$ and an exposed pair imposes $b_j^2=d a_j^2$ with d=1,2,5 respectively. Both coefficients must vanish. For shell four put $a=a_4,b=b_4,c=a_3,d=b_3$. Four high coefficients give

$$b^2=8a^2,\quad db=6ca,\quad d^2-6c^2+2b^2-8a^2=0,\quad d^2+db-5c^2-4ca=0.$$

For nonzero a these imply $3c^2=16a^2$ and $c(c-4a)=0$, a contradiction. A zero a gives zero b as well. This exhausts the support. The Gram reconstruction, top-harmonic identity and spectral argument are analytical. [Lean](Checker.lean) proves the width arithmetic and elimination implications, with independent Gröbner and SMT checks. This is not a machine proof of the spectral theorem or the whole obstruction.

The [explicit rival](rival.md) demonstrates why imposing both the full symmetry and the positivity test matters. Splitting the second shell restores a positive free transfer but also restores the unwanted quartic.
