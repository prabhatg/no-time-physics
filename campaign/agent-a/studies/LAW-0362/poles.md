# Counting modes of the retarded mean

[Protocol](extension.md) · [Analytic bounds](asym.md) · [Interval code](zeros.py) · [Results](zeros.log) · [Formal reductions](Shear.lean)

## What the count adds

[Aslanbeigi, Saravani and Sorkin, §3.2](https://arxiv.org/pdf/1403.1622) already used the argument principle and reported a numerical count of two unstable zeros in the minimal four-dimensional case. [Belenchia, Benincasa and Liberati](https://arxiv.org/pdf/1411.6513) discuss the complex pair and a Wheeler prescription. The aim here is to certify exclusion and isolation with explicit error control. The two modes were known when the contour was chosen.

Use the [0361 normalization](../LAW-0361/gravity.md) with $z=L^2 k_E^2$, $a=4/\sqrt6$, $F=a(1-J)$. Continue from positive z into the plane slit along the negative real axis, with separate limiting lips. These are continuum ensemble statements only.

1. [Independent estimates](asym.md) keep $F/a$ in the open right half-plane outside radius 128 by $|J|\le .488408$ and bound the inner circle by $|F-z|<|z|$ at and below radius .001 away from zero. At zero $F/z\to1$. The massless singularity of the inverse sits at a logarithmic endpoint.
2. On the remaining annulus $F/a=B(z)+D(z)\log z$ with entire B,D. The first 160 nonlinear terms use gamma and digamma functions. Both parity tails are bounded using coefficient ratios. The evaluator requires an error below $10^{-60}$ and inflates **each** rectangular component by that amount. The stronger paper estimate only concerns truncation. All polynomial operations, shifts, special functions and logarithms on test segments use Arb or Acb at 224 bits. Newton iteration merely suggests centers.
3. For the upper lip put $z=-t+i0$ and use $\log t+i\pi$. Shift both polynomials at the midpoint before evaluating on the whole subinterval. Bisect until the image lies strictly inside one open half-plane from right, top, left and bottom, labelled 0 through 3. This covers endpoints too. Consecutive half-planes intersect at the common image point, so their central angles have a unique lift with increment smaller than two quarter turns. Each segment's argument stays within one quarter turn of its center. Repeated labels compress without changing the count.
4. The upper path from 128 down to .001 in t uses 24 accepted segments. With right and left caps its labels are 0,1,2,3,0,1,2. The clockwise inner arc contributes −4 by the linear homotopy, with endpoint arguments tied to the left half-plane. The reversed conjugate lip contributes another +6. The outer arc stays in the right half-plane. Thus the closed lift accumulates $6-4+6=8$ quarter turns. Strict margins on a finite cover persist for sufficiently small slit opening. On that ordinary keyhole F is holomorphic with no poles. Compactness along the banks and both radial bounds exclude omitted roots as the opening shrinks. The argument principle gives **two** off-cut zeros counted with multiplicities.
5. Counterclockwise square edges centered at $-25.38404131+3.795224817i$ with half-widths $10^{-6}$ and $10^{-8}$ each require 24 subsegments and yield labels 1,2,3,0,1. Each encloses one simple zero. Reflection locates the second. This exhausts the count on the principal sheet. No count is claimed on other logarithmic sheets.

Lean checks the lifts, integer winding consequences **given** the argument-principle relation and absence of poles, and exhaustion. The analytic estimates, interval program, its chart transcription and the complex analysis theorem remain outside the Lean proof. Z3 separately checks integer constraints. The finite order matrix itself is triangular with no such Fourier eigenvalue calculation.

With $z=L^2(|\mathbf k|^2-\omega^2)$ and $e^{-i\omega t}$, each nonreal z produces a frequency with positive imaginary part at real spatial momentum. At zero spatial momentum the growth exponent is about $.376/L$ in units with c=1. Retarded initial data therefore have an unstable channel. A Wheeler or Lee–Wick style exclusion prescribes different boundary data or contour and requires an interacting consistency argument. The root pair supplies neither that argument nor a positive spectral measure.

## A generalized retarded path operator

Use the [integrated link kernel](../LAW-0361/links.md) divided by $L^2$ as P. It is strictly triangular on finite orders. Binomial series in P terminate there. Use
$$
 B_3=a(1+3bP)^{1/2}(1+bP)^{-3/2},\qquad b=\sqrt3 a .
$$
With the continuum retarded replacement $P\mapsto1/z$, the symbol becomes $F_3=a z\sqrt{z+3b}/(z+b)^{3/2}$. The replacement can first be made perturbatively at large positive z on each fixed path length, then continued. No convergence of a random inverse at $L=\ell$ is assumed. This is a generalized **path** control outside the finite-layer BD class.

The squared function is rational, $a^2 z^2(z+3b)/(z+b)^3$. On any closed interior contour its argument count is $2n_0+n_{-3b}-3n_{-b}$ with n the winding about each point. Exclude the cut from $-3b$ to $-b$ and enclose zero once. The two endpoint windings coincide and are zero for a contour excluding the cut from its interior. Halving gives one simple zero at 0 with slope 1. There are no others off the cut. The endpoint $-3b$ is a square-root zero and $-b$ a divergence. A zero-free punctured domain does **not** imply an entire multiplier.

On the upper bank $z=-t+i0$ the inverse has positive imaginary part for $b<t<3b$. Subtracting the constant at infinity and the pole at zero gives by contour deformation
$$
 \frac1{F_3}=\frac1a+\frac1z+\int_b^{3b}\frac{\rho(t)}{z+t}\,dt,\qquad
 \rho(t)=-\frac{(t-b)^{3/2}}{\pi a t\sqrt{3b-t}}.
$$
The endpoint singularity is integrable. This retarded superposition of ordinary free massive responses and a massless term has no exponentially growing frequency. It violates positivity throughout the band. Indeed $\int\rho=-1$ by the absent $1/z$ term at infinity. More generally, for any integrable signed cut with a unit pole and constant contact, a faster than inverse-linear approach to the contact forces that cancellation by dominated convergence. The log moment here is $(3b/2)\log3\simeq4.6610$ by integrating the difference of logarithms. Finiteness alone rewards the wrong behavior.

## Entire multiplier control

Take $F_e=z\exp[-\operatorname{Ein}(kz)]$ with $\operatorname{Ein}(x)=\int_0^x(1-e^{-t})dt/t$ and $k=e^{-\gamma}/a$. The integrand has a removable origin and the exponential never vanishes. Every contour enclosing zero once gives winding one. On the positive ray $\log(a/F_e)=E_1(kz)$ and integration gives $M=1/k\simeq2.90848$. The inverse approaches its contact exponentially fast, impossible for a positive pole plus nonnegative Stieltjes weight. It has no cut to provide the cancellation. In fact the nonpolynomial entire remainder after removing the pole cannot be globally polynomially bounded, by Cauchy's estimates. Local subtractions and an ordinary positive spectral representation cannot justify this choice. A causal, tempered realization on the order is open. Counting poles alone cannot certify a unitary quantum dynamics.

## A separate short-range test

At nonzero separation Fourier transformation in three spatial dimensions sends each static resolvent to a Yukawa potential. For point sources coupled linearly only to this generalized free scalar, the ratio to its long-range Coulomb potential at x = r/L is
$$
 1+\int_b^{3b}\rho(t)e^{-x\sqrt t}dt.
$$
The contact contributes only at coincidence. Since the negative weight integrates to −1 the ratio lies between $1-e^{-x\sqrt b}$ and $1-e^{-x\sqrt{3b}}$ and increases monotonically. [Numerical quadrature](zeros.log) gives .23645 at x=.1, .93074 at 1, and .99483 at 2. These are potential ratios, not force ratios. Test the shape with independent L and source profiles. Identifying this with the Newtonian potential requires a spin-two theory with a specified source coupling. No laboratory gravity bound on L follows here.
