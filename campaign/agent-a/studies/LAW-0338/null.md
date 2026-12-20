# A remote smooth field separates the two mean kernels

[Follow-up comment](https://github.com/prabhatg/no-time-physics/pull/716#issuecomment-7877037825) · [Design](null-plan.md) · [Arb bounds and quadrature](null.py) · [Results](null.log)

Growing link degree alone leaves locality undecided. Here a direct smooth test excludes a particular scalar normalization of the positive cover operator in the **mean**. The signed operator passes this necessary test.

## Hold calibration fixed

Condition a homogeneous Poisson process of density ρ on a probe at the origin of a null square with unit extent in each direction. Use u,v positive into the past. The future has the reflected field for symmetric operators. For a point at u,v, the intervening count has Poisson mean ρuv. The expected sum over covers therefore uses the kernel $\rho e^{-\rho uv}$. For the smeared retarded operator, summing the count probabilities against $\epsilon f(k)$ gives $r P(ruv)e^{-ruv}$ with $r=\epsilon\rho$, $P(x)=1-2x+x^2/2$ and ε=1/2. Both fields below vanish at the probe. Thus diagonal, mass and pin terms vanish. The sign of the graph Laplacian drops out in absolute values. Reflection factors cancel separately for each kernel.

Let χ be an even smooth cutoff equal to one through 1/8 and zero beyond 1/4, decreasing between. Construct it as the survival function of a smooth probability density on (1/8,1/4) vanishing to all orders at its endpoints. The local field is $uv\,\chi(u)\chi(v)$ with mixed derivative one at the origin. Normalize each operator by its own **mean** on this field. Keep that normalization unchanged. The remote field is $b(|u|)\chi(v)$ with a smooth unit plateau on [9/16,11/16], support in [1/2,3/4] and $0\le b\le1$. It vanishes on an open neighborhood of the probe, so all local differential operators without an external source return zero.

## Exact estimates

The cutoff mixture reduces both integrations to rectangles with endpoint cutoffs a,d between 1/8 and 1/4. A local rectangle gives

$$
\frac1r\int_0^{Z} x P(x)e^{-x}\log(Z/x)\,dx,\qquad Z=rad .
$$

For the cover take $P=1,r=\rho$. Bound this positive expression above by $(\log\rho+1)/\rho$ for the tested densities, using $\int_0^1 -x\log x\,dx=1/4$. The remote field contributes at least $\log(11/9)(1-e^{-\rho/16})$ by integrating v through 1/8 on the plateau. Thus the normalized magnitude diverges at least as fast as density divided by log density.

For the smeared operator the local integral equals $[(1+Z+Z^2)e^{-Z}-1]/(2r)$ by differentiation in Z and the zero limit at zero. Every rectangle gives the same sign once $z=r/64\ge 32$, and the magnitude is bounded below by $[1-(1+z+z^2)e^{-z}]/(2r)$. In the remote integral use $\int_0^y P(x)e^{-x}dx=(y-y^2/2)e^{-y}$, $y=rud\ge Y=r/16$. Its absolute value is at most $(Y+Y^2/2)e^{-Y}$. Integrating b/u multiplies this bound by at most $\log(3/2)$. Hence the normalized response tends to zero exponentially. The estimates hold after averaging the rectangle cutoffs because the local signs are uniform.

|Density|Cover absolute ratio, lower bound|Smeared absolute ratio, upper bound|
|---:|---:|---:|
|4096|88.21|3.56 × 10⁻⁴⁹|
|16384|307.15|3.83 × 10⁻²¹⁴|
|65536, additional|1087.73|2.05 × 10⁻⁸⁷⁹|

The analytic inequalities and [finite arithmetic](null.log) do not imply concentration of a single realization. The density and source supports use supplied null coordinates. Neither the locality of a normalized Green function nor the determinant response in the gravity ensemble follows. The signed operator can pass this test and still have the [exact pole](order.md) and fail the [conformal comparison](conformal.md). A common diagonal adjustment cannot change this smooth-source test.
