# A positive single-spinor control with infinite range

**Analytical conclusion.** A free D4 covariance can keep the point group, a single massless Dirac species, exponential decay of the inverse kernel and site reflection positivity for both normal classes. The construction uses all separations. It puts in the continuum cone. Neither light speed nor an absolute unit follows from the order of observations. For the historical blocking method see [Bietenholz and Wiese, Perfect lattice actions with and without chiral symmetry](https://arxiv.org/pdf/hep-lat/9509052). No priority claim is intended.

## Discrete rule and independent continuum realization

Use integer coordinate units and $L_4=\{x\in\mathbb Z^4:\sum_i x_i\text{ even}\}$, of cell volume 2. Take Hermitian Euclidean gamma matrices. Specify the covariance directly on sites by

$$
C(0)=\alpha I,\qquad C(x)=\frac{\gamma\cdot x}{\pi^2 |x|^4}\quad(x\ne0),\qquad \alpha>0 .
$$

For a second derivation let $\phi$ be smooth, nonnegative, rotationally symmetric, of integral one, supported inside a ball of radius $R<1/\sqrt2$. Smear a continuum Dirac field at each site with $\sqrt2\phi$ and add independent on-site Gaussian Grassmann noise of covariance $\alpha I$. The continuum kernel $S(x)=\gamma\cdot x/(2\pi^2 |x|^4)$ is harmonic componentwise away from the origin. For distinct sites the two balls are disjoint. Apply the mean-value identity twice, decomposing the radial averages into spheres. The smeared covariance equals $2S(x)$ exactly, independent of the profile. The smeared coincidence term vanishes by oddness. The same support bound keeps the smearing of every strictly positive site inside the positive half-space for either normal.

The full point group acts through its orthogonal action on the Clifford generators. The covariance has a power tail as a massless correlator should. Locality of interest is that of $D=C^{-1}$. In the reciprocal torus convention $G\cdot L_4\subset2\pi\mathbb Z$ the smeared Fourier sum is

$$
C(p)=\alpha I-i\gamma\cdot V(p),\qquad
V(p)=\sum_{G\in L_4^*}
   \frac{(p+G)\widehat\phi(p+G)^2}{(p+G)^2}.
$$

The cell volume cancels the factor two. Use distributional Fourier transformation or the smeared Poisson formula, since the off-site rule is not absolutely summable. On compact complex neighborhoods away from poles the sum converges normally by smooth compact support. Near zero write $V=p/q+h(p)$ with $q=p^2$. The radial entire transform near zero has $\widehat\phi(p)^2-1$ divisible by q, so h is analytic. Then

$$
D(p)=\frac{\alpha q+i\gamma\cdot(p+q h)}
                 {1+2p\cdot h+q(\alpha^2+h^2)} .
$$

The denominator near zero is one at the origin. Elsewhere on the real torus $\alpha^2+V^2\ge\alpha^2$. Compactness gives a nonzero holomorphy strip for D and hence exponential decay of its Fourier coefficients. There is one simple Dirac zero modulo the reciprocal lattice and no other real zeros. Multiplication of $\{\gamma_5,C\}=2\alpha\gamma_5$ by D on both sides gives $\{\gamma_5,D\}=2\alpha D\gamma_5 D$ by continuity. The field is vectorlike. This identity does not fix a chiral gauge measure.

## Positive Gram matrices in two directions

Let $n=e_0$ or $e_0+e_1$, $N=n/|n|$, $t=n\cdot x$ and $\Delta=1/|n|$. For $n\cdot\ell=1$ choose $\ell=e_0+e_1$ or $e_0+e_2$, respectively. The spatial lattice $L=L_4\cap n^\perp$ has cell volume $2/\Delta$, and layer t has tangential offset $t\delta$ with $\delta=\ell-\Delta N$ and $2\delta\in L$. Fourier transform using the actual spatial positions. For positive integer layers i and j the reflected kernel is

$$
H_{ij}(k)=\Delta\sum_{G\in L^*} z_G^{i+j}P(k+G),\qquad
z_G=e^{i G\cdot\delta}e^{-\Delta |k+G|},\qquad
P(K)=\frac{I-i(\gamma\cdot\widehat K)\gamma_N}{2}.
$$

Indeed the tangential Fourier integral of $S(\tau,K)\gamma_N$ at $\tau>0$ gives $e^{-\tau |K|}P(K)$. Periodizing it gives the displayed series, with equal signs for offset exponents $i-j$ and $i+j$. The zero mode is treated by a mass limit or wave packets. The contact never crosses the plane. Every $z_G$ is real, possibly negative, and P is a Hermitian rank-two projector. This is a sum of positive Gram forms. The reverse propagation with the fermionic sign gives the complementary projectors. Wick contraction of normal-ordered products gives Gram determinants. Thus the free Gaussian theory passes the open-half site test for both normals. Negative one-layer signs do not yield negative two-layer eigenvalues.

At generic fixed k the trace Hankel form has infinite rank. For a minor on layers 1 through m select any m distinct decays. The determinant of the spin-trace kernel is bounded below by the Cauchy–Binet term

$$
\prod_j(2\Delta z_j^2)\prod_{i<j}(z_i-z_j)^2>0 .
$$

The bound passes to the convergent sum by positivity. [Arb replay](block.py) uses m=3, taking $k=e_1/3$ with aliases $0,-2\pi e_1,\pi(e_1+e_2+e_3)$ for the coordinate normal, and $k=e_2/3$ with $0,-2\pi e_2,\pi(e_0-e_1)$ for the root normal. [Certified contributions](block.log) exceed $3.52\times10^{-15}$ and $9.96\times10^{-10}$ respectively. The infinite rank evades the finite-recurrence step of the [previous obstruction](../LAW-0296/positivity.md). The aliases are folded continuum states. The light branch has exactly $E=|k|$ near zero, including vanishing quartic and sextic shifts.

## Two rivals and neutral readout

**Sign challenge.** Change the sign of C on the two complete shells $|x|^2=2,4$. The change of V is an entire odd trigonometric polynomial. Symmetry, Ginsparg–Wilson algebra, exponential locality of D and light poles all survive. The local scalar connected correlator $G(x)=-\operatorname{tr}[C(x)C(-x)]=4/(\pi^4|x|^6)$ also stays unchanged. Nevertheless set $x=\ell$, $O=\bar\chi(x)\chi(2x)$ and let $\theta$ denote plane reflection. Under standard adjoint reflection $\Theta O=\bar\chi(2\theta x)\chi(\theta x)$. The disconnected part vanishes by the spin trace. Its reflected norm is

$$
-\operatorname{tr}[C(\theta x-x) C(2x-2\theta x)]
=\frac{4}{\pi^4(2\Delta)^3(4\Delta)^3}
$$

in the original field. The sign challenge reverses just the first factor, giving a negative norm in both directions. The observable is neutral under global charge. In an external gauge field it needs a transporter between its endpoints. This free counterexample does not use charged one-particle probabilities as a proxy for neutral measurements.

**Positive rival.** At nonzero sites add c times the equal-weight average of the two covariances $2 S_{+M},2 S_{-M}$ with $c,M>0$ and keep the same contact. The scalar terms cancel. Both mass signs separately give positive projectors onto the positive spectrum of $\gamma_N(i\boldsymbol\gamma\cdot K\pm M)$. Spatial periodization gives the same Gram proof with massive decays. The new vector part decays exponentially and preserves the analytic argument and GW relation. There is still just one massless pole with its original residue, now with an additional gapped spectral contribution. Differentiating $M K_1(Mr)/(4\pi^2 r)$ at $r=|x|$ gives

$$
\frac{G_{\rm rival}(r)}{G(r)}
=\left[1+c\frac{(Mr)^2K_2(Mr)}2\right]^2 .
$$

Use the dimensionless neutral ratio $2^6 G(4\Delta)/G(2\Delta)$ with the same operator normalization. The baseline gives 1. At imposed $c=1,M=1/2$ the [intervals](block.log) give 0.69184444 and 0.78906350 on the coordinate and root tests. They differ because the separations differ. This competitor adds two parameters if fitted. A light-pole calibration alone cannot select the covariance.

## External magnetic flux and the dynamical gap

For a smooth vector gauge background replace the block by $B_A(x,y)=\sqrt2\phi(y-x)U_A(x\leftarrow y)$ with a straight parallel transporter. Where the massless continuum inverse exists, $C_A=\alpha I+B_A\slashed D_A^{-1}B_A^\dagger$ is gauge covariant and satisfies the same anticommutator. This uses a spin-independent block. Zero modes require separate treatment. For a static spatial background with $A_N=0$ and no time dependence in the chosen frame, the Hermitian spatial Hamiltonian $H=\gamma_N\gamma_i D_i$ gives $S_A(\tau)\gamma_N=e^{-\tau H}1_{H>0}$ at positive time. The straight transports reflect into one another and the block supports stay on the correct sides. Consequently the reflected Gram factors through the positive-energy projector. The proof applies for either choice of normal when the background obeys the corresponding static hypotheses.

For uniform Abelian flux $F_{12}=B$ in tangent coordinates, $D_i=\partial_i-ieA_i$ gives $H^2=-D_i^2+i e B\gamma_1\gamma_2$. The transverse oscillator eigenvalue $|eB|$ cancels the lower spin term on the lowest branch, giving $E=|k_\parallel|$. Center the symmetric-gauge Gaussian orbital on the sampled site. Radial straight transport at that center is trivial. Relative to its value at the center and removing the $\sqrt2$ normalization, the real smearing amplitude is bounded below by $e^{-|eB|R^2/4-ER}\cos(|k_\parallel|R)$ for $|k_\parallel|R<\pi/2$. At $eB=1/8$, $k_\parallel=1/4$, $R=1/2$ the floor exceeds 0.86879. This is a surviving mode in an externally supplied field. The exactly zero longitudinal momentum is excluded from this test.

A dynamical extension needs its induced gauge weight. In a finite regulated vectorlike Gaussian integral, exact normalized blocking gives a prefactor $\det(\slashed D_A)\det C_A$ multiplying $\exp[-\bar\chi C_A^{-1}\chi]$. Integrating out χ then restores the original determinant. Dropping the prefactor or attaching link products to an arbitrary infinite-range stencil need not preserve the continuum ensemble or its positivity. No uniform locality over background fields, anomaly-free chiral measure, dynamical electromagnetism or gravitational response follows here.

The discrete formula can be stated without naming continuum fields, but its exact Euclidean chord, power law and calibration are inputs. The experiment does not exclude a fundamental metric producing these records.

## A gauge-covariant prescription that fails in static flux

There is a simpler temptation in a magnetic field. Keep the zero-field off-site covariance unchanged except for a straight Abelian transporter,
$C_U(x,y)=U(x\leftarrow y)C(x-y)$. This preserves the covariance anticommutator. On any finite set the off-site block is anti-Hermitian, so the positive contact makes the inverse well-defined and it obeys the GW relation. An infinite-volume inverse with the desired domain and locality has not been established. The following finite reflected norm already excludes positivity, independently of that issue.

Take normal $e_0$ and three sites $x_i$ on integer layer t whose spatial positions form an equilateral triangle. At even t use $x_0=(t,0,0,0)$, $x_1=x_0+e_1+e_2$, $x_2=x_0+e_1+e_3$. For a time-independent gauge potential with zero temporal component, each four-dimensional straight transporter is the transporter of its spatial projection. Anchor a gauge-neutral observable on the first vertex,

$$ O_i=:\bar\chi(x_i) U(x_i\leftarrow x_0)\chi(x_0): . $$

The colons subtract the one-point function. Wick contraction of $\langle\Theta O_i\, O_j\rangle$ gives the spin trace of the two reflected lines with the fermionic minus sign. One line runs straight along time at the spectator $x_0$. Only the normal gamma component of the other survives the trace. With $T=2t$ the common diagonal is $4/(\pi^4 T^6)$. Dividing by it gives

$$
G=\begin{pmatrix}1&d&d\\ d&1&d e^{i\Phi}\\ d&d e^{-i\Phi}&1\end{pmatrix},
\qquad d=\left(\frac{T^2}{T^2+2}\right)^2 .
$$

Here $e^{i\Phi}=U(x_0\leftarrow x_1)U(x_1\leftarrow x_2)U(x_2\leftarrow x_0)$ is the triangle holonomy. At $t=2$ and $\Phi=\pi$ the normalized matrix has eigenvector $(-1,1,1)$ with eigenvalue **−47/81** by [exact arithmetic](block.py). Even arbitrarily small fixed nonzero flux modulo $2\pi$ fails at sufficiently large separation since $\det G=1-3d^2+2d^3\cos\Phi\to2\cos\Phi-2$. This is a failure on neutral observables in a specified external field. In contrast, the exact background block changes the propagator amplitude as well as its phase.
