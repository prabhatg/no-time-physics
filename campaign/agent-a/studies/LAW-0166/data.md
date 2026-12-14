# A fixed history against distance and polarization records

**CONDITIONAL inputs.** Keep [LAW-0165](../LAW-0165/cosmos.md) exactly. Flat dust .3, radiation .00009 and rolling θ with $f=\bar M_P$, $B/\rho_{c0}=.7$, $gf=-1/(274\pi)$, initially at π/2 at rest at z=1099. The constant density is determined by flatness today. This is a separately specified effective model. No DESI or rotation fit. The [forecast](protocol.md) was committed after the published targets and prior history were known.

**VERIFIED within this history.** With $\delta=\pi/2-\theta$, $p=\dot\delta/H_0$ and primes in $n=\ln(1+z)$,
$$
D'=p^2,\qquad p'=3p-2.1\cos\delta/E,\qquad
w=-1+p^2/(3D),\qquad
w'=2pp'/(3D)-p^4/(3D^2).
$$
[history.py](history.py) extends the unchanged monotone enclosure in [roll.py](roll.py). Seven intersections on each of three meshes bound the solution, using integer outward rounding and alternating Taylor bounds. See the [original existence proof](../LAW-0165/cosmos.md) and [intervals](history.log). The tangent of $w_0+w_a(1-a)$ at a=1 gives $w_0\simeq-0.85788$, $w_a=w'(0)\simeq-0.25631$. The z=1 secant gives −0.22298. These are inequivalent summaries. Positive D forces $w\ge-1$ throughout.

**CONDITIONAL DESI comparison.** This matches the signs in [DR2](https://arxiv.org/abs/2503.14738), while failing to reproduce the crossing of the preferred evolving histories in combined fits. A secure crossing under the same assumptions would reject this field as the sole moving component. In the [six-bin audit](survey/README.md) the summed squared contrasts are 5.165–5.189 versus 6.209–6.224 for matched Λ. Every projected model separation is below 0.504 standard deviations. The score retains within-bin covariance, discards absolute calibration and omits inter-bin covariance. Neither a likelihood preference nor a measurement of D′ follows. An [explicit deformation](survey/ident.py) preserves all twelve compressed distances but changes D′ at z=.82.

**VERIFIED thin-screen arithmetic.** The total prediction is [0.00950252°, 0.00950468°]. Compare each reported estimate separately using (prediction minus reported center)/quoted error.

| Published calibration | Frozen | Zero | Opposite sign |
|---|---:|---:|---:|
| [Minami and Komatsu](https://arxiv.org/abs/2011.11254), 0.35 ± 0.14° | −2.432 | −2.500 | −2.568 |
| [Lonappan, Keating and Arnold](https://arxiv.org/abs/2612.13768), 0.05 ± 0.12° | −0.337 | −0.417 | −0.496 |

**CONDITIONAL interpretation.** The larger target is missed at two nominal errors and the smaller is consistent with both trial and zero. Shared Planck data and different angle calibrations preclude combining these as independent detections. The latter study reports 2.6σ tension between channel calibrations. Thin screens neglect visibility kernels. Use the same masks, foreground alternatives, plasma term, polarization orientation convention and correlated calibration covariance. No raw-map analysis was performed.

## Required precision at low redshift

![Angular slope and precision requirements](precision.svg)

**VERIFIED first-order error propagation.** In degrees per unit n the slope is $45p/(137\pi^2 E)$. Compare $(E_i\beta_i')^2 D'_j/[(E_j\beta_j')^2 D'_i]$ with one. With equal independent fractional errors per epoch, $\sigma_{\ln R}^2=8s_\beta^2+8s_E^2+2s_{D'}^2$. A 10% ratio needs 3.536% on each angular slope for known expansion, 2.291% for 1% E and 5% D′. Use the full signed gradient covariance for common data. A shared angle offset cancels. Relative calibration between emission windows remains essential.

| z | slope | 10% on slope | 10% ratio, ideal | 10% ratio, expansion errors | $(E^2)'/D'$ |
|---:|---:|---:|---:|---:|---:|
| 0 | .018180 | .001818 | .000643 | .000417 | 4.02 |
| .5 | .009503 | .000950 | .000336 | .000218 | 21.7 |
| 1 | .005090 | .000509 | .000180 | .000117 | 96.6 |
| 2 | .001770 | .000177 | .0000626 | .0000405 | 963 |

**VERIFIED limitation.** With exact matter subtraction, a 5% D′ error at z=2 already requires roughly $5.2\times10^{-5}$ fractional precision on $(E^2)'$. Uncertain densities add further error. For Δn=.1 the independent endpoint noise allowance for the ideal ratio is .1 times the slope error divided by √2. The one-sided finite difference biases the inferred slope by roughly −6.4% today and −12.8% at z=2. [Interval check](history.log) uses adjacent nodes around the exponential shifts. Centering brackets the bias within 0.7% at the three nonzero redshifts. At z=0 use an integrated prediction or extrapolate with an explicit curvature model.

## A distance test requiring no local derivatives

**VERIFIED exploratory inequality.** Let $X=H_0 D_M/c$ in the flat geometry and $\lambda=D'/(E\beta')^2$, using consistent angular units. Then $\Delta D=\lambda\int E^2\beta'^2dn$. Cauchy–Schwarz and increasing E give
$$
\lambda(\Delta\beta)^2\le\Delta D\int dn/E^2
\le\Delta D\,\frac{X_j-X_i}{(1+z_i)E_i}\quad (z_j>z_i).
$$
For the frozen trial $\lambda=(137\pi^2/45)^2$ in degrees. The final upper bound divided by the left side lies in [1.385,1.388], [1.306,1.312], [1.498,1.509] for (0,.5), (.5,1), (1,2). These are conditional predictions, not measured ratios. The inequality uses transverse and radial distances with the H₀ and ruler calibration, plus known densities. It can falsify a given coupling even where the local derivative cannot be extracted. Without λ it gives only an upper bound. With resolved angular slopes, compare $\Delta D/\int E^2\beta'^2 dn$ across disjoint windows and remove λ. Include noise bias in squared slopes or cross independent reconstructions. The observed angles alone do not measure time.
