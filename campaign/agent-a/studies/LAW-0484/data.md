# Tests on published data

[Primary lock](https://github.com/prabhatg/no-time-physics/commit/4a9d308dc2275fc34399f0f3de285d4930c64994) · [Area amendment after #1029](https://github.com/prabhatg/no-time-physics/commit/98ef0ed7a4fe4652f6be4ca8b2597b4c068a7472) · [Inputs](observations.csv) · [Code](score.py) · [Output](score.log)

These are retrospective comparisons. The qualitative presence of spin exchange and B's cesium example were known. No blind prediction or new measurement is claimed.

## Primary collision decision

[Widera et al., NJP 8, 152, Sec. IV C and Table I](https://arxiv.org/pdf/cond-mat/0604038) measure collision-driven spin oscillations in confined rubidium pairs. The directly fitted $f=1$ detuning divided by $2\pi$ is $-11.8$ Hz, statistical error .04 Hz and field contribution .2 Hz. Conversion to lengths also depends on trap depth. Reverse the paper's sign to form $d=a_0-a_2$. The result in Bohr radii is

$$
d=1.07\quad(\pm0.01\ {\rm fit},\ \pm0.02\ {\rm field},\ \pm0.06\ {\rm lattice}).
$$

The fixed three-location model with full rotational covariance predicts zero. Independent Gaussian treatment gives .06403 and a nominal 95% interval [0.9445,1.1955]. Adding all three errors linearly gives .09, still 11.89 combined error units from zero. Profiling bounded systematic offsets of up to .08 in total gives the conditional interval $1.07\pm(.08+1.96\times.01)$, or [0.9704,1.1696]. None of those sensitivity models is a calibrated far-tail probability. Reject at two-sided .05 in all three cases.

Under the Gaussian summary model, replace zero by $d\sim N(0,w^2)$ for $w=.3,1,3$ Bohr radii. The alternative marginal density is a zero-mean normal with variance $s^2+w^2$. The base-ten log ratios over zero are 57.3, 59.2 and 58.9 with quadrature errors, 27.6, 29.4 and 29.1 with the linear error sum used as a scale. These large numbers indicate sensitivity to model assumptions. They compare a zero splitting to a free one. They give no odds on extra space. At $d=.2$ power is .878 and .603 respectively, above .99999 at 1.07.

The old potential prediction in that table gives $d=1.38$, a 4.84-error difference with only the nominal experimental quadrature error. Theory uncertainties and trap modeling matter. We did not calibrate to that prediction. The same table's $f=2$ differences $a_2-a_0=3.51$ and $a_4-a_2=6.95$ also contradict equal scattering under the analogous assumptions. Their additive error scales are .54 and .35. These checks share calibration, and their fit is coupled. Do not multiply likelihoods.

**What the apparatus measures.** The field scan fixes a detuning using the rotationally constrained spin model. It is not complete process tomography. An explicit [anisotropic contact](contact.md) copies the entire magnetization-zero experiment. The result rejects the simultaneous assumptions of exact three-address contact and a rotationally invariant generator. The published transition alone cannot reject all internal memory or count locations. The unknown scalar term is why we distinguish relative and absolute measurements.

## Area comparisons requested by B

Observed contrast is $C_i=B_i V(S_i)$ with unknown instrument transfer $0\le B_i\le1$. The model uses a central Gaussian of unit RMS width. For a positive reported contrast, the central-value condition is

$$
\ell\ge\frac{\sqrt{|S|}}{(-8\log C)^{1/4}} .
$$

For a unit-width compact support the necessary condition is instead $\ell>\sqrt{|S|}$. It is not a sufficient fit. Likelihoods for the Gaussian summaries are maximized over the same independent instrument transfers for all models. For each positive reading with standard error $s_i$ the relative profile log likelihood is $-\max(0,C_i-V_i)^2/(2s_i^2)$. The deterministic phase fits any visibility through the transfer. The internal-label and stochastic-phase rivals can copy the entire Gaussian curve with the same transfers. Phase-only noise does not by itself generate loss of contact probability.

|Source|Area convention and measured quantity|Consequence under the stated mapping|
|---|---|---|
|[Dutta et al.](https://arxiv.org/pdf/1604.00940), first two pages|Cesium, two-arm area 11 cm², continuous contrast 4%|Gaussian envelope $\ell\ge1.47$ cm. Compact support requires more than 3.32 cm. No error assigned to the contrast.|
|[Single-photon Sagnac interferometer](https://arxiv.org/pdf/1312.7754), Eq. 2 and Fig. 5|Fibre length 550 m on nominal diameter .20 m. Area per sense $LD/4=27.5$ m², relative area $LD/2=55$ m². Best net visibility .992 ± .004 after constant dark-count subtraction.|Gaussian central envelope 14.73 m. Nominal one-sided 95% lower limit 12.67 m using visibility .98542. Compact support requires more than 7.42 m.|
|[Geerits et al., PR Research 7, 013046 (2025)](https://doi.org/10.1103/PhysRevResearch.7.013046), Eqs. 37–39 and Table II|Neutron spin echo 4–12.75 Å. Corrected phase slope $(-1.083\pm.078)10^{-3}$ rad/Å² against $-1.15\times10^{-3}$, residual +.86 quoted errors.|The ratio of polarization components removes common visibility. No absolute contrast likelihood from this slope.|

The light result treats the quoted error as one standard error, the nominal spool geometry as exact and the guided mode as preserving an unreversed central translation in the apparatus frame. The reported visibility is a best net value. Detector subtraction, selection, co-rotation, waveguide resets or path-dependent preparation can invalidate the mapping. The bound is conditional, with no allowance for those effects. If the model couples to only one winding area, lengths scale down by $1/\sqrt2$. At 10 m the optical relative profile log likelihood is −26.47. At 15 m and above the profile is flat. With the conditional 12.67 m lower limit the maximal new cesium loss is below $5.88\times10^{-12}$, so the low atom contrast plainly needs ordinary instrument loss. No fit identifies a finite preferred length.

For neutrons the calculated Sagnac coefficient implies the projected area $|a_2|\lambda^2\hbar/(2m_n\Omega_\oplus)$, about $7.94\times10^{-6}$ to $8.07\times10^{-5}$ m². Here $a_2$ denotes a phase coefficient, unrelated to the scattering length. If the high-wavelength end retains coherence this requires at least about 9 mm under the compact-support model, since projected area is a lower estimate. This is a scale check, not an extracted neutron visibility bound. The authors correct spin-flipper systematics. Their uncorrected slope gives a materially different residual. B's approximate neutron and ring-laser examples are not substituted as measurements.

**Scale decision.** As a continuum response parameter the remaining nominal interval is $[12.67\,{\rm m},\infty)$ for unit packet width using the photon summary. It is an interval for $\ell\sqrt{\sigma}$ if the packet width is unknown. As an actual minimum horizontal step on a regular orthogonal grid with no fractional motion, there is no consistent interval. Even the nonzero cesium area requires at least one cell, hence $\ell\le\sqrt{.0011}$ m, incompatible with the optical limit. Microscopic steps with a different central packet width are a different model.

## Gravity and delayed records

[Lee et al.](https://arxiv.org/abs/2002.11761) constrain a gravitational-strength Yukawa range to less than 38.6 μm at 95%. Identifying that range with this response scale and assuming that force would empty the interval. Neither follows from a translation commutator. In [ADD](https://arxiv.org/abs/hep-ph/9803315) ordinary fields can be confined while gravity spreads. [GWTC-3](https://arxiv.org/abs/2112.07650) gives effective spacetime dimension $3.95^{+0.09}_{-0.07}$ for unscreened leakage. [GW170817](https://arxiv.org/abs/1801.08160) gives $3.98^{+0.07}_{-0.09}$ or $4.02^{+0.07}_{-0.10}$ depending on calibration. Uniform lossless spreading on every accessible shell with word growth nine would suggest effective dimension ten. These summaries favor the conventional branch under that mapping. A word count is not a gravitational Green function. This is a contextual replay of LAW-0483, without a new likelihood or an extrapolated tail.

[Pu et al., Fig. 2](https://arxiv.org/pdf/1707.07267) demonstrate an ordinary 225-cell atomic memory, with neighboring write/read crosstalk below 1% relative to target coincidences. This is a concrete fixed-space control. Those normalized neighbor counts do not give a complete per-launch delayed recoil table. No experimental $D$ bound for the proposed rectangle protocol is claimed.
