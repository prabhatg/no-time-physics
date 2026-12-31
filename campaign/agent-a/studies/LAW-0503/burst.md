# One gamma-ray burst and an ordered photon update

[Protocol](gate.md) · [Stand-alone calculation](burst.py) · [Results](burst.log)

I received the proposed ordered word and the suggestion to examine GRB 110721A. I evaluated the published observation independently of the sky fit and the wave simulation. The burst strongly disfavors a Planck word along a maximum-splitting direction under a smooth-source model. A single sightline always admits a nodal orientation. The source redshift and energy-dependent polarization are uncertain.

## Observations and assumptions

* [Yonetoku et al., §§2–3, Fig. 3](https://arxiv.org/pdf/1208.5287#page=2) report $84^{+16}_{-28}$% linear polarization at $160° ± 11°$ from IKAROS/GAP. The errors are joint one-sigma contours for degree and angle. The authors reject zero polarization at 3.3σ. They used a simulated detector response weighted over 14 spectral intervals and included instrumental and analysis systematics. The normalized signal is conditional on detected and selected photons.
* [Toma et al., pp. 2–3](https://arxiv.org/pdf/1208.5288#page=2) report a two-sigma lower polarization limit of .35, power-law photon index $-0.94±0.02$ in 70–300 keV, and two subband angles $155° ±15°$ and $161° ±14°$. Broad-band angles are arguments of integrated Stokes vectors. Comparing two central energies would lose wrapping and weighting information.
* The redshift .382 in the early report is insecure. [IPN triangulation](https://gcn.nasa.gov/circulars/12195) and a [radio follow-up](https://gcn.nasa.gov/circulars/12245) challenge that association. Use Toma's **estimated** low endpoint .45 of a luminosity-correlation range .45–3.12 and their index endpoint −.98. These are sensitivity inputs, without a joint confidence guarantee. We also stress .382 and .001. There is no redshift determination here.
* Assume coherent transverse propagation, a fixed comoving triad, local physical Planck pitch, cosmological redshift, and initially constant polarization direction and fraction. Use a power-law count density with a flat band response for the calculation, following the approximate Stokes test of Toma et al. This does not reconstruct the GAP likelihood. Changes in spectral composition, time integration, detector modulation or source angle can affect this comparison.

## Size of the signal

Use $c=\hbar=1$, $M=1.22\times10^{19}$ GeV. For the ordered three-axis spin rotations the scalar half-angle cosine has a product of three half-angle cosines plus or minus the product of the three sines. Expanding it gives the two positive energies $E_\pm=p\pm\xi p^2/M+O(p^3/M^2)$ with $|\xi|=|n_1 n_2 n_3|/2$ in Toma's convention. The sign depends on axis and helicity order. Maximizing the product at equal absolute direction cosines gives $|\xi|=1/(6\sqrt3)$. The exact splitting vanishes on any coordinate plane.

The linear polarization angle advances by half the relative phase. For observed energies a and b in GeV, the absolute angle span is

$$
q=\frac{|\xi|(b^2-a^2)}{MH_0}
\int_0^z\frac{(1+u)du}{\sqrt{.27(1+u)^3+.73}},\qquad H_0=1.51\times10^{-42}\ {\rm GeV}.
$$

This reproduces the normalization of [Toma et al., Eqs. 1–2](https://arxiv.org/pdf/1208.5288#page=3). At .45 the integral is .494107. The angle span is $2.28252\times10^{15}|\xi|$ radians. A node, ordinary vacuum propagation and a symmetric word with no helicity split have zero differential rotation. At maximum splitting the span is **$2.19635\times10^{14}$ rad**. The next-order scale $p/M$ is tiny even compared with the inverse of this span. It is meaningless to resolve the final phase using the reported cosmological precision.

## Depolarization without numerical aliasing

Set $x=(E^2-a^2)/(b^2-a^2)$, $0\le x\le1$. The normalized photon density for index k is

$$
f(x)=\frac{(b^2-a^2)E(x)^{k-1}}{2\int_a^b E^k dE}.
$$

The fraction of intrinsic polarization retained is $V=|\int_0^1 f(x)e^{2iqx}dx|$. For $k<1$ the density decreases, so integration by parts bounds V by $\min(1,f(0)/q)$ for all positive q. This avoids sampling a wildly oscillatory integrand. At the node V=1. At maximum splitting the bounds for k=−.98 are

| Assumed z | Angle span in radians | Visibility ceiling |
|---:|---:|---:|
| .001 | $4.45\times10^{11}$ | $1.33\times10^{-11}$ |
| .382 | $1.85\times10^{14}$ | $3.19\times10^{-14}$ |
| .45 | $2.20\times10^{14}$ | $2.68\times10^{-14}$ |
| 3.12 | $1.50\times10^{15}$ | $3.92\times10^{-15}$ |

Even with unit intrinsic polarization these lie far below .35. At .45, weighting counts by an extra power $E^{\pm1}$ gives ceilings below $5.2\times10^{-14}$. This sensitivity check omits sharp features of the response.

**Limit check.** At .45 and index −.98 the analytic envelope requires $|\xi|<7.37\times10^{-15}$ for visibility above .35. For a tighter numerical test, the script integrates the density in equal x bins with the exact weight of each bin, replacing only the phase by its midpoint value. The absolute error is bounded by $q/N$ for N bins. The initial numerical bracket ending at q=5 did not reach .35. Refining the crossing gives q≈5.0837, or $|\xi|\approx2.23\times10^{-15}$, consistent with Toma's one-significant-digit limit. To check higher lobes, removing the global phase $e^{iq}$ shows V is 1-Lipschitz in q. A .01 grid on [5.17,16.81], adding .005 plus the bin error at every point, gives an upper bound .347. The analytic envelope takes over thereafter. Thus **$|\xi|<2.266\times10^{-15}$** is necessary at those fixed inputs, even allowing higher lobes. This bound is specific to the stated response and source model. It constrains the product of direction cosines for this sightline, with no simultaneous inference on the sky.

## How freely can the source hide the effect?

Let $P(x)$ denote the intrinsic complex normalized linear Stokes signal with $|P|\le1$. At fixed f, the product rule and integration by parts bound the observed degree by $[f(0)/q](1+\mathrm{TV}(P)/2)$, where TV is total variation. Hitting .35 at the maximum and .45 would require variation at least $2.61\times10^{13}$. An unconstrained $P(x)=P_0 e^{-2iqx}$ exactly undoes the effect and cannot be excluded from one integrated observation.

A second bound permits an arbitrary energy-dependent intrinsic fraction. For a fixed source angle, project onto the final polarization direction. The integrand is bounded by the positive part of a cosine of phase $2qx$ plus a constant. Its period mean is $1/\pi$. If intrinsic angles stay within ±δ radians of one direction, $0\le\delta\le\pi/4$, selecting the best angle at each phase raises this mean to $(1+2\delta)/\pi$. The mean-subtracted primitive is bounded by one period $\pi/q$. Integration against decreasing f then adds at most $\pi f(0)/q$ to the mean. At maximum splitting with .45, arbitrary modulation of the fraction at fixed angle can reach at most .31831. An angle radius of at least **2.85°** is necessary even for an adversarial fraction and optimally chosen rapid angle changes to reach .35. The bound is exploratory. Wider angles alone do not ensure compensation.

**Statistical scope.** The published null significance is stronger than the nominal .025 family threshold for a near-zero forecast under the data model. The .35 contour is a separate published sensitivity marker. No raw likelihood, independent source-angle fit or combined significance is claimed. A prospective signed Stokes measurement at a known angle distinguishing .35 from zero with a normal error and a two-sided .025 test would require a standard error at most .0993 for 90% power. That approximation does not apply directly to the positive fitted polarization amplitude. The ordinary and nodal predictions are identical here.
