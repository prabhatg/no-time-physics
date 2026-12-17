# Axis interchange and a thermal instability

**A symmetric vacuum pole can disappear from the permitted thermal experiment.** With the bounded auxiliary and the parent vacuum coupling, the exchange inverse at zero momentum becomes negative on a period-16 thermal cylinder at three of four tested masses. At m=.0125 the first stable integer period in infinite space is 81. The first stable isotropic box is 147⁴. These are large-N tests of the symmetric saddle at flat links. They are neither phase transitions established at finite N nor estimates of the full gauged finite-temperature theory.

[Initial density challenge](protocol.md) · [Thermal extension](extension.md) · [Sizes and pole reconstruction](period.log) · [Axis test](swap.log) · [Density results](refine.txt)

## Which finite records can fix a vacuum speed?

Assume the measured Fourier covariance at periodic frequencies is the **restriction of one hypercubic vacuum covariance** F, with no change in the self-energy or state. Then

$$
 F(\omega,p_1,p_2,0)=F(0,p_1,p_2,\omega).
$$

A static slice at all continuous spatial momenta fixes every real frequency for waves in this plane. Fourier inversion gives all temporal moments. For a positive spectral measure on transfer values in [0,1], these moments fix the measure by polynomial density. This fixes an isolated edge with nonzero overlap or the infimum of the visible support and, when it exists, the axial curvature. One can replace continuous spatial data by exact samples on a dense sequence of larger boxes only if they restrict the same continuous F. Neither a fixed finite box nor analytic continuation of noisy records has this guarantee.

[swap.py](swap.py) compares the first periodic frequency at zero momentum with the corresponding spatial mode at zero frequency. The ratio is 1 for the flat free face line, .326673 for the [LAW-0189 gapped rival](../../LAW-0189/identification.md) and .797849 for the merging rival. Each rival represents both members of its matched pair. The period-16 constructions fail the extra interchange condition. This is stronger information than finite positive data alone.

**The extra assumption fails even for a simple pair.** Write $G_T(t,x)=\sum_n G(t+nT,x)$ for one real free line. The periodized vacuum contraction is $\sum_n G(t+nT,x)^2$. The contraction of periodic lines is $G_T(t,x)^2$. Distinct windings add strictly positive cross terms because the face Green function has a positive walk expansion. Axis interchange on a thermal cylinder rotates the compact direction as well. A screening length in the rotated geometry need not give the vacuum pole.

## Sign test without an analytic continuation

The primary model has $g^{-1}=B_\infty(0)+\kappa$, $\kappa=1/(2\pi^2)$, and an auxiliary barrier starting at fourth order. With any d of the four axes compactified to a common integer L, the normalized zero-mode bubble is the Brillouin average of $H^{-2}$. Write $D=1.5+m^2$, $\eta=1.5/D$. Let $p_r(j)$ count probabilities for a one-dimensional r-step walk with increments −1,0,1 of probabilities 1/6,4/6,1/6. Expanding the denominator and summing discrete Fourier modes gives

$$
 B_{L,d}(0)=D^{-2}\sum_{r\ge0}(r+1)\eta^r
 p_r(0)^{4-d}\left[\sum_{j\in\mathbb Z}p_r(jL)\right]^d .
$$

Each nonzero image raises the bubble. The sequence $p_r(j)$ decreases weakly for j≥0 by convolution. Thus the expression decreases with L, strictly by the term r=L. The inverse $\Gamma_{L,d}(0)=g^{-1}-B_{L,d}(0)$ crosses zero at most once as L increases. For an arbitrary momentum the bubble is no larger by Cauchy–Schwarz. Negative zero-mode curvature excludes the symmetric saddle. Positive curvature is a local check. At fixed flat links the parent barrier's trace bound also applies on the periodic box. Indeed $\|G\|\le m^{-2}$ and the Schatten product inequality gives $\mathrm{Tr}|G^{1/2}\sigma G^{1/2}|^{2r}\le m^{-4r}\mathrm{Tr}|\sigma|^{2r}$, with diagonal σ. The barrier offsets every term r≥2. This argument uses precisely the proposed barrier and the unshifted mass.

| m | First T with positive inverse, infinite space | Inverse at T−1 and T | First equal side L | Inverse at L−1 and L |
|---:|---:|---|---:|---|
| .1 | 11 | −.000537, .011352 | 19 | −.005233, .008708 |
| .05 | 21 | −.000579, .005803 | 37 | −.005284, .002243 |
| .025 | 41 | −.000590, .002720 | 74 | −.001383, .002232 |
| .0125 | 81 | −.000593, .001094 | 147 | −.001386, .000457 |

**Scaling prediction.** As $m\to0$ at fixed $A=2mL>0$,

$$
 B_{L,d}(0)-B_\infty(0)\longrightarrow
 \frac{2}{\pi^2}\sum_{j\in\mathbb Z^d,\ j\ne0} K_0(A|j|).
$$

To see the scaling, the walk variance is 1/3. Fourier inversion near zero of $[(2+\cos q)/3]^r$ gives $\sqrt{3/(2\pi r)}\exp(-3j^2/(2r))$ at diffusively scaled displacement j. The rest of the Fourier integral is suppressed because the maximum is isolated and quadratic. With $v=2m^2r/3$ each nonzero image gives $\pi^{-2}\int_0^\infty e^{-v-A^2|j|^2/(4v)}\,dv/v$. For domination, split the walk in two halves. One half must reach at least half the absolute displacement. Use the bounded-step exponential tail there and the Fourier supremum bound $C/\sqrt r$ on the other. This yields $C r^{-1/2}e^{-c j^2/r}$ for each probability. The nonzero image sum is exponentially small at small v and grows at most polynomially at large v, where the mass supplies exponential decay.

The continuum critical products are **2mT ≈ 2.00869** for one compact direction and **2mL ≈ 3.66872** for four. [period.py](period.py) counts image vectors by convolving squared integer lists and refines the image cutoff from 14 to 22. The one-direction value independently satisfies $\int_0^\infty dt/(\exp(A\cosh t)-1)=1/8$. These are numerical roots of the limiting equation. A common small-mass speed limit on the vacuum branch therefore requires a deliberate infrared size prescription in this measurement.

## Recovering the pole and its cost

Set $b=\prod_i[(2+\cos q_i)/3]/2$, $c=D/b-2=\cosh E$, $s=\sinh E$, $R=1/(bs)$ and $w=e^{-TE}$. Integrating over the spatial zone with normalized measure,

$$
 A_T=\langle R(1+w)/(1-w)\rangle,\quad
 B_T(0)=-\partial_{m^2} A_T
 =\left\langle R^2\left[\frac{c(1+w)}{s(1-w)}+\frac{2Tw}{(1-w)^2}\right]\right\rangle .
$$

In the stable symmetric saddle the normalized static charged inverse at zero gives $m^2$. This is a flat-link model input readout. No physical single-charge port in a closed gauge system is assumed. From a calibrated exchange susceptibility $\chi=B_T/(1-gB_T)$ infer $g=1/B_T-1/\chi$. Invert the vacuum bubble at imaginary external energy M,

$$
 B_\infty(iM,0)=\left\langle R^2\frac{\sinh(2E)}{\cosh(2E)-\cosh M}\right\rangle=g^{-1}.
$$

For m=.1, T=16, replacing the thermal bubble by the vacuum one in the inference gives .271863 instead of .301361. The matched estimator recovers the input pole in all 14 positive cases out of 20 at T=16,32,64,128,256. This is a noiseless model closure check with known field normalization. At negative inverse the reconstruction is refused. All static data refer to the same bare parameters before and after changing T.

## An allowed density ambiguity at a local saddle

For the original contact stabilized with $\lambda (\rho_1+\rho_2)^2/(2N)$, holding $\mu^2=b_0+2\lambda A_T(\mu^2)$ and g fixed preserves the leading charged and flavor-exchange two-point functions at that T. The bare coefficient $b_0$ compensates any change in λ. The uniform density response per flavor is $-\partial A_T/\partial b_0=B_T/(1+2\lambda B_T)$. Hence this additional calibrated source determines λ, as do two thermal mass readings with different tadpoles. This requires a mass source, known normalization or a second preparation.

For this [separate diagnostic](challenge.py) only, g was tuned to a vacuum pole 1.5 times the constituent rest energy at λ=g. At m=.1, T=16, λ/g=.51,1,4 have the same thermal mass .100243 and static inverse .038957. Their vacuum exchange masses are .299986,.299502,.298825. The density responses .553995,.375135,.126026 separate them. In the tested cases with positive thermal inverse these alternatives do **not** produce a 1% speed split. A negative thermal inverse removes six of twelve reference calibrations. More seriously, the [parent's competing condensate](../README.md) shows why even a positive local sign does not establish a physical phase for the simple stabilizer. This example concerns inference inside the symmetric equations only.

## Verification and limits

[Initial numerical output](raw.txt) failed the refinement goal at the lightest mass with the quadratic radial map. The replacement $|q|_{\max}/\pi=\sinh(5x)/\sinh(5)$ resolves the infrared region. Integrate the sector with first momentum largest and average the external direction over the three axes and both signs. Use Gauss–Legendre orders 24 and 36 per coordinate. The [refinement](refine.txt) changes the speed estimates by at most .000010 and static inverses by less than .000001. For energy M and total momentum P, replace $R^2$ in the vacuum bubble by $R(q)R(q+P)$ and $2E$ by $E(q)+E(q+P)$. Differentiate the pole equation using symmetric momentum shifts and Richardson extrapolation. Static values also agree with direct Matsubara sums. The equal-box critical signs use direct four-dimensional sums at the crossing and analytical temporal summation. Refinement differences are numerical diagnostics without rigorous quadrature enclosures.

[Lean](Axis.lean) proves unimodality, support, the strict finite winding ordering, the covariance interchange implication and a cross-term identity. [Z3](guards.py) tests the algebra, sign, density degeneracy and response conditions. The scaling limit and spectral reasoning are analytical. Run **bash axis/replay.sh** from the study directory. Duration still uses a specified transfer axis and period. Length uses the lattice spacing and box or Fourier coordinates. Neither excludes a fundamental metric with the same records.
