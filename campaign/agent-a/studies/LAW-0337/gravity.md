# What a conserved stress actually tests

[Protocol](plan.md) · [Lens integral](scalar.py) · [Quadrature](exchange.py) · [Exact small-wave expansion](symbol.py) · [Transfer](sources.log) · [Matter examples](stress.log)

## Scope and coordinates

Use the mean of the [four-dimensional causal set action](https://arxiv.org/abs/1001.2725) as in [LAW-0336](../LAW-0336/shear.md), including its normalized 192-layer alternative. Integrate over static spatial Fourier modes in a fixed time slab of duration L. Set L=1, so D is the proper Poisson density times L⁴ and q denotes the physical wave number times L. Use signature −+++. No added end functional. For h=cos(qz+φ) use the metric

$$ds^2=e^{2ah}[-dt^2+dz^2+e^{2bh}(dx^2+dy^2)],\qquad c=a+b,\quad j=4a+2b.$$

The observer at a crest experiences log lapse a and log transverse scale c. A transverse null path has log coordinate travel time per coordinate span b. Conformal changes affect the intensity through j and leave the order on fixed points unchanged. The optical deformation moves the causal threshold itself.

Subtract the phase-averaged homogeneous quadratic coefficient along each direction at fixed coordinate L. This removes the local zero-derivative potential including the single-element term. The slab can privilege a lapse. This procedure effectively chooses its own local subtractions and leaves absolute vacuum gravity open. For the static spatial Ward check first allow a longitudinal exponent d(z). The change of coordinate $dZ=e^{d(z)}dz$ removes it exactly. It shifts the argument of other profiles by a first-order amount. In the quadratic action this shift couples only to the translation-invariant first variation, including the spatial averaging volume. Removing the homogeneous local functional cancels precisely that tadpole. The residual quadratic form is independent of d. This argument requires the averaging measure to transform too. It supplies no time-dependent Ward test and no proof that the unmodified slab is stationary.

In units of $q^2/2$ the quadratic action on (a,c) is the matrix K. For the average Einstein action R/2, proper longitudinal derivatives of the three log factors (a,c,c) give pair products $2ac+c^2$ after integration by parts and averaging $h'^2$. Hence $K_E=((0,1),(1,1))$. The time boundaries of the slab need not respect the boost symmetry that would otherwise reconstruct K from shear A and conformal B. We test this [independent prediction](rival.md).

## Calculation

Write $g=\pi/24$. For an ordered pair of duration T, scale space by T, let v be radial separation in these units, $w=v^2$, $H=qT$, $\lambda=DT^4$, $V_0=g(1-w)^2$, and $W(z)=e^{-z}\sum v_n z^n/n!$, evaluated at $z=\lambda V_0$. The overall multiplier on the spatial integral is $-4D^{3/2}(1-T)T^3/\sqrt6$ before integrating T from 0 to 1. The optical spatial metric has x,y exponents b and z exponent zero. The exact diamond integral is

$$V=\int e^{jh(p_z)}(1-d_A-d_B)_+\,d^3p.$$

Both endpoint intensities enter the outer pair measure. Expand an optical leg of length r as $r+b d_1+b^2d_2$. With cosine μ to the z axis, $d_1=r(1-\mu^2)\int_0^1h(z_0+r\mu t)dt$. Minimizing squared length as in the parent gives, with $x=Hr\mu,\ S=\mathrm{sinc}^2(x/2)$ and brackets here uniform on μ,

$$L_r=\langle(1-\mu^2)^2 S\rangle/2,\qquad
\frac{\overline{d_2}}r=\frac12\left[\frac23-L_r-\frac{(Hr)^2}{2}\left\langle[4\mu^2(1-\mu^2)+(1-\mu^2)^2]\frac{1-S}{x^2}\right\rangle\right].$$

The path correction uses the Dirichlet inverse of the second derivative with a minus sign. The polarization is now diag(1,1,0), so the axisymmetric harmonics include l=0,1. A change of multiplicity of the shear result would miss them.

Let C be the endpoint cosine $\cos(Hv\mu_v/2)$ and F the real midpoint diamond form factor in [trace.py](trace.py). Define J as the midpoint Fourier amplitude of $-\int_{A+B<1}(d_{1A}+d_{1B})d^3p$ before phase averaging. In each leg expand $(1-\mu^2)\int_0^1 e^{iHr\mu t}dt=\sum i^l c_l(Hr)P_l(\mu)$. Coefficients follow by integrating each power against Legendre polynomials. The prolate variables $s=A+B,\ u=(A-B)/v$ give measure $\pi AB\,ds\,du$. With the endpoint axis cosine $(v+su)/(2A)$ average each harmonic by the addition theorem. Multiply by the endpoint phase, take the real part and double with negative sign to obtain J. The two shell legs point out from the intermediate point and have mutual cosine $(1-v^2)/(2AB)-1$.

For each of the coefficients of b² and jb, integrate

$$R+4\pi\int_0^1v^2[\lambda W' V_2+\lambda^2 W''U/2]dv.$$

Here R includes W(0). For b² use

* $R=4\pi W(0)[-\overline{d_2}(1)+\partial_r(r^4 L_r)|_1/2]$.
* $V_2=-2\int_{s<1}\overline{d_{2A}}\,d^3p+\int\delta(1-s)\overline{d_{1A}^2+d_{1A}d_{1B}}\,d^3p$. The shell cross average is $AB\sum c_l(HA)c_l(HB)P_l(\cos\theta)/[2(2l+1)]$.
* $U=\langle J^2\rangle/2$.

For jb use

* $R=-4\pi W(0)\langle(1-\mu^2)\mathrm{sinc}(H\mu)\rangle$.
* $V_2=-\int_{s<1} A c_0(HA)d^3p+\langle CJ\rangle$ and $U=V_0\langle FJ\rangle$. The two terms of $V_2$ come from the intermediate intensity and the endpoint intensities respectively.

For numerical stability divide $U=(1-w)^2P$ before interpolating in w and H². One radial integration by parts gives

$$B_r=\frac{wV_2+[(1-3w)P+2w(1-w)P']/(8g)}{1-w}.$$

Set $b_0=B_r(0)$, $C_r=(B_r-(1-w)b_0)/w$. Integrating the $w C_r$ term by parts cancels R against $24B_r(1)W(0)$. The remaining integrand in dv is

$$24[(C_r+2wC_r')W+4b_0 zW'].$$

This split keeps the nonzero central response. Denote the normalized subtracted b² and jb coefficients by N and M. The remaining contribution is $3B(j/4)^2$. Thus

$$K_{aa}=3B/4-2M+N,\quad K_{ac}=3B/4-N,\quad K_{cc}=3B/4+2M+N.$$

[Lean](Exchange.lean) verifies this change of basis. The [first grids](grids-first.log) instead assigned the entire conformal term to a², preserving the conformal sum but failing the Einstein limit. Correct those historic entries by adding $B(-9,3,3)/4$. The independent stress reviewer caught the same error. Their original uncorrected data are retained in first512.dat and first680.dat. Their separate numerical drift exceeded .0001. The first implementation also failed a shell test at coarse resolution ([log](boundary.log)). Dividing before interpolation reduced the surface error below $4\times10^{-11}$ at both retained resolutions.

## What the expansion predicts

The [symbolic integration](symbol.log) expands only through $H^4$. Use the [parent Mellin contour](../LAW-0336/moments.md), replacing $zW'$ by $-pW$ under the transform. For a monomial $w^j$ the radial factor is $\mathrm{B}(j+1/2,1-2p)/2$. Time integration supplies $1/[(4+2m-4p)(5+2m-4p)]$ for $H^{2m}$. The original four weights give a Mellin factor $-4\Gamma(p)(p-1/2)(p-1)(p-3/2)/3$. At m=1 the p=3/2 time pole recovers Einstein, the 7/4 pole cancels and the radial pole at 2 gives the first correction. At m=2 the double pole at 2 fixes the logarithm.

Write $t=12\sqrt6/(5\pi\sqrt D)$ and $s=\sqrt6\,q^2\log D/(75\pi\sqrt D)$. Keeping only these specific coefficients for the original rule gives

$$K \supset K_E+t\begin{pmatrix}3&1\\1&-1\end{pmatrix}
-s\begin{pmatrix}31&65\\65&127\end{pmatrix}.$$

This omits a nonlogarithmic term of order $q^2/\sqrt D$, higher wave powers and further density orders. It is a Taylor-coefficient statement, not a uniform error estimate. The second matrix has quadratic form $32(a+2c)^2-(a-c)^2$. It reproduces the previous two-profile factor of 32. The first matrix fails the projector test. The 192 weights retain the derivative at 3/2 and impose a double zero at 2, removing both displayed corrections.

## Precision limits

The final two grids use (ellipsoid order, maximum harmonic, interpolation nodes, radial and time order) of (22,20,16,680) and (26,25,19,792). [Final drift](exchange.log) is below .0000022 on scalar entries. The original 512-to-680 difference and the [intermediate grids](first-refinement.log) are preserved. The high-D absolute homogeneous residual still reaches .0000697 against the .00001 target. The low-D direct controls pass. To isolate the error, flatten a uniform transverse scaling by a change of variables. The b² and jb integrands in units of π are respectively

$$4w(W+3zW'+z^2W''),\qquad -4w(2W+4zW'+z^2W'').$$

Applying the same radial reductions analytically gives $(w+5)W/4+zW'$ and $-(5w+9)W/4-zW'$. These [agree within 7 parts in a billion absolute](refine.log) after polishing Legendre nodes and weights. This isolates a conditioning problem in the interpolated homogeneous calculation. An additive correction constant in H cancels in each subtracted score. No correction was fitted. Residuals in H-dependent pieces remain possible. The reported numbers describe a numerical comparison with one failed diagnostic. Neither the quadrature nor the spectral interpretation is certified.

## Conserved source, calibration and readout audit

Use $K(a,c)^t=s(1,-p)^t$, where p is the sum of transverse pressures divided by the density Fourier coefficient. The Einstein solution per unit s is $(-1-p,1)$ and normalized optical delay is $2+p$. Symmetry of the inverse gives the negative of dust delay as the lapse response to traceless radiation. For entries $x,y,z$ in the upper triangle, the change in delay under an additional drive $(1,2)$ is $(2x+y-z)/(xz-y^2)$. It vanishes in the two-projector completion. The sign of the denominator alone cannot guarantee the correct lapse.

The scalar example uses an equal-frequency interference pair with spatial momenta $(K,0,\pm k)$, $k=q/2$. Average incoherently over opposite K to eliminate transverse energy current and rotate in the transverse plane to eliminate shear. In units of the common squared field amplitude the cosine coefficients of density and summed transverse pressure are $K^2+m^2+4\xi k^2$ and $K^2+2k^2-8\xi k^2$. This follows by inserting the plane waves into the canonical scalar stress plus $\xi(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\phi^2$. The longitudinal pressure has zero cosine coefficient. With $K=m=k$ the drives in units of $k^2$ are (2,−3) and (8/3,−5/3) at zero and conformal improvement. For transverse electric Maxwell waves polarized along y, the energy cross term is proportional to $1+(K^2-k^2)/(K^2+k^2)$. It vanishes for K=0. Taking K=k gives nonzero density and tracelessness gives the normalized (1,−1). These are linear external sources with the uniform part removed. Supports, state preparation and self-consistent feedback remain additional physics.

[Source tables](sources.log) at D=262144 with 192 weights have worst matrix and inverse entry errors .03794 and .01147. The worst dust delay error is .258% relative. All eight internal-stress delay residuals are below .005, reaching .001933. The original four-layer action at D=65536 gives **positive** lapse 14.230 and **negative** delay −1.537 per unit dust drive at q=8. The 192-layer matrix still misses the .05 target at that density. Comparing equal physical modes across a factor-two window change gives maximum entry differences .00495 at the higher density pair and .10684 at the lower one. See [raw drives](stress.dat), [marks](marks.dat) and [paired measurements](readout.dat).

The physical reviewer noted that [sources.py](sources.py) shares a nested Poisson realization across the three drive strengths within each channel. The two mark channels use different draws. Link tests also reuse a common set of threshold margins. This verifies the implementation at low variance. In independent runs of 100 million marks each, the log-ratio noise scale is about .000141, well above the high-density 192-layer dust correction of at most .00000632 at s=.001. The simulated readout cannot be quoted as independent laboratory sensitivity. Clock and ruler calibrations and the launch margin distribution are inputs.
