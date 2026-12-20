# Can the timing prescription reverse the stationary current test?

[Plan](vectorplan.md) · [Arb calculation](vector.py) · [Results](vector.log)

I received the stationary optical metric, the straight reference path definition of pair time and the target 1/4. I derived the vector response independently from the lapse and spatial strain calculations, using [0336's moving-cone method](../LAW-0336/shear.md) and the same mean action. The second gate below was constructed after seeing the first result. The ingredients of the stationary reduction are standard, including the [optical geometry of stationary light rays](https://arxiv.org/abs/0811.2877).

## Orientation, distance and relaxation

In signature −+++ use
$$
 ds^2=-(dt-A_i dx^i)^2+d\mathbf x^2,\qquad A(\mathbf x)=\mathbf B\times\mathbf x/2.
$$
The four-volume element stays fixed. A constant shift and an exact gradient can be absorbed by changing the time coordinate. For gradient order two, spatial isotropy, parity and invariance under stationary time shifts select $|\nabla\times A|^2$ up to divergences. The Einstein comparison $R_4/2$ contributes $F_{ij}F^{ij}/8=B^2/4$ with $F=dA$. Work locally on a patch bigger than the window with small B, then take derivatives at zero. The unbounded homogeneous rotational metric need not be globally causal. This test excludes signals that leave the patch and return via an external shortcut.

Let $L_{xy}$ be the straight line integral of A, and $T=\Delta t-L_{xy}$ the reference gate. For a leg of optical length a and direction n, the future null travel time minimizes Euclidean length plus the line integral. For a transverse displacement $\xi(l)$ vanishing at both endpoints the terms to minimize at second order are
$$
 \int_0^a\left[|\xi'|^2/2+\xi\cdot(\mathbf n\times\mathbf B)\right]dl.
$$
The solution is $\xi=l(l-a)(\mathbf n\times\mathbf B)/2$. Hence
$$
 d_F(x,y)=a+L_{xy}-a^3|\mathbf n\times\mathbf B|^2/24+O(B^3).
$$
The shift of the reach radius at fixed T averaged over direction is $T^3 B^2/36$. Terms in the line integral reverse when the endpoints are exchanged, but the relaxation term does not.

For endpoints $0,\mathbf r$ and intermediate position p, the bent two-leg time at first order differs from the direct reference by $\mathbf B\cdot(\mathbf p\times\mathbf r)/2$. Its integral in the unperturbed diamond vanishes by reflection, so no square of a first-order volume perturbation contributes. Put $a=|\mathbf p|,b=|\mathbf r-\mathbf p|,s=a+b,u=(a-b)/r$. Integrating the positive available time and then averaging over orientations gives the coefficient per $B^2$
$$
 V_2=\int_{s<T}\frac{a^3+b^3}{36}\,d^3p+
 \int\delta(T-s)\frac{|\mathbf p\times\mathbf r|^2}{24}\,d^3p .
$$
The shell term follows from the second derivative of the positive part. In prolate coordinates $d^3p=\pi ab\,ds\,du$ after azimuth integration, with $r<s$, $|u|<1$, and $|\mathbf p\times\mathbf r|^2=r^2(s^2-r^2)(1-u^2)/4$. The two terms divided by $\pi(T^2-r^2)$ are $(5T^4+10T^2r^2+r^4)/8640$ and $r^2(5T^2-r^2)/1440$. With $v=r/T$, $w=v^2$, their sum yields
$$
 V_2=\pi T^6(1-w)(1+8w-w^2)/1728 .
$$

## From the displaced cone to the current coefficient

Let $\alpha=\pi/24$, $z=\alpha\rho T^4(1-v^2)^2$, $W(z)=e^{-z}(1-9z+8z^2-4z^3/3)$. The contribution before angular and action prefactors is $T^5$ times
$$
 \frac{W(0)}{36}+\int_0^1v^2\rho T^{-2} W'(z)V_2\,dv
 =\int_0^1 \frac{1+24v^2-5v^4}{288}W(z)\,dv.
$$
Indeed the interior integrand on the left is $-v(1+8w-w^2)\partial_v W/288$. Its integrated boundary at one cancels the reach term. This also gives zero for a zero layer. Multiply by $-16\pi\rho^{3/2}/\sqrt6$ and integrate $T^5(1-jT)dT$ on [0,1], with j=0 hard and j=1 tapered. Call the resulting coefficient d, so $H=4d$ in the inverse. The transverse quadratic action is $d q^2 A_\perp^2+\mathbf j_\perp\cdot\mathbf A_\perp$. Its stationary response has coefficient $-1/(2d)=-2/H$ before dust normalization. If d vanishes the transverse inverse is singular.

On the Mellin contour use $M(p)=-4\Gamma(p)(p-1/2)(p-1)(p-3/2)/3$. Integrate the displayed polynomial against $(1-v^2)^{-2p}$. The beta functions have residues $1/256$ at $3/2$ and $1/768$ at 2 and vanish at $7/4$. The time factor is $1/(6-4p)$ for the hard window and $1/[(6-4p)(7-4p)]$ for the taper. Start in $0<\Re p<1/2$ and take minus the residues when shifting right past $5/2$. Gamma decay controls the shifted integral, and the lower simple radial poles cancel against zeros of M. This gives
$$
 d=1/4+(1-2j)\sqrt6/(\pi\sqrt\rho)+O(\rho^{-1}).
$$
A stationary time shift changes the uncorrected time difference, so imposing the same numerical cutoff on that difference would change the test.

For independent quadrature write $h=\sqrt{1-T^2+r^2}$. After exchanging integrations, use $I_n=\int_{\sqrt{1-h^2}}^1 T^n\,dT/\sqrt{T^2-1+h^2}$ with $I_0=\operatorname{atanh}h$, $I_1=h$ and $nI_n=h+(n-1)(1-h^2)I_{n-2}$. The remaining integral before the common prefactor is
$$
 \int_0^1\frac{h W(\alpha\rho(1-h^2)^2)}{288}
 \left[\frac{11h-h^3-9(1-h^2)^2\operatorname{atanh}h}{2}
 -j\frac{h(3+20h^2-11h^4)}3\right]dh .
$$
Arb integrates up to $1-2^{-125}$. The omitted integral is bounded by $2^{-125}$ since $|W|<2$ on this tail, and the bracket before division by 288 is bounded by 39 using $(1-h^2)\operatorname{atanh}h\le h$. At the additional density $2^{36}$ the first 176-bit calculation missed the requested $10^{-16}$ radius, reaching $1.29\times10^{-15}$. With 200 bits and tolerances tightened from $10^{-33}$ to $10^{-36}$ all pass. Direct moving-boundary Gaussian quadrature at the two low densities agrees to $10^{-8}$. At 65536 the two coefficients .25309198 and .24693898 pass the 2% comparison. At 16 they even differ in sign.

## Exploratory rival that changes the leading power

Under the **same stationary gauge transformation** a different clock is equally invariant. Use the forward fastest ray and the optical length r of the reference geodesic to gate on
$$
 T'=\Delta t-d_F(x,y)+r .
$$
It equals T for every scalar and spatial metric when $A=0$ in optical variables, and for exact shifts after changing the time coordinate. For small curl it changes by the positive relaxation amount, with orientation average $T'-T=r^3B^2/36$. This prescription uses propagation and optical geometry that are external to the count rule. It defines a different action, even if it agrees on the entire static scalar calibration. For the quadratic correction the lower gate is immaterial since the flat reach requires $T\ge r$. The hard window acquires a negative delta at its upper edge and the taper acquires a negative unit interior weight from differentiating its window. Both shifts of the action have positive sign after multiplication by the negative pair prefactor.

The radial correction integrates exactly. Substituting $y=1-v^2$ and using $6 W(xy^2)=\partial_y^3(y^3e^{-xy^2})$ gives
$$
 \int_0^1 v^5 W(x(1-v^2)^2)dv=e^{-x}/6 .
$$
The increments of d are therefore
$$
 \Delta d_0=\frac{2\pi\rho^{3/2}}{27\sqrt6}e^{-\alpha\rho},\qquad
 \Delta d_1=\frac{\pi\alpha^{-7/4}}{54\sqrt6}\rho^{-1/4}\,\gamma(7/4,\alpha\rho),
$$
where the last symbol is the lower incomplete gamma integral. The [calculation](vector.log) checks both against unsimplified integrals at 1, 16 and 256. The tapered shift approaches $0.766271975028\rho^{-1/4}$ at leading order. It dominates the original negative correction. At $2^{36}$ the tapered d moves from .249997026 to .251493651. 

In the notation of the [scalar audit](audit-scalar.md), on the tapered branch $f=1-a_0$, $\gamma-1=2a_0$, $m=3a_0/2$ through first order in $a_0=12\sqrt6/(5\pi\sqrt\rho)$. For the forward gate $1-f/H$ is now positive of order $\rho^{-1/4}$. In the luminal constant-numerator test the left side $(\gamma-1)^2$ is of order $\rho^{-1}$, while $8m(1-f/H)$ is positive of order $\rho^{-3/4}$. Thus at sufficiently large density the vector and scalar radiation sign tests can pass with extra polarizations. This establishes only a pole-level possibility, conditional on the full stationary calibration and imposed gate. The current experiment could discriminate the gates even at identical lapse and dust readings. No causal microscopic dynamics or measured wave speed follows.
