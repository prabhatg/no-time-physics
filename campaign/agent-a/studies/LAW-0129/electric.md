# Derivation I · Refining a compact electric link

Take a compact angle $\theta$ defined modulo $2\pi$, conjugate to integer electric flux n. Choose zero energy at n=0 and supply **one** positive energy J at n=1. Write $H_E|n\rangle=Jf_n|n\rangle$. The problem is to find the other levels without specifying a response coefficient for each flux.

## Exactly which assumptions do the work?

1. Isolate the electric kinetic term. For each positive dimensionless imaginary width s the operator $\exp(-sH_E/J)$ acts by convolution with a **nonnegative probability measure** $\mu_s$ on the angle circle. Assume inversion symmetry, weak continuity at zero and independent composition $\mu_s*\mu_t=\mu_{s+t}$.
2. To select the quadratic candidate, require for every fixed angular radius $\delta>0$ that $\mu_s(|\theta|>\delta)=o(s)$ as s approaches zero. Here distance is to the identity on the circle. This forbids a finite first-order rate of jumps of finite angular size.

The first premise is stronger than a positive operator on Hilbert space. The second is locality in the configuration variable. A Hamiltonian can be local on a spatial lattice and violate either. No constant curvature of f or linear electric response was postulated. Width s is a mathematical refinement parameter. No thermal bath, clock observation or real stochastic motion of an observer is implied.

These assumptions connect to established heat-semigroup and jump-process mathematics. See Applebaum, [Infinitely divisible central probability measures on compact Lie groups](https://arxiv.org/abs/1006.4711), especially the Gaussian and non-Gaussian examples. We derive the required special case directly and focus on discrimination and transfer. We claim no priority for the heat-kernel spectrum.

## The proof

Composition gives real multiplicative Fourier coefficients $c_n(s)$. Each is the square of its half-width coefficient and cannot vanish, since repeated halving tends to 1. Thus $c_n(s)=e^{-sf_n}$ with $f_n\ge0$, $f_{-n}=f_n$, $f_1=1$. For every nonzero s define a probability measure

$$d\nu_s=\frac{1-\cos\theta}{1-e^{-s}}d\mu_s,\qquad X=2(1+\cos\theta)\in[0,4].$$

Define the continuous polynomials

$$P_n(X)=\frac{1-\cos(n\theta)}{1-\cos\theta}=\left|\sum_{j=0}^{n-1}e^{ij\theta}\right|^2,\qquad P_n(4)=n^2.$$

Use $P_0=0,P_1=1,P_{n+1}=2+(X-2)P_n-P_{n-1}$. The ratio of the two measured deficits has limit

$$\mathbb E_{\nu_s}P_n=\frac{1-e^{-sf_n}}{1-e^{-s}}\ \longrightarrow\ f_n.$$

The no-jump premise puts all limiting weight at $\theta=0$, because the numerator outside every fixed neighborhood is at most twice its original probability and the denominator is asymptotic to s. Continuity now forces

$$\boxed{H_E(n)=Jn^2,\qquad D_n=J(2n-1).}$$

Here $D_n$ is work to add the nth unit starting at $n-1$. Reversing that exchange restores the work in the ideal bare sector. The incremental predictions are J, 3J and 5J. In [LAW-0128](../LAW-0128/assessment.md) constant second differences were a proposed input. Here they follow from the two premises above.

The conclusion is conditional. For a single angle under premise 1 the no-jump condition is **equivalent** to exact $f_2=4$. Indeed $P_2=X\le4$. If its limiting mean is 4, the weighted mass off any neighborhood must vanish. The weight $1-\cos\theta$ there has a positive lower bound, giving the required $o(s)$ for $\mu_s$. The quadratic spectrum also exists, realized by a wrapped centered Gaussian of variance $2s$. This exposes the strength of the extra physical assumption. We have not yet explained why a physical vacuum should admit this particular imaginary-width transfer.

## What remains if jumps are allowed?

By compactness take a weak limit of the pushforwards of $\nu_s$ on [0,4]. Denote it by ν. The same limit represents all fixed $f_n$ as moments of $P_n$. Write $r=f_2$, $u=f_3$. The first polynomials are $X,(X-1)^2,X(X-2)^2$. Jensen's inequality and $X^2\le4X$ give the **sharp range**

$$0\le r\le4,\qquad (r-1)^2\le u\le1+2r.$$

The lower edge has $X=r$ constant. The upper mixes 0 and 4 with mean r. Every atom at $X<4$ is realized by symmetric compound Poisson jumps through $\pm\arccos(X/2-1)$ at total rate $2/(4-X)$. An atom at 4 gives diffusion. Combine generators with the indicated weights. The entire region is attainable. At $r=3.99$ we get $4.9501\le D_3/J\le4.99$. The lower edge is not within .01 of 5 despite the second increment being within .01 of 3.

For $0<r<4$ put $m=u+2r-1$. Applying Cauchy–Schwarz to the measures weighted by X and by $4-X$ gives

$$\frac{(u-1)^2}{r}\le f_4\le4r-\frac{(4r-m)^2}{4-r}.$$

The left numerator uses $\mathbb E[X(X-2)]=u-1$. On the right use $4r-f_4=\mathbb E[(4-X)X^2]$. At $r=u=2$, weights $(1/5,4/5)$ at $(0,5/2)$ give $f_4=1/2$. Weights $(4/5,1/5)$ at $(3/2,4)$ give $f_4=7/2$. Both match every full level through three. This counterexample is away from exact quadratic saturation. [Exact witnesses](laws.csv)

### Stability is limited in charge

Let $d=4-r$. For positive integer n,

$$\lfloor n^2/4\rfloor d\le n^2-f_n\le\frac{n^2(n^2-1)}{12}d.$$

Expand $n^2-P_n=2\sum_{j=1}^{n-1}(n-j)(1-\cos j\theta)$ and use $1-\cos j\theta\le j^2(1-\cos\theta)$ for the upper bound. Its slope is sharp near zero angle. For $n=2l$, grouping pairs of phase terms gives $P_n\le l^2 X$. For $n=2l+1$, use $P_n-1=\sin(l\theta)\sin((l+1)\theta)/\sin^2(\theta/2)\le l(l+1)X$. Mixing the endpoints achieves the lower bound.

A nearest-jump cycle of order N has $f_n=\sin^2(n\pi/N)/\sin^2(\pi/N)$. It approaches the quadratic spectrum at fixed n while $f_N=0$. N=256 passes both .01-increment tests but wraps at 256. [Cyclic tests](wrap.csv) The older cyclic **square** has $(r,u)=(4,4)$ and the older nonlinear spectrum has $(1,21)$. Both violate the moment range. [Small-width Gram matrices](positivity.csv) exhibit negative eigenvalues directly. Each is still a legitimate diagonal quantum Hamiltonian with unitary real-time evolution.

## From one angle to many

For joint angle translations on a torus with the analogous no-jump premise, take integer characters u and v. The polarization defect of the generator is

$$f(u+v)+f(u-v)-2f(u)-2f(v)
=-2\lim_{s\downarrow0}\frac{\mathbb E[(1-\cos(u\cdot\theta))(1-\cos(v\cdot\theta))]}s=0.$$

Inside a sufficiently small ball one factor is uniformly small while the other has bounded expectation divided by s. Outside it use no jumps. The parallelogram law gives $f(n)=n^\mathsf T G n$: polarize via $[f(u+v)-f(u-v)]/4$, which is additive in either variable by applying the identity twice, then evaluate on lattice basis vectors. G is positive semidefinite by density after scaling. **Independence** of link increments makes G diagonal. Locality in space alone allows off-diagonal entries for neighboring links. The [loop attack](review.md) quantifies their effect.

### Non-Abelian scope

On SU(2) assume conjugation-invariant inversion-symmetric transfer with the same small-jump rule. Normalized character averages have scalar exponential coefficients by irreducibility. The spin-j character is $\sum_{m=-j}^j\cos(2m\theta)$. Dividing its normalized deficit by $1-\cos\theta$ gives the limiting ratio $4j(j+1)/3$ to the spin-half energy. The fundamental character detects every angle away from the identity. [Forty representation checks](spin.csv) use exact rational sums.

More broadly, a faithful reference and a nonzero central diffusion on a compact simple factor lead to a quadratic Casimir dependence. The normalized second trace form is invariant and hence proportional to the simple factor's invariant metric. Taking its trace in an orthonormal generator basis yields the Casimir. Product factors retain separate normalizations and several Abelian factors can mix. This gives no selection of the Standard Model group, couplings, chirality, mass generation, running or confinement.
