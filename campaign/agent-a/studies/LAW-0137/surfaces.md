# From the orientifold trace to a positive threshold

## Inputs and normalization

A D3 along 0123 sits at Y in 89, with image at −Y. An O7⁻ and four physical D7s span 01234567 at the origin. Use flat covering space locally, no D7 flux, zero temperature, fixed moduli and no background fermions. Coordinates 4567 are ND for a 37 string. Coordinates 89 are DD. With $\hbar=c=1$, set

$$m=|Y|/(2\pi\alpha'),\quad q^2=2\pi g_s,\quad
\alpha=q^2/(4\pi),\quad T^{-1}=(2\pi\alpha'q)^2,\quad r=2\pi\alpha'm^2.$$

One physical D3 has one disk action after the image quotient. q is the charge of a fundamental weight in canonical probe units. Set $S=(E^2-B^2)/2$, $P=\mathbf E\cdot\mathbf B$. Define A and C by $U=-T+S+A S^2+C P^2+\cdots$. The mixed term for a canonical scalar y is $\beta\,T_{\rm EM}^{ab}\partial_a y\partial_b y/2$. At disk level $A=C=1/(2T)$ and $\beta=1/T$.

[Banks, Douglas and Seiberg, §2](https://arxiv.org/abs/hep-th/9605199) give the probe field content and image masses. The single-probe antisymmetric of Sp(1) is a singlet. At the coincident flavor point there are two charged Abelian hypermultiplets per full doublet ($m_i\pm v$ in mass coordinates) and a charged root pair at twice the mass and charge. Count both signs of a complex field **within** its determinant. The weights of a full doublet each have their own conjugate. This gives eight hyper determinants and one massive charged vector multiplet.

## First check in field theory

In Euclidean magnetic planes let $x=qF_1s,\ y=qF_2s$ for proper time s. Factor $e^{-m^2s}ds/(16\pi^2s^3)$ from the effective density. The spin kernels of a complex scalar, Dirac fermion and complex gyromagnetic-ratio-two vector including the gauge subtraction are

$$K=\frac{xy}{\sinh x\sinh y},\qquad
D=-2K\cosh x\cosh y,\qquad V=K(2\cosh 2x+2\cosh 2y-1).$$

The hyper is $D+2K$, the massive $\mathcal N=2$ root pair is $V+2D+K$. Expand and Wick rotate. The quadratic weights include charge squared. The quartic scales as charge to the fourth over mass to the fourth, so doubling both cancels. [Exact expansion](action.py).

| Physical sector | Maxwell log, in units of one hyper | A and C increment in $\alpha^2/m^4$ |
|---|---:|---:|
| Eight 37 hypermultiplets | +8 | 8/3 |
| Image annulus, half the unprojected $\mathcal N=4$ pair | 0 | 2 |
| Möbius, half the vector minus two hypermultiplets at root charge | −8 | 4/3 |
| Total | 0 | 6 |

In the last surface row the trace is $(W-2H)/2$ where W denotes the $\mathcal N=2$ pair and H one hyper. Adding $(W+2H)/2$ projects out the charged antisymmetric states. A logarithm proportional to the gauge beta function cannot determine the quartic. The image term alone has no such log and has a positive quartic.

## Retaining the string tower

This is a derivation using the flat orientifold trace, not a claim that a reference reports our finite function. For the 37 spin sum use [Di Vecchia et al., Eqs. 66–70](https://arxiv.org/pdf/hep-th/0503156#page=24). For the shifted magnetic oscillator, twisted Möbius trace and conversion of moduli compare [Antoniadis, Bachas and Dudas, Eqs. 2.2, 2.5, 2.12 and 3.3–3.5](https://arxiv.org/pdf/hep-th/9906039#page=11). The latter is a related orientifold template. We take a noncompact local limit, apply the reflection of this system and turn on two commuting tangent planes. We use the projected light trace above to normalize the relative Chan–Paton factors. The light normalization is therefore shared input in this route.

**37 transcription audit.** Undo the half projector on the identity cylinder in Eq. 67. Drop the twisted sector and the separate topological phase at fixed moduli. The two factors $2\sin\pi\nu_i$ cancel the spin-sum quarter and the two boundary square roots convert the sines to $b_i=F_i/\sqrt T$. The remaining NS minus R numerator is the first line below. Eq. 70 turns it into the reduced kernel. This is the unprojected single-hyper unit of LAW-0136. The overall density factor is $-2/(8\pi^2\alpha')^2$ with weight $e^{-r\tau}d\tau/\tau$.

**Möbius construction.** The image field is opposite. Its relative angle is $2\arctan b_i$ and its flux prefactor is $2b_i$. On the 33′ string, orientation reversal gives oscillator parity $(-1)^n$ in NN and the opposite in DD. Reflection of 89 reverses the latter sign there. This leaves a common half-period shift and a relative sign in the four 4567 oscillators. Equivalently there are two internal half-turn twists. In the spin trace the internal theta characteristics shift by $\pm1/2$ in their second entries. This interchanges 3 and 4, kills the internal $\theta_1(0)$ factors and puts $\theta_2(0)$ in the twisted boson denominator. The remaining two terms have opposite GSO signs. The relative sign is fixed by keeping the Sp vector. The usual hatted phases cancel in the ratio, with angle variables still proportional to the **imaginary length**. In period-one theta notation the two unreduced ratios are

$$
\mathcal S_{37}=\frac{\theta_2(0)^2\theta_3(z_1)\theta_3(z_2)-\theta_3(0)^2\theta_2(z_1)\theta_2(z_2)}
{\theta_4(0)^2\theta_1(z_1)\theta_1(z_2)},\qquad
\mathcal S_M=\frac{\theta_3(0)^2\theta_4(z_1)\theta_4(z_2)-\theta_4(0)^2\theta_3(z_1)\theta_3(z_2)}
{\theta_2(0)^2\theta_1(z_1)\theta_1(z_2)}.
$$

Use $(j,p,U)=(4,1,i\tau)$ or $(2,2,1/2+it)$ respectively. Write $l=\operatorname{Im}U,\ z_i=ipl\arctan b_i/\pi$. The addition identity gives

$$\mathcal S=1+\frac{2\theta_j((z_1+z_2)/2)^2\theta_1((z_1-z_2)/2)^2}
{\theta_j(0)^2\theta_1(z_1)\theta_1(z_2)}.$$

Set $C_j=\theta_j''/(4\theta_j)-\theta_1'''/(12\theta_1')$ at zero, with period-one derivatives. Then

$$p^2 b_1b_2\mathcal S=
p^2(b_1^2+b_2^2)/2-p^4 J(b_1^2-b_2^2)^2/2+O(b^6),
\qquad J=\frac1{3p^2}+\frac{l^2 C_j(U)}{\pi^2}.$$

The $1/(3p^2)$ comes from the cubic in the arctangent. The Möbius multiplicity in these units is −2 since its charge-squared factor is four and the projected log is −8. Its exponential is $e^{-4rt}$. Matching closed lengths sets $t=\tau/4$ because the transverse lengths scale as $1/\tau$ and $1/(4t)$. Using the same lower open cutoff spuriously leaves a finite Maxwell shift. At matched lengths the two quadratic terms cancel pointwise. The residual quartic is

$$8q^4\alpha'^2\int_0^\infty e^{-r\tau}
[J_{37}(\tau)-4J_M(\tau/4)]\,\frac{d\tau}{\tau}.$$

**Image cylinder.** Before projection the untwisted four-angle spin identity with two zero twists gives a numerator proportional to $\theta_1((z_1+z_2)/2)^2\theta_1((z_1-z_2)/2)^2$. Its first term is quartic. At this order all oscillators cancel by $\theta_1'(0)=2\pi\eta^3$ against the denominator from the twisted planes and the free oscillators. Thus the half-vector result 2 survives at every positive separation in the flat trace. The neutral equal-field 33 sector has zero relative twist. Counting the long-range image interaction again as a separate classical warp would duplicate it.

## Why the surviving coefficient is positive

Under S for the annulus and $U\mapsto(U-1)/(2U-1)$ for the Möbius strip the Gaussian curvature cancels in $C_j$. The annulus exchanges 4 with 2. The second transformation leaves 2 fixed and takes $1/2+i\tau/4$ to $1/2+i/\tau$. Its weight factor is $(2U-1)^2=-\tau^2/4$. The constant terms cancel. At $V=i/\tau$ this gives

$$J_{37}-4J_M=\frac{C_2(V+1/2)-C_2(V)}{\pi^2}
=8\sum_{n\ {\rm odd}}\sigma(n)e^{-2\pi n/\tau}
=\frac12\theta_2(0|2i/\tau)^4
=\frac{\tau^2}{8}\theta_4(0|i\tau/2)^4.$$

Here $\sigma$ sums positive divisors. The logarithmic theta products give $C_2(V)/\pi^2=-1/6-4\sum \sigma_{\rm odd}(n)e^{2\pi inV}$, where the subscript restricts the divisors. The half shift keeps only odd **total** winding in the difference. Equivalently use $C_2/\pi^2=-(\theta_3^4+\theta_4^4)/12$ and duplication. See [Jacobi products](https://dlmf.nist.gov/20.5) and [theta identities](https://dlmf.nist.gov/20.7). Our initial numerical implementation retained even multiples of odd divisors. It failed the product identity. The corrected odd-multiple sum uses $1/(2\sinh x)$ in place of $1/(\exp x-1)$. At winding two the correct weight is zero.

Define $\Delta=A-\beta_{\rm ND}/2=C-\beta_{\rm ND}/2$. The ND argument is in [multiplets](multiplets.md). With $x=r\tau$,

$$\boxed{\Delta=\frac{\alpha^2}{m^4}F(r),\qquad F(r)=2+4H(r),\qquad
H(r)=\int_0^\infty xe^{-x}\theta_4(0|ix/(2r))^4 dx.}$$

Each positive product factor $(1-w^{2j})(1-w^{2j-1})^2$ decreases as $w=\exp[-\pi x/(2r)]$ increases. At finite r the product lies strictly between zero and one. Dominated convergence gives $F(0^+)=6,\ F(\infty)=2$ and strict decrease. The **dimensionful** excess vanishes at large separation. For one isolated stack the mass-doubling fraction lies strictly between $1/48$ and $1/16$. The lower bound is loose.

Two numerical checks are $H=128r^2\sum_{n\ {\rm odd}}\sigma(n)K_0(2\sqrt{2\pi rn})$ and $3H=4R(r)-R(2r)$ with [the prior 37 function](../LAW-0136/annulus.md). [surface.py](surface.py) tests both unreduced spin sums through quartic, modular identities, a split quadrature, winding cutoff doubling and the R combination. [Raw checks](surface.log) · [table](threshold.csv). Maximum absolute disagreement of the two F calculations was below $10^{-13}$. This validates the reduction conditional on the trace. It cannot validate the boundary-state prescription from numbers alone.
