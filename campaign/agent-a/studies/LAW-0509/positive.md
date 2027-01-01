# A pole with negative spectral weight above it

[Exact finite-volume test and numerical contour checks](positive.py) · [Results](positive.log) · [Parent operator](../LAW-0507/flux.md) · [Source problem](../LAW-0508/insertions.md)

**Independent audit.** The lead specified the unmodified source and suspected a negative cut. I derived the cut, a two-time filter, an extension to fractional powers, and an independent finite-volume calculation requiring no contour argument. All tests below are at fixed flat links. The free calculation is an important check on a proposed elementary matter field. Conditioning a gauge integral on flat links can change positivity. The results do not establish a negative-norm state in the gauge-integrated physical spectrum.

## What the test measures

Let $B=3-\sum_\mu\cos p_\mu+i\sum_\mu\gamma_\mu\sin p_\mu$, $R=\sqrt{B^\dagger B}$, $D_m=a+bB/R$, $a=1+m/2$, $b=1-m/2$. In this flat problem R is scalar. Test the family

$$S_s=(D_m R^s)^{-1},\quad K=a^2+b^2,\quad \kappa=2ab/K.$$

The inverse used for a direct elementary insertion in LAW-0508 has $s=1$. Ordinary free overlap has $s=0$. The interpolation tests the covariance, holding the flat field fixed. No change of measure is inferred.

Use the link reflection $t\mapsto 1-t$ and Grassmann sign convention of [Kikukawa and Usui, equations 1–9](https://arxiv.org/pdf/1005.3751#page=2). In particular the weight is $\exp(+\bar\psi A\psi)$ and $\langle\bar\psi_j\psi_i\rangle=(A^{-1})_{ij}$. For a linear combination of the field at positive integer times, sum the reflected quadratic form over the four spin components and divide by four. With spatial Fourier modes of unit norm the test is

$$\sum_{i,j\ge1}\bar v_i v_j C_s(i+j-1)\ge0,\qquad
C_s(n)=\tfrac14\operatorname{tr}[\gamma_4 S_s(n,\mathbf p)].$$

A negative result implies at least one negative component. A positive result on a few filters does not imply positivity. A real energy, a positive residue at the lowest pole and exponential decay of a two-point function can all coexist with failure of this test. Euclidean time and its reflection plane are supplied hypotheses for reconstruction.

## Finite rational witness, no continuation required

Take a periodic spatial box of side 12, antiperiodic time extent 12 and $\mathbf p=(\pi/3,0,0)$. For a time momentum $t=(2j+1)\pi/12$ put $c=\cos t$, $R=\sqrt{2-c}$. Direct inversion gives

$$C_s(n)=\frac1{12}\sum_t
\frac{b\sin t\sin(nt)}{R^s[K R + 2ab(1/2-c)]}.$$

Cosines occur twice each at $\pm(\sqrt6+\sqrt2)/4$, $\pm\sqrt2/2$, $\pm(\sqrt6-\sqrt2)/4$. The three numerators use $(1-c^2)$ times $1,2c,4c^2-1$ respectively. The code uses rational endpoints for all arithmetic and rounds each square root outwards to multiples of $2^{-88}$ by integer square root. It checks positive denominators. Each entry below is enclosed within one unit of the final shown decimal.

| $m=.1$ | $C(1)$ | $C(2)$ | $C(3)$ | $C(1)C(3)-C(2)^2$ | $C(1)/4-C(2)+C(3)$ |
|---|---:|---:|---:|---:|---:|
| $s=1$ | .113613891 | .064419331 | .031951452 | −.000519722 | −.004064407 |
| $s=0$ | .147383205 | .063184030 | .028474773 | .000204482 | +.002136544 |

The last column uses the **same fixed amplitudes** $(-1/2,1)$ on the two positive times. The direct insertion fails by more than .004. At $m=0$ and $m=1$ the same witness also fails. The code gives exact rational enclosures for all six cases.

**Even-field check.** Multiply the filtered field at momentum p by one barred spectator at time 1 with spatial label $-\mathbf p$ in the conjugate Fourier convention. With $\psi_p=\sum_x e^{-ipx}\psi_x/\sqrt V$ and $\bar\psi_r=\sum_x e^{irx}\bar\psi_x/\sqrt V$, all within-half contractions vanish since $p\ne r$. Reflection reverses the order. The surviving nested Wick pairing has positive combinatorial sign. The spectator reflected contraction averaged over spin is $-\operatorname{tr}[\gamma_4 S_s(-1,-\mathbf p)]/4=C_s(1)>0$. Thus the averaged reflected norm of this neutral bilinear is the negative last column times a positive factor. It has zero global charge. Parallel transport on a path within the positive half can connect the endpoints in each term and reduces to one at identity links. Its gauge-integrated norm still requires a separate calculation.

## Why every positive residual inverse power through one fails

Take a single nonzero spatial component p with $0<|p|\le\pi/2$, $h=1-\cos p$, $z=\cos t$, $W=h-z$. Then

$$R^2=1+2h(1-z)=2h(z_*-z),\qquad z_*=1+1/(2h),\qquad
\tfrac14\operatorname{tr}(\gamma_4 S_s(t,\mathbf p))=
\frac{-i b\sin t}{K R^s(R+\kappa W)}.$$

Assume $0\le m<2$. Use the square root positive on the real t axis. Below the cut there is exactly one upper-half-plane pole per period at $t=iE_0$, $z_0=\cosh E_0\in(1,z_*)$. Indeed $R+\kappa W$ decreases from a positive value at 1 to a negative value at $z_*$. Squaring the zero condition gives two real roots. The smaller lies below h and has the wrong sign for the square root. Write $R_0=R(z_0)$, $x_0=e^{-E_0}$ and $E_*=\operatorname{arcosh} z_*$. For integers $n\ge1$,

$$C_s(n)=Z_s x_0^n+\int_{E_*}^{\infty}\rho_s(E)e^{-nE}\,dE,\qquad
Z_s=\frac{b}{K R_0^s(h/R_0+\kappa)}>0.$$

On the right bank $t=0^++iE$, $R=iy$, $y=\sqrt{2h(\cosh E-z_*)}$ and $u=\kappa(h-\cosh E)<0$. Closing upward gives minus the imaginary part divided by $\pi$, or

$$\rho_s(E)=\frac{b\sinh E}{\pi K}
\frac{y^{-s}[y\cos(\pi s/2)+u\sin(\pi s/2)]}{u^2+y^2}.$$

The cap integral at large imaginary t vanishes for $n\ge1$, the sides cancel by periodicity, and the endpoint singularity is integrable for $0\le s<2$. The usual overlap trace has positive cut. At $s=1$ the entire cut is negative. For any $0<s<2$ the cut is strictly negative in a neighborhood of threshold. The more general range follows from the same calculation.

Use $v_{j+1}=-x_0$, $v_{j+2}=1$, with $j\ge0$ and all other coefficients zero. The pole cancels exactly, leaving

$$\int_{E_*}^{\infty}\rho_s(E)e^{-(2j+1)E}(e^{-E}-x_0)^2\,dE.$$

For $s=1$ this is strictly negative already at $j=0$. For the fractional case choose a closed interval just inside the negative region. Its contribution eventually dominates any positive part farther out because of the strict separation of exponents and integrability with weight $e^{-E}$. Thus a finite j always suffices. Any additional nonzero finite temporal convolution at this momentum, reflected on the other leg, only multiplies the integrand by $|P(e^{-E})|^2$ for a polynomial P after shifting the support. Its zeros cannot erase an interval. A check at a fixed short time can miss the violation. For example, $m=1$, $s=1/4$ first gives a positive test at $j=0$ but a negative one by $j=4$ in the example.

At $m=2$ the vector trace vanishes. For $s>0$ the covariance $1/(2R^s)$ has a positive first Fourier coefficient for nonzero h, since it is strictly increasing in $\cos t$ and the average cosine is zero. A negative eigenvector of $\gamma_4$ therefore gives a negative norm. At zero spatial momentum R is identically one, so a rest-only check misses the mechanism for every m. For fixed physical nonzero p and vanishing lattice spacing the dimensionless momentum goes to zero and the cut moves to high energy. Failure at finite spacing does not settle whether a positive continuum limit exists.

The script independently compares real-axis Fourier sums with residue plus direct cut quadrature at 11 separations, for three masses and four powers. Those are floating-point checks. The finite rational witness and the contour derivation do not use their accuracy as a premise.

## Rival with the same determinant

Keep $\det(D_m R)$ as the weight, but take the observed field to be $\chi=R\psi$ with $\bar\chi=\bar\psi$. On invertible backgrounds this gives $\langle\chi\bar\chi\rangle$ in the standard propagator ordering convention equal to $D_m^{-1}$, since $R(D_m R)^{-1}=D_m^{-1}$. In the positive-exponent convention above the contraction is written $\langle\bar\chi_j\chi_i\rangle=(D_m^{-1})_{ij}$. In the functional integral the change of variables transfers $\det R$ to the measure. It leaves the free pole energy unchanged but changes its residue and removes the negative trace continuum. [Kikukawa and Usui](https://arxiv.org/abs/1005.3751) prove free overlap link positivity at the relevant Wilson height. Their normalization differs by a positive constant. Here $D_m=bD_0+mI$ for $m<2$, a positive scaling of the free action plus an on-site mass which splits into the two reflected halves. The cited free argument therefore applies to this free rival. Their [related bosonic counterexample](https://arxiv.org/abs/1012.5601) concerns a different covariance.

This rival is a new choice of physical sources and reflection. R generally crosses the reflection plane and can be long ranged on rough links. It cannot be presumed to be an accessible operation within one half of the old theory. If the observed field is fundamental instead, the extra determinant still needs a physical positive realization. Neither this redefinition nor any free test establishes positivity, deconfinement or a charged particle in the interacting ensemble.
