# Independent gauge review · Can the determinant keep its own links smooth?

[Protocol](gate.md) · [Reproducible constants](gauge.py) · [Output](gauge.log)

I received the one-flavor overlap kernel, compact Haar base measure and proposed mechanism. The following is a separate analytic test of the smoothness premise. The bounds and thresholds were developed during the review. They are exploratory.

**Result.** On an even periodic four-dimensional hypercube with $V=L^4$ sites, $L\ge4$, let a face be smooth when $|1-U_p|<1/30$. With one dynamical overlap determinant and no plaquette action, uniformly for $0\le m\le2$,

$$
\Pr(\text{all faces smooth})\le e^{16.408-7.873V},\qquad
\Pr(\text{at least 60 percent smooth})\le e^{8.947-0.41186V}.
$$

Thus a finite density of violations survives even at zero bare mass. This rules out using the standard small-plaquette sufficient criterion as a typical-field argument. It leaves open locality by another mechanism. [Hernández, Jansen and Lüscher, §2.5 and discussion around p. 8](https://arxiv.org/pdf/hep-lat/9808010#page=8) explicitly distinguish that criterion from necessity. The estimates below apply to the indicated overlap parameters, one determinant and normalized Haar measure. No assertion of priority is intended.

## 1. A rough reference with high determinant

Let $M=D_W-1=3I-\sum_i H_i$ at Wilson parameter one, using the massless Wilson kernel. Each $H_i$ is the unitary spin-projected conditional shift. Put $N=4V$, $R=|M|$, $W=M R^{-1}=\gamma_5\operatorname{sign}(\gamma_5 M)$. The determinant weight is

$$
 w=\det[(1+m/2)I+(1-m/2)W].
$$

Gamma-five Hermiticity pairs complex eigenvalues. The real factors are either m or 2, so $0\le w\le 2^N$. Singular kernels form a Haar-null set since the determinant is a nonzero finite trigonometric polynomial. The reference below proves nontriviality. Spin boundary twists can be absorbed into links.

Choose links $U_i(x)=(-1)^{\sum_{j<i} x_j}$. All plaquettes are −1. The four covariant forward shifts anticommute pairwise even with either shift inverted. Their Hermitian parts $C_i$ thus anticommute and satisfy $C_i^2\le I$. Hence $\|\sum C_i\|\le2$ and $\operatorname{Re} M\ge I$.

In any neighborhood retaining $\operatorname{Re}M>0$ the Hermitian part $X=\operatorname{Re}W$ is positive. For a normalized eigenvector v of W with eigenvalue z, $v^\dagger M v=z v^\dagger Rv$, forcing $\operatorname{Re}z>0$. Since distinct axial hops cannot return a site in two steps along different axes,

$$
 \operatorname{Tr} XR=3N,\qquad \operatorname{Tr} R^2=13N.
$$

Cauchy–Schwarz gives $\operatorname{Tr} X\ge\operatorname{Tr} X^2\ge9N/13$. For $x=\operatorname{Re}z\in[0,1]$ each squared determinant factor is $2(1+x)+(m^2/2)(1-x)\ge2^{1+x}$ by concavity of $\log(1+x)$. Therefore $w\ge 2^{44V/13}$ throughout this neighborhood. In this very rough region the massless overlap itself has singular values at least $\sqrt{2}$. Existence of such a region does not imply it dominates the measure.

## 2. An explicit entropy budget

Fix a spanning path through every site once to its reference links by a site gauge transformation. A serpentine scan, reversing the preceding lower-dimensional path on each successive slice, constructs the path recursively. Conditioning on its original link values, the other $3V+1$ links remain independent Haar after the transformation. Restrict the angle deviations on those edges to $[-a,a]$ with $a=16/25$. Require the sum of absolute incident deviations at each site to be at most 2. The change of the Hermitian part of M has row sums bounded by half those sums, strictly below one since chord is strictly shorter than nonzero arc. This preserves strict positivity.

At an interior site the six free incident edges meet this constraint with probability $F_6$ given the interval restriction. Endpoints have seven free edges. The unit-cube simplex formula gives

$$
 F_d=\frac{1}{d!}\sum_{j=0}^d(-1)^j {d\choose j}(25/8-j)_+^d.
$$

The vertex constraints are decreasing events in independent absolute deviations, so their joint probability is at least the product. This follows by conditioning on one variable at a time and using the nonnegative covariance of two decreasing functions of a scalar. The normalized partition integral satisfies

$$
 Z=\int w\,d\mu_{\rm Haar}
 \ge 2^{44V/13}(a/\pi)^{3V+1} F_6^{V-2}F_7^2 .
$$

In particular for any event E, $\Pr_m(E)\le e^{cV+b}\mu_{\rm Haar}(E)$ with

$$
 c=\tfrac{8}{13}\log 2+3\log(\pi/a)-\log F_6,
 \qquad b=\log(\pi/a)+2\log(F_6/F_7).
$$

The constants are about 5.7644873 and 2.7703235. A bound using $m^N$ for Z would have lost control near zero mass.

## 3. Independent face sets and the density tail

The real curl matrix from links to oriented elementary faces has rank $n=3V-3$. At every nonzero Fourier momentum it is exterior multiplication by the nonzero vector with entries $e^{ik_i}-1$, hence rank three. Its zero-momentum block vanishes. Select n independent rows. Their integer map on link tori is surjective by solving first over the reals and then reducing modulo $2\pi$. These n face phases therefore have joint product Haar distribution under the base measure.

For a scalar function g of a face, write $\bar g$ for its mean over the $6V$ faces. Translate and permute axes of the independent row set and average its g sum. This gives $n\bar g$ for orientation-even g. Jensen's inequality for the exponential gives

$$
 \mathbb E_{\rm Haar}\exp(\lambda n\bar g)
 \le (\mathbb E_{\rm circle} e^{\lambda g})^n .
$$

This avoids claiming independence of all elementary plaquettes. For the smooth indicator $p=2\arcsin(1/60)/\pi$. Exponential Markov optimization for $x>p$ gives

$$
 \Pr_m(\bar g\ge x)\le
 \exp[cV+b-(3V-3)D(x\Vert p)],\quad
 D=x\log(x/p)+(1-x)\log[(1-x)/(1-p)].
$$

Take $x=1$ or $.6$ for the opening bounds. For an independent rational check, $e^c<320$, $e^b<22$, $p<.011$, and $e^{5D(.6\Vert p)}>25000$. The fifth power of the probability is thus bounded by $22^5 320^{5V}/25000^{3V-3}$, which decays exponentially. The same method with $g=\cos\theta-1$ and positive tilt k gives the log bound $cV+b+n[kz+\log(e^{-k}I_0(k))]$ for mean plaquette action $1-\cos\theta$ at most z. The [output](gauge.log) includes $z=.004$ and an alternative angle cut. These are estimates of upper bounds, not measured fluxes.

## 4. What a photon test must measure

For any fixed ordinary link field B, $Z[B]=\int w(UB)\,d\mu(U)=Z[1]$ by a change of variables. Every finite-difference response of this fully integrated quantity vanishes. This remains true for any weight shifted in its entirety. It exposes a silent probe. A nonzero Hessian of minus log determinant at fixed links cannot by itself establish either a photon or the measured electromagnetic coupling.

A physical test can use gauge-invariant field-strength correlators at multiple wavelengths and volumes. For a stiffness experiment constrain the flux through a two-cycle or implement a genuine boundary twist that cannot be undone by relabeling integrated links. Specify how the twist couples to the charged fermions. [The helicity modulus in gauge field theories](https://arxiv.org/abs/hep-lat/0311007) provides a pure-gauge precedent. Dynamical unit charges can screen electric sources. String breaking alone is not a massless transverse mode. Roughness alone does not prove confinement. [Mobility-edge studies](https://arxiv.org/abs/hep-lat/0503037) illustrate why localized near-zero modes and extended near-zero modes require separate tests in the actual ensemble.

For $D=I+W$ the Ginsparg–Wilson identity $\{D,\gamma_5\}=D\gamma_5D$ is exact where defined. The singlet axial Jacobian contains the index $\operatorname{Tr}\gamma_5(1-D/2)=-\operatorname{Tr}\operatorname{sign}(\gamma_5M)/2$, up to the sign convention for chirality. [Lüscher](https://arxiv.org/abs/hep-lat/9802011) derives the symmetry and anomalous flavor singlet. There is no additional nonsinglet axial generator for one Dirac field. A nonzero-index sector can lose its determinant weight at zero mass yet contribute to insertions through zero-mode saturation. The identity constrains chiral breaking by the discretization. It supplies neither a measured electron gap nor an anomaly-free global one-flavor protection argument.
