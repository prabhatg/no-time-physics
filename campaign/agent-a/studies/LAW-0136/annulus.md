# Two boundaries · the finite string threshold

The question is whether photon normalization removes **all** of the one-loop excess over the ND bending coefficient. Keep massive oscillator levels. We work to quartic order in the field and first order in the isolated oriented 37+73 annulus. Take the small-field derivative at fixed positive mass first. Work locally with an unfluxed D7, suppress derivatives and ignore propagation in the bulk outside this amplitude. The calculation uses a supplied string partition function. It does not derive type IIB theory.

## From the boundary twist to a subtracted coefficient

Use [Di Vecchia et al., Eqs. 66–70](https://arxiv.org/pdf/hep-th/0503156#page=24). Keep the identity trace, undo the orbifold projector by a factor two and set the number of D7s to one. Relabel the four ND directions. Drop the separate parity-odd topological term at fixed moduli. In two Euclidean planes put $b_j=2\pi\alpha' q F_j=F_j/\sqrt T$. The mixed Neumann conditions rotate the left and right movers by $2\arctan b_j$. With a free other end the shift is $\arctan b_j/\pi$. Write $z_j=i\tau\arctan b_j/\pi$, theta functions of period one at $i\tau$, and $r=2\pi\alpha'm^2$. Here r is dimensionless, distinct from the transverse coordinate of the parallel control.

The boundary determinant cancels the denominators of the sines of the two angles. The parity-even generating density in conventions continued to the Lorentzian Lagrangian is

$$\delta L=-\frac{2}{(8\pi^2\alpha')^2}\int_0^\infty
\frac{d\tau}{\tau}e^{-r\tau}\mathcal K,\qquad
\mathcal K=b_1 b_2\left[1+
\frac{2\theta_4((z_1+z_2)/2)^2\theta_1((z_1-z_2)/2)^2}
{\theta_4(0)^2\theta_1(z_1)\theta_1(z_2)}\right].$$

Take continuous limits on the axes. Define

$$C_4=\frac{\theta_4''(0)}{4\theta_4(0)}-
\frac{\theta_1'''(0)}{12\theta_1'(0)},\qquad
J=\frac13+\frac{\tau^2 C_4}{\pi^2}.$$

The fraction starts with $(z_1-z_2)^2/(2z_1z_2)$ times $1+C_4(z_1+z_2)^2+\cdots$. The cubic in the arctangent supplies the $1/3$ in J. Hence

$$\mathcal K=\frac{b_1^2+b_2^2}{2}
-\frac J2 (b_1^2-b_2^2)^2+O(b^6).$$

Wick rotate $b_1=iE/\sqrt T,\ b_2=B/\sqrt T$ for parallel fields. The squared difference is $4(S^2+P^2)/T^2$. This family spans the invariant plane. With $dw=e^{-r\tau}d\tau/\tau$ and a common lower regulator,

$$\delta Z=\frac{q^2}{8\pi^2}\int dw,\qquad
\delta A_{\rm raw}=\delta C_{\rm raw}=q^4\alpha'^2\int J\,dw.$$

Z is the coefficient of S. The Maxwell log requires a boundary prescription in codimension two. Dividing the disk quartic plus loop by $(1+\delta Z)^2$ at first order subtracts $\delta Z/T$. The mixed ND coefficient is unchanged by [the affine argument](matter.md). Thus, with A and C now canonical,

$$\boxed{\Delta=A-\frac{\beta_{\rm ND}}{2}=C-\frac{\beta_{\rm ND}}2
=q^4\alpha'^2\int_0^\infty (J-\tfrac12)\,dw.}$$

The terms separately sensitive to the closed-channel logarithm cancel before integration. This is a prediction of the isolated amplitude under a common regulator. It does not remove an independent finite local interaction in a different completion.

## Sign and an independent power-law limit

Apply the modular S transformation to the two logarithmic curvatures. The Gaussian curvature cancels between the even theta and the odd theta divided by z. Thus $\tau^2 C_4(i\tau)=-C_2(i/\tau)$ where the even function in $C_2$ is $\theta_2$. Using the [Jacobi products](https://dlmf.nist.gov/20.5) and [modular transformations](https://dlmf.nist.gov/20.7) with argument $\pi z$, put $Q=\exp(-2\pi/\tau)$. Then

$$J-\tfrac12=2\sum_{n\ge1}\left[\frac{Q^n}{(1+Q^n)^2}
+\frac{Q^n}{(1-Q^n)^2}\right]
=4\sum_{j\ge1,\ j\ {\rm odd}}\frac{jQ^j}{1-Q^j}>0.$$

The constant $1/6$ from the transformed curvature canceled against $1/3-1/2$. In particular the subtracted integrand is exponentially suppressed as $\tau\to0$. As $\tau\to\infty$, $J-\tfrac12=\tau^2/12-1/6+O(\tau^2 e^{-\pi\tau})$. All positive m give a finite positive excess.

In the light sector the proper time is $s=2\pi\alpha'\tau$. With Euclidean $x=qF_1 s,\ y=qF_2s$, one Dirac and two complex scalar determinants give the combination

$$\frac{x}{\sinh x}\frac{y}{\sinh y}-
\frac{x}{\tanh x}\frac{y}{\tanh y}
=\text{quadratic}+\frac{(x^2-y^2)^2}{24}+\cdots.$$

The weight is $e^{-m^2s}ds/(8\pi^2s^3)$. The coefficient of $S^2+P^2$ is $q^4/(48\pi^2m^4)=\alpha^2/(3m^4)$, agreeing with the large-$\tau$ limit. This tests sign, multiplicity and normalization independently of the theta reduction.

## Exploratory result · a strict separation inequality

Define $h(\tau)=12(J-1/2)/\tau^2$. For $0<\tau\le1$ every term $\tau^{-2}e^{-2\pi n/\tau}$ in the positive closed sum has positive derivative. For $\tau\ge1$ expand the open products instead, with $w=e^{-\pi\tau}$ and $\sigma_o(n)$ the sum of the odd divisors of n,

$$h(\tau)=1+24\sum_{n\ge1}\sigma_o(n)w^n-2/\tau^2.$$

Indeed the two products give the difference of sums of $w^k/(1-w^k)^2$ over odd and even k. At degree $n=2^a b$ with odd b the positive divisor sum weight is $2^a\sigma(b)$ and the negative weight is $(2^a-1)\sigma(b)$. Both expansions and their derivatives converge locally uniformly. Each $\tau^3e^{-\pi n\tau}$ decreases for $\tau\ge1$. Bound $n\sigma_o(n)\le n^3$, correcting the second coefficient from 8 to 2. With $x=1/23>e^{-\pi}$,

$$24\pi\tau^3\sum n\sigma_o(n)w^n
\le 24(22/7)\left[\frac{x(1+4x+x^2)}{(1-x)^4}-6x^2\right]<3.76<4.$$

So $h'>0$ on both intervals, with limits 0 and 1. The [Lean checks](Threshold.lean) cover the rational margin, a lower Taylor sum for the exponential using $\pi>3.14$, divisor and finite positive sum steps. The modular identities, analysis and limit passage are hand proofs.

$$R(r)=\frac{\Delta}{\alpha^2/(3m^4)}
=\int_0^\infty x e^{-x}h(x/r)\,dx
=96 r^2\sum_{n\ge1}\sigma_o(n)K_0(2\sqrt{2\pi rn}).$$

The last equality uses positivity and the [Bessel integral](https://dlmf.nist.gov/10.32#E10). Dominated convergence gives limits 1 and 0. The integral decreases strictly with r. **At fixed disk inputs, doubling m leaves strictly less than one sixteenth of the excess** for every finite positive separation in this calculation. A constant positive extra quartic leaves the leading pole unchanged but eventually turns R upward. Comparing the ratio at more than one separation tests the string threshold against this rival.

| r | Direct integral R | Relative difference from Bessel sum |
|---:|---:|---:|
| 0.01 | 0.999187813 | 1.39 × 10⁻¹⁴ |
| 0.1 | 0.962846944 | 2.89 × 10⁻¹⁵ |
| 1 | 0.419409225 | 8.88 × 10⁻¹⁶ |
| 4 | 0.026967402 | 6.66 × 10⁻¹⁶ |

[Code](annulus.py) · [raw spin sum against expansion](annulus.log) · [estimates and refinement](threshold.csv). The numerical check uses Eq. 67 before the theta identity, three moduli and three field ratios at scale $10^{-9}$ with 70 decimal digits. It also splits the integral at $\tau=1$ and doubles the winding cutoff from $\lceil60^2/(8\pi r)\rceil$. Tail changes below floating resolution and quadrature error estimates are numerical diagnostics. The strict sign comes from the series. Global tadpole cancellation, other branes and higher loops could change the sum. Large r exponentially suppresses this isolated excess and need not suppress omitted sectors.
