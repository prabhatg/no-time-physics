# A transverse force test using two clock locations

Independent mathematical audit for LAW-0420. The reviewer received the spectral definitions and proposed physical assumptions. [Checks](transverse.py) and [output](transverse.log) are an independent evaluator. The numerical examples are mathematical controls, with no experimental noise added.

## Geometry and conventions

Set c and ℏ to one and use angular frequencies. Consider a weak scalar channel in 3+1 dimensions with a common positive mass measure dρ(m) including squared couplings. In a Lorentz invariant vacuum assume its connected two-point function is a positive superposition of free scalar functions. Use a linear point coupling with the same fractional frequency and mass sensitivity for both clocks and the source. At leading exchange order let a point source produce extra potential −GM Y(r)/r per unit test mass, with

$$
 Y(r)=\int e^{-mr}d\rho(m),\quad F(r)=\int f(mr)d\rho(m),\qquad f(x)=(1+x)e^{-x}.
$$

Thus the extra inward acceleration in units GM/r² is F(r). This assumes common normalization of static and dynamic couplings. No absolute value of G is derived. Remove any separate tensor force from both the measurement and its calibration. Keep the ordinary gravitational response as a separate control. A constant long-range addition can be hidden in the measured G.

Place matched stationary sensors at (r,0) and (r,s) and the toggled source at (0,0). Project both accelerations toward negative x and subtract the second reading from the first. The scalar difference, divided by GM/r², is

$$
 D(r,s)=F(r)-(r/R)^3F(R),\qquad R=\sqrt{r^2+s^2}.
$$

Measure the connected phase-rate spectrum with the source absent. Write k=√(ω²−m²), with contributions restricted to ω≥m, and define the reduced local and half-difference noise

$$
 n(\omega)=\int_0^\omega k\,d\rho(m),\quad
 n_\Delta(\omega,s)=\int_0^\omega [k-\sin(ks)/s]\,d\rho(m).
$$

The sine term follows from the angular average of a plane wave. For a canonical mode with mass sensitivity g, dρ includes g²/(4πG). The two-sided Fourier transform of the symmetrized fractional rate covariance uses the free-field factor π times the integral of δ(ω−E) over d³k/[(2π)³2E] for positive frequency. Thus the local spectrum is G n and the full difference is 2G nΔ. Factors change with spectrum convention. In SI G in these noise normalizations becomes the Planck time squared and lengths in the arguments become light-travel times.

Time synchronization, spatial projection, pulse filters and nonzero differential sensitivity are prerequisites. A single universal co-located unit cannot see its own rescaling. A delayed comparison contributes a propagation phase and may couple along the optical path. An implementation must establish the transfer to the stated equal-time difference independently. Test-mass acceleration describes the predicted weak-field contribution in a calibrated reference frame. A support force or gradiometer also has a transfer function. Screening, source size, species-dependent charges, nonvacuum populations and extra derivative couplings can spoil this comparison. A conventional scalar on a fundamental background can reproduce it.

## Positive integral identities

For the above channels,

$$
 D(r,s)=\frac{2r^3}{\pi}\int_0^\infty \omega K_0(r\omega)n_\Delta(\omega,s)d\omega,
\quad F(r)=\frac{2r^3}{\pi}\int_0^\infty\omega K_0(r\omega)n(\omega)d\omega .
$$

Here K denotes the decaying modified Bessel function. To prove the first identity for a single mass, use

$$
 \int_0^\infty \cos(ks)K_0(r\sqrt{k^2+m^2})dk=\frac{\pi}{2R}e^{-mR}.
$$

Indeed substitute the heat integral $K_0(y)=\frac12\int_0^\infty e^{-t-y^2/(4t)}dt/t$ and use the cosine transform of a Gaussian. The remaining integral is $\sqrt\pi/(2r)\int_0^\infty t^{-1/2}e^{-tR^2/r^2-r^2m^2/(4t)}dt$ giving the displayed expression. Differentiate with respect to s and divide by −s to get the sine term. Its s→0 limit gives the local term. Now substitute ω dω=k dk. Nonnegativity permits integration over the mass measure by Tonelli. The s→0 limit of the difference itself vanishes as required. Integrating F(t)/t² from r to infinity and multiplying by r also gives $Y(r)=2r^2\int_0^\infty K_1(r\omega)n(\omega)d\omega/\pi$.

For fixed s>0 and $r_j=\sqrt{r^2+js^2}$, telescope D at successive radii. This uses the same source-off two-location spectrum by translation invariance. If F(r) is finite,

$$
 F(r)=\frac{2r^3}{\pi}\int_0^\infty \omega n_\Delta(\omega,s)
 \sum_{j=0}^\infty K_0(\omega r_j)\,d\omega .
$$

The positive remainder after J terms is $(r/r_J)^3 F(r_J)\le (r/r_J)^3 F(r)$. The one-term estimate gives $D\le F(r)\le D/[1-(r/R)^3]$. These inequalities introduce no pole count or ultraviolet cutoff.

## Finite-band certificate

Set s=r, z=rω, $N(z)=r n_\Delta(z/r,r)$. The weight function for D is K₀(z), and for F it is $S(z)=\sum_{j=1}^\infty K_0(z\sqrt j)$, both under the integral $(2/\pi)\int zN(z)\,dz$ with the respective weight. A monotone sum-integral comparison gives

$$
 K_0(z)\le S(z)\le K_0(z)+\int_1^\infty K_0(z\sqrt t)dt
 =K_0(z)+2 K_1(z)/z=K_2(z).
$$

Calibration at one **shorter** radius can bound the missing mass. Take $F(r/2)\le U$. At fixed z the mode factor $v-\sin v$, with $v=\sqrt{z^2-(mr)^2}$, increases with v. Also $f(mr/2)\ge f(z/2)$ for contributing modes. Hence

$$
 N(z)\le U(z-\sin z)/f(z/2).
$$

For either D or F the missing signal outside L≤z≤H is nonnegative and at most U times

$$
 \frac{2L^3}{9\pi f(L/2)}
 +4\sqrt{2/\pi}\sqrt H e^{-H/2}(1+1/H)
 \left(1+\frac5{2H}+\frac{35}{16H^2}\right).
$$

The low end uses $z-\sin z\le z^3/6$ and $z^2K_2(z)\le2$ by the derivative identity. At the high end use $(z-\sin z)/(1+z/2)\le2$. From the integral representation of K₂ the ratio to $\sqrt{\pi/(2z)}e^{-z}$ equals the average of $(1+t/(2z))^{3/2}$ for t with gamma shape 5/2 and unit scale. Replacing the exponent by 2 gives the polynomial above. Finally bound √z on z≥H by its tangent at H. The omitted signal is below .000841 U for [.1,20] and .00001485 U for [.05,30]. These are **absolute errors in units of the earlier bound**. A weak upper calibration can still make the conclusion uninformative.

N is nondecreasing even for discrete spectra. On each bin [a,b] bound it by the two endpoints and multiply by the exact D weight $2[aK_1(a)-bK_1(b)]/\pi$. For measured spectra use simultaneous confidence limits on deconvolved endpoints and the calibration, including common systematics. Spectral bin averages cannot simply replace the point values. The script shows errors for ideal endpoint samples, not error bars on an experiment.

Without U, add arbitrary spectral weight above the band to change the force without changing the data. Even exact F(r/2)=1 does not imply exact recovery. Allocate .25 of the calibration to mr=1 and .75 to mr=20 or 60, with the corresponding weights divided by f(mr/2). The source-off spectra match through z=20 including its endpoint. The two D values are .1452200024 and .1451550060. These are mathematical measures with no upper bound on coupling. Extra restrictions required by a specific microscopic theory may narrow this class.
