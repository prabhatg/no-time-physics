# What length can a torsion balance measure?

**Result.** The single-Yukawa table gives a local crossing near 57 μm for a positive one-pole control. It does not identify a likelihood for either actual continuum potential. An additional check on a published torque gives much weaker, **conditional** upper scales of 26.38 mm for the finite anchor and 51.50 mm for the minimal completion. Those are deliberately conservative scenario bounds. They are not limits reported by the experimental collaboration. Dispensing with the apparatus assumptions removes these bounds.

[Preregistered decision](protocol.md) · [Published paper](https://doi.org/10.1103/PhysRevLett.124.101101) · [Open manuscript](https://arxiv.org/pdf/2002.11761) · [J. G. Lee, UW dissertation, Tables 4.2–4.5, 8.1, 11.3–11.4 and Appendix A.1](https://digital.lib.washington.edu/researchworks/bitstreams/6013936a-da00-42b7-ba0a-4dff0cb05bf8/download) · [Numerical input](force.tsv) · [Likelihood](force.log) · [Torque arithmetic](torque.log). The force of strength 1/3 and earlier crossing estimates were known before this reanalysis. The one-run torque envelope was designed after reading the apparatus description and is exploratory.

## Static prediction in physical units

Take L as the nonlocal length, $z=L^2|\mathbf k|^2$ at zero frequency and $G(z)=1/K(z)$. Make an additional, falsifiable identification. The universal Newton interaction between conserved nonrelativistic sources uses $4\pi L^2G(z)$, with Newton's constant fixed independently and no screening, extra exchange or freedom to refit the residue. This is a static scalar ansatz. A relativistic tensor gravity theory has not been derived.

Remove the constant contact $1/D_\infty$. The contour formula and the absence of poles from [the spectrum calculation](spectrum.md) give
$$V(r)=-\frac{G_N m_1m_2}{r}\left[1+\int_0^\infty e^{-\sqrt s r/L}\rho(s)ds\right],\quad
\rho(s)=\frac{\Im K(-s+i0)}{\pi |K(-s+i0)|^2}.$$
This follows by Fourier transforming each $1/(k^2+s/L^2)$. Differentiation inserts $1+\sqrt s r/L$ inside the integral for the force. The finite anchor has signed ρ. The clipped equation has positive ρ. The constant contact cannot couple separated test bodies. The normalization of the massless pole is held fixed in this formula.

|Point separation r/L|Finite potential multiplier|Completed multiplier|
|---:|---:|---:|
|1|[1.1855,1.1924]|[1.2132,1.3424]|
|3|[1.0550,1.0579]|[1.0535,1.0571]|
|10|[1.0070,1.0084]|[1.0067,1.0081]|

[Arb integration](static.py) · [Intervals](static.log). On $0<s<.001$ the log series and the small-circle bound give $0\le\rho\le1$ for either case. For clipping, the negative support starts above 8 and on $s\le7$ the subtraction in $(1+A)K_1(-s)$ is $s\int h_-(t)/(t-s)dt$, bounded between $sA$ and $sA/(1-s/8)$. Bound the remaining positive integral by $1.700 e^{-\sqrt7 r/L}$. For the finite anchor cover through 512 and bound the remainder by the [Plancherel tail](moments.py) for j=1 and $|K|>.33/\ell$. Endpoints in the table round outward. The [endpoint audit](challenges.md) fixes a missed final cell in the original implementation and leaves these displayed bounds unchanged.

As $R=r/L\to\infty$, the potential multiplier is $1+2C/[(1+\kappa A)R^2]+o(R^{-2})$ for κ=0,1. A continuum down to zero mass produces a power correction. At small R the finite multiplier tends to zero since the signed spectral mass including the pole is zero. The completed multiplier tends to $S=P_0/D_\infty^2=2.69906046\ldots$. The first mass-squared moment is $Q=(P_1-P_0^2/D_\infty)/D_\infty^2=59.02996\ldots$. These follow from the large-z expansion of the reciprocal, or monotone convergence of its positive spectral measure. The separation in a real balance is distributed over extended bodies. Substitution of the minimum gap into the point formula would be invalid.

## Frozen table test

The comparator $G=1+1/z+1/[3(z+1)]$ has exactly one extra Yukawa of strength +1/3 and range L. Its inverse is $z(z+1)/(z^2+7z/3+1)$. Its two negative-axis denominator roots give a complete Bernstein equation (the two positive squared masses straddle one). It therefore has a cone and full interior tail. It is a separate positive control, with no assertion that it retains the finite list.

|L in μm|Lee fitted α ± σ|Positive contour|Gaussian likelihood, +1/3 versus 0|
|---:|---:|---:|---:|
|45|.257 ± .194|.699|2.226|
|50|.179 ± .142|.494|1.226|
|52.300 interpolated|.15792 ± .12743|.431 to .439|.836|
|56|.124 ± .104|.350|.268|
|63|.0862 ± .078|.251|.0122|

For the local Gaussian approximation to each separately profiled row, $\log\Lambda=\alpha(2\hat\alpha-\alpha)/(2\sigma^2)$. At 52.300 the mean and σ use linear interpolation. No likelihood was published at precisely that value. The signed positive surface in §11.4 uses Δχ²=6.17. Its crossing occurs between 56 and 63 μm, at 56.976 by log interpolation or 57.178 by linear interpolation. Including ±.0005 rounding the envelope is [56.945,57.214] μm. This local crossing assumes monotonicity. The approximate Gaussian comparison to Newton crosses 6.17 between the same reported knots, with 2.630 at 56 and 8.817 at 63. The published contour uses a different reference and should not be regenerated from the quadratic approximation. [0385](../LAW-0385/experiment.md) gives the absolute versus signed audit.

**Instrument target.** Expected separation of two fixed hypotheses by 3σ requires $\sigma\le1/9=.11111$, a 12.81% reduction from .12743. For a one-sided 3σ decision with 90% power under the other point, require $\sigma\le1/[3(3+1.28155)]=.07785$, about 39% lower. If today's central estimate stayed fixed, both endpoints would be at least 3σ away at σ≤.05264. More data cannot be assumed to move the mean to either point.

## Why the table cannot give the requested general fit

The paper uses 95 triplets. The dissertation describes spline torque templates, refitting five nuisance parameters, and gives processed in-phase torque values and uncertainties. I did not find a public complete template bank with cross-range nuisance response or a joint non-Yukawa likelihood. A table of best fits is insufficient even in a simpler linear Gaussian problem.

After whitening and projecting fixed common linear nuisances let y be the Newton residual and $t_i$ a unit-strength Yukawa torque template. A row gives $\|t_i\|=1/\sigma_i$ and $y\cdot t_i=\hat\alpha_i/\sigma_i^2$. For strengths w the needed log likelihood is
$$-2\log\Lambda=w^\top H w-2w^\top b,\qquad H_{ij}=t_i\cdot t_j,\quad b_i=y\cdot t_i.$$
Only the diagonal of H is fixed. Even knowing $\|y\|^2=274.99$ leaves a range. For finitely many exact rows define $q_i=|w_i|\sqrt{H_{ii}-b_i^2/\|y\|^2}$. Then $w^\top H w$ lies between $(w^\top b)^2/\|y\|^2+\max(0,2\max q_i-\sum q_i)^2$ and $(w^\top b)^2/\|y\|^2+(\sum q_i)^2$. Decompose along y and form a polygon in its perpendicular plane to attain these endpoints. Off-grid continuum templates are less constrained still.

At 50 and 56 μm choose correlations .50 and .99. Both pass the Gram determinant check. With weights 1/6 each the likelihood ratios are 1.611 and .641. With .25 each, Δχ² values 2.939 and 7.087 straddle the frozen threshold. Other row vectors can be appended by fixing their projection on y. This counterexample concerns the Gaussian summaries and does not purport to model the actual apparatus. The preregistered **continuum table likelihood is unidentified**. Multiplying rows would reuse the same observations.

## Extra real-data test using a single measured harmonic

Use the processed 120th harmonic, run6276, gap $164.7\pm.7$ μm, in-phase torque $y=.808\pm.0107$ fN m (Appendix A.1, printed p.146). This test uses a bound on all torque templates in a stated apparatus envelope. It cannot recover the lost likelihood. [Source and assumptions in code](torque.py).

**Kernel bound.** In the finite model put $F=\ell K=1-H$. The dilation identity gives
$$H(z)=\mathbb E\exp[-z\sqrt{U/c}/(4V)],$$
where V has unit-rate Gamma shape 2 and U has normalized density $e^{-u}(1.08-.32u+.12u^2)$, independently. This follows by moving the dilation derivatives to the integration density in the [0385 Bessel representation](../LAW-0362/asym.md). For $t=\sqrt{U/c}/(4V)$, $B=E(1/t)=8\sqrt{\pi c}(1.08-.16+.09)$. The inequality $1-e^{-zt}\ge z/(z+1/t)$ and Jensen give $F\ge z/(z+B)$. Dropping the density factor in favor of its maximum 1.08 gives $H\le1.08(8\pi)/z^2$. Split at z=9. Hence $z^2|G-\ell|\le\ell\min(Bz,1.08(8\pi)(1+B/z))<31$. For the completion $z^2|G-1/D_\infty-S/z|\le Q<60$ directly by positivity. Thus the finite signal and the difference of the completed signal from S times Newton are both bounded by a common Fourier calculation.

**Torque bound.** For either remainder with constant C=31 or 60, masses bounded in total variation by $M_A,M_P$ after subtracting rotation-symmetric material, lever arm at most $R_P$, and rigid rotation,
$$ |\tau_n|\le C\,q/L^2,\qquad q=\frac{2G_N M_AM_PR_P}{\pi\sqrt{n(n-1)}}.$$
In dimensionless momentum u, the kernel $4\pi G_N/L$ times the three-dimensional Fourier integral gains one factor $u R_P/L$ from torque. The remainder is bounded by $C/u^4$. The nth angular harmonic of a rotating source gives $J_n(au)$ with a its projected radius in units L. Integration over momentum azimuth against the detector phase and tangent vector gives orders $n-1,n,n+1$ with summed absolute coefficients at most one by Cauchy–Schwarz. The radial bound is
$$\int_0^\infty |J_n(au)J_m(bu)|\,du/u\le1/(2\sqrt{nm}).$$
For nonzero projected radii use $\int J_n^2(u)\,du/u=1/(2n)$ on the positive axis by integrating the derivative of $J_{n-1}^2+J_n^2$ and induction. Zero arguments vanish here. An Abel regulator permits the Fourier differentiation before this integrable majorant. The solid angle and real harmonic doubling give $4/\pi$ before the radial bound.

**Apparatus assumptions.** Use n=120, $M_P\le.90$ g, $M_A\le1.62$ g, $R_P\le28$ mm, and $6.67\le 10^{11}G_N\le6.675$ in SI. Lee Tables 4.2 and 4.3 give removed masses .22402+.65749 g and .40955+1.19856 g and outer radii about 27.01 mm. Use the grams from Table 4.2, which agree with foil geometry. The later fit table's mass unit label conflicts with them. Other asymmetries must be negligible or within the residual budget below. The harmonic coefficient is bounded by $q=1.45172\,10^{-5}$ fN m·m² using the upper settings.

The completed case also needs a lower Newton harmonic. Use ideal coaxial, uniform 120-wedge patterns, angular widths at most 1.5 degrees (Table 4.5), annuli containing [13.02,22.98] mm inside [12.99,23.01] mm. Allow depths up to 100 and 56 μm and front gap up to 185 μm, accounting for the approximately 14 μm offset in Table 11.3. Use effective slot masses at least .9 times .657 and 1.198 g. The 10% allowance exceeds the effect of filling at most half of either annulus with epoxy of density 1.2 g/cm³. A centered 18-fold pattern contributes no 120th harmonic.

For radii r and r′ and vertical spacing z, let $\cosh\eta=1+((r-r')^2+z^2)/(2rr')$. By expanding the two inverse square-root factors in the Newton distance, its nth complex coefficient is
$$ c_n=(rr')^{-1/2}\sum_{k\ge0}d_kd_{k+n}e^{-(n+2k+1/2)\eta},\quad d_k={2k\choose k}/4^k .$$
The real torque is $2nG_N M_1M_2$ times the mean coefficient and two angular sinc factors each ≥2/π. Restrict both radial orders to strips where the smaller radius lies in one of twelve 830 μm cells starting at a inside [13020,22980], and their difference is in a 10 μm cell with upper endpoint h≤1000. Retain smaller radii up to 22980−h. For uniform depth and radial area weighting, $\mathbb E\eta\le\sqrt{h^2+(185+78)^2+(100^2+56^2)/12}/a$. Jensen bounds the exponential below. After multiplication by the two radial densities and $1/\sqrt{rr'}$, the integrand prefactor in both orders is at least $8a/(23010^2-12990^2)^2$ in these units. Keep k=0 through 100. The resulting lower coefficient .13404/m gives an ideal harmonic ≥.5544 fN m. Assume actual Newton projection ≥90% of ideal, rounded down to .49 fN m. This allowance is **not** a measured confidence band for misalignment.

**Conditional inference.** Let the gain range from .90 to 1.10, with unmodeled true torque at most .05 fN m. Lee used gravitational calibration (Table 8.1 reports γ=1.012±.0047), which a modified force can itself perturb. This larger gain envelope is an independent sensitivity assumption motivated by the mechanical calibration discussion in §8.2. Assume centered Gaussian quadrature noise with covariance operator at most the reported σ². Only a rotated error is tabulated. For any phase projection, take $b=\sqrt{2\log(95/.05)}=3.886$ so a Rayleigh tail and union bound cover selection among 95 readings at the 95% level under these assumptions. No independence between runs is needed.

The predicted finite in-phase reading is at most $1.10(31q/L^2+.05)$. The completed one is at least $.90(2.699\cdot.49-60q/L^2-.05)$. Compare to $y-b\sigma$ and $y+b\sigma$ respectively. [Interval results](torque.log) give the quoted 26.38 and 51.50 **millimeter** ceilings. For a fixed-phase Gaussian sensitivity likelihood, let d be the distance from y to the permitted half-line. The maximum relative to an unrestricted one-run fit is bounded by $\exp[-d^2/(2\sigma^2)]$. At 30 mm this is below $7.5\,10^{-79}$ for the finite response; at 60 mm below $8.3\,10^{-28}$ for the completed one. At 20 mm both upper likelihood envelopes are one. These are one-sided bounds on a likelihood under explicit assumptions, never a refit of 285 torque components.

Relax gain to ±20%, residual to .10 fN m, projection to 80%. Ceilings weaken to 28.91 and 184.51 mm. With no projection floor the completed ceiling disappears. The finite ceiling also needs an absolute gain bound. Both tests are insensitive at the nominated micrometer scale. A useful experimental release would include calibrated torque vectors for unit Yukawas versus separation and geometry, their common nuisance derivatives and calibration response, residuals with covariance, and both quadratures. Then integrate templates over ρ **before** the joint fit.
