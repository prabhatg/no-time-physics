# A count cannot be the unscreened trace of stationary Lorentz-invariant stress

**VERIFIED under explicit hypotheses.** Let a symmetric random stress on flat 3+1 spacetime be conserved in the distributional sense. Assume translation stationarity, Lorentz invariance of its covariance, positive semidefinite locally finite tempered matrix spectrum and no random four-momentum-zero offset. Write τ for its trace, M for the reduced Planck mass. For a normalized average over a truncated past cone of depth L with **fixed nonzero laboratory resolution**,
$$
{\rm Var}(\bar\tau_L)=O(L^{-5}).
$$
This rate is sharp. It excludes rms proportional to $M^2/L^2$ as an asymptotic law for that trace. A smooth band-limited spacetime window dilated in all four directions gives the stronger $o(L^{-6})$ variance rate. These are statements about an invariant **state**. Lorentz covariance of the equations alone is insufficient.

**CONDITIONAL relevance.** In LAW-0169 take $dN-M^4dV$ and divide by physical volume. For the cone $0<t<L,|\mathbf x|<t$, $V=\pi L^4/3$. Pure vacuum stress contributes trace −4 times this density. Its variance is $48M^4/(\pi L^4)$, including the same leading term after fixed normalized smooth readout, by convergence of the rescaled window in mean square. A traceless receiver leaves the trace unchanged. A receiver with trace of its own may screen this noise. A change in the asymptotic law is then a prediction for the *total* source.

## 1. Positivity near the light cone

**VERIFIED analytical argument.** The [independent calculation](ward/README.md) proves the white case. The [orbit-measure audit](ward/scale-review.md) handles colored spectra, singular components, both frequency signs, and the null little group. For $q=|\mathbf k|, s=\omega^2-q^2$ and trace spectral measure ν, conservation and invariant regression give, off the cone,
$$
\frac{d S_{ab,\tau}}{d\nu}=\frac{\eta_{ab}+k_a k_b/s}{3},
\qquad
d S_{00,00}\ge\frac{q^4}{9s^2}\,d\nu .
$$
This is a covariance inequality. A separately traceless tensor cannot cancel the forced part. The trace measure vanishes on the nonzero null orbit. On each remaining orbit family it has the local representation $\delta(\omega^2-q^2-s)d^4 k\,d\mu(s)$ up to a common convention factor. The measure on s uses a local disintegration, since the full orbits have infinite volume. Local finiteness of the energy variance on a compact shell intersecting the light cone forces $\int_{0<|s|<1} s^{-2}d\mu(s)<\infty$. A raw white trace violates this even in a bounded frequency range. Smoothing only at high frequencies cannot fix it. See [Hu and Verdaguer](https://arxiv.org/abs/0802.0658) for conserved stress noise, [Jaekel and Reynaud](https://arxiv.org/abs/quant-ph/0101116) and [Afshordi and Nelson](https://arxiv.org/abs/1504.00012) for related projector and gravitational constraints. No priority claim is made.

## 2. A finite two-band test

**VERIFIED analytical extension.** In a Euclidean Fourier ball of radius K, each orbit has measure at most $4\pi K^2$. In the spatial shell $Q\le q\le 2Q$ restricted to $|s|\le K^2$ with $Q\ge2K$, it has measure at least $2\pi Q^2/3$. Apply the previous inequality only on these same orbits. With equal Fourier conventions and normalized indicator transfer in each band,
$$
{\rm Var}(T_{00,\rm high})\ge\frac{(Q/K)^6}{54}{\rm Var}(\tau_{\rm low}).
$$
This uses the complete near-null high shell, including frequencies of order Q. K is an inverse length, with no identification with the present Hubble scale required.

**CONDITIONAL gravity diagnostic.** In the flat linear Einstein constraint $-2q^2\Psi=T_{00}/M^2$, the corresponding high-shell rms potential is bounded below by
$$
\frac{Q}{K}\frac{\sigma_{\tau,\rm low}}{8\sqrt{54} M^2 K^2}.
$$
Even if the integrated trace in only that low ball matches the Poisson value, $\sigma_{\tau,\rm low}=M^2K^2/(\sqrt2\pi)$ with Fourier measure $d^4k/(2\pi)^4$, the floor is $0.00382867\,Q/K$. At 1000 it is 3.83. **REFUTED** A controlled weak-field interpretation of that combination across those two bands. A number larger than unity flags failure of linearization. It is not a physical prediction of a giant signal in a narrow-band detector. [Arithmetic and orbit quadrature](boost.log) check constants and 400 non-null cases. No comparison of two frequencies at fixed spatial momentum is implied.

## 3. Closing the sharp-window loophole at finite resolution

**VERIFIED analytical extension.** For $A=Lq,B=L\omega$ the normalized cone Fourier window up to conjugation is
$$
K_L=\frac{12}{A^3}\int_0^1 e^{iBu}(\sin Au-Au\cos Au)\,du .
$$
Set $d=||\omega|-q|$. There is an absolute constant C with
$$
|K_L|\le \frac{C}{(1+Lq)^2(1+Ld)} .
$$
For $A\le1$ use the derivative $A^2u\sin Au$ bounded by $A^3u^2$, the zero lower endpoint and one integration by parts for large B. For A above one, separate the two phases $B\pm A$. The zeroth and first polynomial moments of each phase are bounded by a constant times $1/(1+|B\pm A|)$. This proves the estimate uniformly, including grazing phases.

Multiply by a fixed laboratory Fourier response W, smooth with rapid decay and W(0)=1. Equivalently convolve in spacetime with a fixed smooth normalized physical readout, which may have compact support. Using $|s|=d(|\omega|+q)$ gives
$$
L^5 |K_L|^2 |W|^2 \le
\frac{2C^2}{s^2}\frac{L^3(\omega^2+q^2)}{(1+Lq)^4}|W|^2 .
$$
On a timelike sheet integrate with $q^2 dq\,d\Omega/(2|\omega|)$. The remaining factor $(\omega^2+q^2)/|\omega|\le2|\omega|$ is controlled by W, while $\int_0^\infty L^3 q^2(1+Lq)^{-4}dq=1/3$. On a spacelike sheet integrate with $q\,d\omega\,d\Omega/2$. Use $(\omega^2+q^2)q\le2q^3$ and $(Lq)^3/(1+Lq)^4\le1$. The remaining integral in ω converges. Both orbit bounds decay faster than any power at large |s| after retaining part of W's decay. The radial measure grows at most polynomially there by temperedness and the orbit volume in balls of radius of order $\sqrt{|s|}$. Integrate using the cone constraint of section 1. This yields the stated $O(L^{-5})$ variance. [Kernel checks](cert.log) include null, near-null and oscillatory probes.

**VERIFIED sharpness challenge.** The independent reviewer supplied a massive Gaussian shell, $s=m^2>0$, both time orientations, with stress equal to the regressed part. Require W nonzero near $(m,0)$. For $0\le q\le1/(2L)$ two integrations by parts give
$$
K_L=e^{iB}\frac{12(\sin A-A\cos A)}{iBA^3}+O(B^{-2}).
$$
The numerator divided by $A^3$ is uniformly positive there and derivatives of the normalized integrand remain bounded. Squared weight is at least a constant times $L^{-2}$ on orbit volume of order $L^{-3}$. The closing time cap supplies the leading term. Faster universal decay is impossible for this window.

**UNRESOLVED scope.** Removing fixed smoothing altogether, shrinking the resolution as L grows, changing the state with L, using a preferred fluid frame or finite initial surface, or including dynamical expansion requires a new argument. A fluctuating constant is explicitly removed. Semiclassical gravitational vacuum polarization can change the metric response in section 2 without changing the covariance inequality. The calculus and disintegration are analytical. Solver checks cover stated algebra only.
