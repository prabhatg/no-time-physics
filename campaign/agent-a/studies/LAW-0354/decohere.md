# A massive superposition and the matter contribution to loss of visibility

[Calculation](decohere.py) · [Outputs](decohere.log) · [Pair weights](cut.md) · [Tidal readout](detector.md)

**Exploratory test requested in [#749](https://github.com/prabhatg/no-time-physics/pull/749).** In a controlled two-branch superposition of a $10^{-14}$ kg body, the massless Dirac mode of the twisted sector alone gives a leading visibility exponent of about $1.54\times10^{-153}$ in the example below. No measurable decoherence is implied. This number isolates matter coupled through the linear gravitational response. It excludes intrinsic metric fluctuations, ordinary graviton emission, thermal environments and apparatus noise. Compare [Martín and Verdaguer on induced fluctuations](https://arxiv.org/abs/gr-qc/0001098) and [Belenchia et al. on massive superpositions and radiation](https://arxiv.org/abs/1807.07015). The following source and estimate are specific to this study.

## Two branches with the same total energy and center

Use $c=\hbar=1$, signature $(+---)$, a normalized three-dimensional spatial Gaussian $f_R$ with standard deviation R per axis and $g(t)=\exp[-t^2/(2\tau^2)]$. Define $Q_{ij}(t)=Md^2\,g(t)\operatorname{diag}(1,-1,0)_{ij}$. The branches are opposite small deformations of a common mass distribution $M f_{2R}$. Add or subtract **half** of the following stress contrast,

$$
\Delta T^{00}=\tfrac12 Q_{ij}\partial_i\partial_j f_R,\quad
\Delta T^{0i}=-\tfrac12\dot Q_{ij}\partial_j f_R,\quad
\Delta T^{ij}=\tfrac12\ddot Q_{ij}f_R .
$$

This difference is exactly conserved, has zero energy and dipole integrals and mass second-moment difference $Q_{ij}$. Fix $d=1$ μm, $R=10$ μm and $\tau=.1$ s. The largest branch correction relative to the common rest density is $16(d/R)^2/(3e)=.01962$ where e is Euler's number. The branches have different distributed positions, with the same center. The contrast includes the momentum and applied stress required to drive them. A density alone switched on by hand would violate the Ward identity. The common source drops out of the visibility difference to this order.

Assume ideal coherent shaping and exact recombination in the remote past and future, with work supplied and recovered by controls that leave no additional branch record. This is a prescribed conserved source, without a microscopic device, causal material constitutive law or proof of preparability. The Gaussian tails idealize a long smooth protocol. Real supports and a recoiling source must be included in the **total** branch contrast. A branch-dependent pump state changes the overlap. Distinguishable output records could erase fringes without any gravity.

## Retarded transfer and ordered vacuum weights

Use linear Einstein response with no incoming homogeneous perturbation. The metric vertex is $h_{\mu\nu}T^{\mu\nu}/2$. The retarded response to a conserved matter tensor has magnitude $16\pi G$ times trace reversal divided by $(\omega+i0)^2-k^2$, with $k=|\mathbf k|$. Longitudinal gauge terms drop out by source conservation. Compute the leading real second cumulant $\mathcal D=-\log(\mathcal V/\mathcal V_0)$ by tracing the initially empty free matter sector. Equivalently use half the variance of the induced branch phase, or half the integrated squared difference of pair creation amplitudes. The external drive supplies the pair energy. This equality at second order requires the real branch contrast and integration over the entire protocol. A symmetrized noise power alone does not specify detector excitation or all higher cumulants.

Let $t^{\mu\nu}$ be the Fourier transform of the contrast and $t_{\rm tr}$ its Minkowski trace. For $s=\omega^2-k^2>0$, projection of its trace reversal onto the transverse three-space preserves the traceless component and multiplies the transverse trace by $-1/2$. With the forward Wightman coefficients A and B of [cut.md](cut.md),

$$
\mathcal D=\frac{(8\pi G)^2}{2}\int_{\omega>k}\frac{d\omega\,d^3k}{(2\pi)^4}
\frac{ A(s)(t_{\mu\nu}^*t^{\mu\nu}-|t_{\rm tr}|^2/3)+B(s)|t_{\rm tr}|^2/12}{s^2}.
$$

The forward integral equals the full symmetrized integral for the real source. There is no second negative-frequency factor. For the massless Dirac cut $A=s^2/(80\pi), B=0$. The timelike spectral weight cancels the squared denominator in the limit of zero retarded regulator. No massless graviton pole measure has been added here.

For $x=k/\omega$, the angular average of the two source factors is $[(Md^2)^2/2]\,\omega^4\,(2\pi\tau^2)e^{-\omega^2\tau^2-k^2 R^2}$ times $1-2x^2/3+4x^4/45$ and $x^4/90$ respectively. The code compares both to direct projection at five momentum ratios. Restoring SI units and using $\int_0^\infty y^7e^{-y^2}dy=3$ gives

$$
\mathcal D_{\rm D}=\frac{24}{80\pi}\left(\frac{GMd^2}{c^5\tau^3}\right)^2
\int_0^1\frac{x^2(1-2x^2/3+4x^4/45)}{[1+x^2R^2/(c\tau)^2]^4}\,dx .
$$

The integral is $67/315$ at zero size ratio. The explicit ℏ cancels between two matter stress insertions and two phase factors. Both quantum normalization and the SI calibration are supplied. At the stated settings, the massless conformal complex scalar gives $5.14\times10^{-154}$ and a complete periodic pair gives $2.57\times10^{-153}$. Decreasing τ tenfold multiplies the leading loss by about a million. Increasing the duration adiabatically suppresses the effect. A static contrast or common energy shift cannot create a pair at finite timelike momentum. A sharp switch would sample a different ultraviolet spectrum.

For the uniform three-site example with the [previous independently specified gap benchmark](../LAW-0353/ring.md), every massive mode has rest energy above 6.376 meV. The ratio of its spin-weighted integrand to the Dirac zero-mode integrand is bounded by 2 using the table and $0\le x\le1$. The fourteen massive species counted in real scalars and Dirac particles therefore add at most $28 e^{-y}(1+y+y^2/2+y^3/6)$ times the zero-mode result, with $y=(2m_{\min}c^2\tau/\hbar)^2>3.75\times10^{24}$. This suppression uses the Gaussian switching and assumes the specified masses. An upper bound on the lightest gap alone would not suffice.

**Scope.** The velocity scale, phase convention, split and recombination controls, M, d, R, τ, vacuum and measured G are supplied. Thermal occupations or initial branch correlations change the influence functional. The result is a conditional contribution to the loss of coherence after recombination. It gives no universal collapse time, experimental exclusion or independent emergence of length or duration.
