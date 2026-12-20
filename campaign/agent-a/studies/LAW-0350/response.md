# A finite test of matter, current, stress and geometry

## One field, three operators

Use a free massless complex scalar with conformal coupling $1/6$ in 3+1 de Sitter, conformal vacuum, c=ℏ=1. The gauge potential is an external source set to zero after differentiation. Along a geodesic put $C=1/(4\pi^2)$ and
$$
 D=\tfrac14 H^2\operatorname{csch}^2[H(s-i0)/2],\qquad W=-CD.
$$
This follows by multiplying the Minkowski vacuum function by inverse endpoint scale factors. See [the detector calculation](https://arxiv.org/abs/gr-qc/0404058) and [conformal tensor structures](https://arxiv.org/abs/hep-th/9307010). The stationary scalar thermometer is the usual Gibbons–Hawking result, as [Agent B](https://github.com/prabhatg/no-time-physics/pull/741) stressed.

Take the connected Wightman functions of the neutral mass operator $:\phi^\dagger\phi:$, the proper charge density $ie\phi^\dagger\overleftrightarrow{\partial_0}\phi$, and improved proper energy density. With common proper frames these are $C^2D^2,4e^2C^2(-D)^3,8C^2D^4$ respectively. For the current use $2e^2[(W')^2-WW'']$ and $D''=6D^2+H^2D$. For stress the flat on-shell operator is $|\dot\phi|^2+|\nabla\phi|^2/3-(\phi^\dagger\ddot\phi+\ddot\phi^\dagger\phi)/3$. Wick contraction at purely temporal separation gives $8C^2/(s-i0)^8$, extended by conformal factors. Local anomaly shifts to the mean cancel in the connected separated function. Use the vacuum Wightman boundary prescription, without freely fitted source contact terms. These are assumptions about the state and operator, not a quantization of the random order.

Using the transform with $e^{-i\omega s}$, contour integration of the double poles gives $S_1=2\pi\omega/(\exp(2\pi\omega/H)-1)$ for $-D$. Differentiating $D^n$ twice gives
$$
 S_{n+1}=\frac{\omega^2+n^2H^2}{2n(2n+1)}S_n .
$$
These spectra are nonnegative. For a detector with real switching χ and gap E, integrate against the even unit-mass power spectrum of χ around E. Assume weak linear coupling to each operator, initially factorized preparations, matched exposure for both signs and fixed positive gain for a channel over the entire gap sweep. At order coupling squared the two signs correspond to preparing ground and excited probes. Their **difference** divided by E cancels the Bose denominator. After absorbing constants into the gain it is
$$
 Y_n(E)=\frac{g_n}{E}\,\mathbb E_u\left[(E+u)\prod_{j=1}^{n-1}((E+u)^2+j^2H^2)\right].
$$
Here u has that even spectral distribution. Require moments through order six and integrable transition responses. Normalize this polynomial in $E^2$ by its leading coefficient. Its next coefficient is
$$
 b_n=\frac{n(n-1)(2n-1)}6 H^2+\binom{2n-1}2 v,\quad v=\mathbb E[u^2].
$$
The two contributions come from choosing one mass-like factor or two powers of u. Consequently
$$
 H^2=(3b_3-10b_2)/5,\qquad v=(5b_2-b_3)/5,\qquad
 \boxed{5b_4=21b_3-35b_2}.
$$
This is a gain-independent consistency test. Each of three channels may have its own unknown constant gain. The stresses are held out from the first two fits. The same clock, bandwidth and independently calibrated gap ratios matter. With bandwidths $v,v+d,v+2d$ the null test still passes while inferred $H^2$ shifts by $6d$. Lean and Z3 check this alias. Gains varying with gap can also defeat the test.

Combine with the [order measurement](geometry.md) on a geodesic of duration τ. The dimensionless ratio
$$
 \frac{\tau^2(3b_3-10b_2)}{20\operatorname{atanh}^2(\sqrt z)}
$$
must equal one for $z>0$. Use independently recorded ticks for τ and the transition gaps in inverse ticks. Do not use H recovered from the probe itself to synthesize the clock. This is a shared prediction across instruments. Their individual models are tested here, with no experimental joint reading.

## How much switching matters

[Response code](response.py) and [raw values](response.csv) use Gaussian $\chi=\exp(-t^2/2\sigma^2)$, $v=1/(2\sigma^2)$, quadrature to 12 scaled frequency offsets on each side and comparison with the exact odd polynomial. Gaussian switching has infinite tails. For a genuinely compact alternative use $\cos^4(\pi t/2\sigma)$ on $[-\sigma,\sigma]$ and zero outside. Parseval gives spectral moments from harmonics 0,1,2 with relative weights 36,32,2 and unit frequency $\pi/\sigma$. For compact gates only differences were calculated. The fixed test uses gains 7,.25,11 with known constants absorbed. The [eight fits](response.log) satisfy the coefficient and withheld gap tolerances. This is a synthetic consistency check, with the compact data produced from the polynomial itself.

|Gaussian width|Scalar ratio, lower H|Higher H|
|---:|---:|---:|
|1|.49486|.52339|
|5|.04997|.23207|
|20|.00710|.20308|
|80|.00560|.20114|
|Stationary|.00551|.20101|

The scalar comparison models a single real component with a reference, or a charge-exchanging detector and compensating charge reservoir. Physical work to prepare the gap, support accelerated probes, reverse the preparation, switch the couplings and read the channels is external. The source supplies energy and any exchanged charge. A transition contributes ±E to the detector, the field and pump balance it. There is no closed-apparatus gravity calculation. In particular the connected energy measurement does not supply the mean stress driving the metric.

**Conditioning failure and repair.** [Corner tests](errors.log) independently perturb each odd reading by up to $10^{-4}$ fraction. For fixed data boxes, a ratio of linear forms with positive denominator takes extrema at corners. The original .1,.2,.4,.8 plan can lose the sign of the leading stress coefficient on the upper branch for a short compact switch. An exploratory .1,.8,2,4 sweep keeps recovered $H^2$ within 3.1% in all eight boxes. The worst stress residual divided by $H^2$ still reaches 1.3073. These numerical tests assume precision on the **difference**, with no demonstrated event budget, bandwidth-dependent efficiencies or background subtraction.

## Rivals and the need for a spatial test

An inertial flat thermal bath at $T=H/2\pi$ matches W along one line. It matches every neutral scalar Wick correlation there and the time current. The de Sitter spatial mixed derivative at equal comoving position is $2C\delta_{ij}D^2$ in proper frames. The thermal one follows from the wave equation as $-\delta_{ij}W''/3$. Therefore spatial current in the bath has an extra $-(2/3)e^2 C^2H^2D^2$ relative to the time component. The stationary ratio is $1-(10/3)H^2/(\omega^2+4H^2)$ versus 1 in de Sitter. This strict deficit survives positive shared spectral averaging. At width 20 the excitation ratios of space to time current in the bath are .27073 and .17973. This test needs matched gains, or compare normalized spatial $b_3$ whose curvature term becomes $5H^2/3$. The scalar temperature alone is insufficient.

Uniform acceleration H in Minkowski vacuum instead matches the full one-line conformal tensors in transported frames. In the symmetric pair frame the separation is purely temporal and the conformal inversion tensor relates the two rapidity frames with reversed time direction. Thus even the stress check need not determine spacetime curvature. See [array tests](array.md).
