# Which distance-duality measurements actually test branching?

[Decision](gate.md) · [Independent calculator and source values](duality.py) · [All scores](duality.log)

I received the frozen rule and B's summary measurements. I checked the sources and derived this diagnostic without using the lead's supernova analysis. The numerical color exercise is exploratory. **The microwave and angular tests tie the gated model with transparency.** They strongly disfavor related ungated models. The optical shape test is essential.

## Follow the frequency along the ray

Let $w$ be an emitted wavelength in nm, $z$ the emission redshift and $x$ a redshift along the path. The local wavelength is $w(1+z)/(1+x)$. With $w_o=w(1+z)$, the exposure is

$$
X=\max\left(0,\ln\frac{\min(1+z,7,w_o/91.2)}{\max(1,w_o/820.8)}\right).
$$

For rest-frame B and V at 440 and 550 nm the gain saturates at $z=.86545$ and $.49236$, respectively. For sources within the active epoch, the distance factor $\eta=\exp(-X/2)$ falls to .73216 in B and .81858 in V. In J and H it stays one. At .45 both central optical wavelengths give .83045. A finite filter, color law, dust correction and K-correction each matter. At .45, emitted light above 566.07 nm crosses the edge even though the central 550 nm ray does not.

Observed microwave photons sample no active band. Even 3000 GHz radiation has wavelength at least 14,276 nm at all $z\le6$. Extrapolating today's microwave wavelength to recombination without switching off the late interaction would test another model. This calculation excludes secondary processes that transfer reservoir work into microwave radiation, change ionization, or alter the geometry.

## Separate angular, thermal and brightness constraints

[Tiwari et al., version 2, Eqs. 11–18 and Fig. 2](https://arxiv.org/abs/2607.08654) ([journal](https://doi.org/10.1103/2nwh-4rmv)) write $\eta=d_L/[(1+z)^2 d_A]=\alpha\beta$. The first factor tests ray reciprocity and the second photon number. Their example $\eta\simeq.92$ concerns an 8–10% shift from an inverse-ladder reference near 67 to about 73 with fixed sound horizon and supernova calibrations. The campaign's ratio $72.30/69.52$ instead requires a **relative** flow-to-calibration $\eta$ of .96155 under an ideal optical ladder. These are distinct comparisons.

* BAO plus cosmic chronometers give $\bar\alpha=.990\pm.008$, tightest near $z\sim1$. This assumes changes enter transverse distances, with radial BAO unaffected and a $147\pm.3$ Mpc ruler for the chronometer supplement. The frozen model preserves null rays and gives $\alpha=1$, a −1.25 SE residual for data minus model. A pure geometric .92 gives +8.75 SE and log likelihood −37.5 relative to unity. A modified spectrum can still bias chronometer ages and survey selection. For instance the edge traverses the observed 4000 Å break around $z=1.052$. Using the quoted geometric reconstruction requires that the age indicators survive this change.
* The quoted FIRAS $|\alpha(z_{\rm LSS})-1|\lesssim5\times10^{-5}$ assumes photon conservation and a geometric grey distortion. Our angular shift is zero. Do not use that bound as a Gaussian likelihood for an optical gain. More directly, the [NASA FIRAS monopole table](https://lambda.gsfc.nasa.gov/data/cobe/firas/monopole_spec/firas_monopole_spec_v1.txt) has intensities 381.493 and 49.223 MJy/sr at 4.99 and 14.97 inverse cm. Replaying the [0512 color test](../LAW-0512/sky.md), solve the intensity ratio $27/(1+w+w^2)$ for $w=\exp(h\nu/kT)$, then the common multiplier. It gives 1.000014. The gated model predicts one. Removing the wavelength window while retaining the time switch would give seven for a pure number multiplier of an initially thermal sky. Even a deliberately loose .01 multiplier SE would reject it overwhelmingly. This is a stress check using a foreground-corrected, blackbody-referenced product and large-error proxy, with no new detection or literal tail significance.
* Thermal SZ constrains $T=T_0(1+z)^{1-\epsilon}$ with $\epsilon=-.0106\pm.0124$. Under adiabatic achromatic transfer $\beta=(1+z)^{-3\epsilon/2}$ gives $\beta(1)=1.011\pm.013$ and $\beta(2)=1.017\pm.020$. They encode **one measurement**. Gating gives the standard microwave values, residuals about .85 SE. An adiabatic achromatic rival forced to have $\beta=(1+z)^{-1/2}$ requires $\epsilon=1/3$, grossly incompatible. That rival changes the thermal distribution. The ungated number multiplier at fixed frequency above instead gives a grey distortion and need not obey this temperature law.

## An optical contrast independent of the magnitude intercept

[Zhang et al., Table 3](https://arxiv.org/pdf/2506.17926#page=15) report $\eta=1+\eta_1z$, $\eta_1=.0227^{+.0272}_{-.0265}$ with Gaussian process regression (GPR) and Planck ruler prior. Their power-law exponent is $.0473^{+.0508}_{-.0530}$. A pure unbroken exponent −.5 misses by about 10.3 nominal SE using the larger uncertainty. The gated curve saturates, so neither a linear extrapolation nor this power-law likelihood applies to it.

Instead use [Zhang et al., Eqs. 5.1–5.2 and Table 4](https://arxiv.org/pdf/2506.17926#page=16). For positive or negative effective opacity $\tau=2\ln\eta=-X$, each differential contrast is independent of a constant absolute magnitude and of a common BAO ruler normalization. The table below gives ideal monochromatic B and a sensitivity test with fitted magnitude approximated by $m_B-3(B-V)$, hence effective $\tau=-X_B+3(X_B-X_V)$. The illustrative coefficient is fixed for this stress. It is not a reconstruction of the actual light-curve fitter.

| Redshift pair | GPR observed | Alternative free-knots (FKM) | B prediction | B residual in GPR SE | Color stress |
|---|---:|---:|---:|---:|---:|
| .295–.510 | −.034 ± .057 | +.024 ± .068 | −.15360 | 2.10 | −.11835 |
| .510–.706 | +.036 ± .050 | +.029 ± .077 | −.12204 | 3.16 | +.24408 |
| .706–.934 | −.050 ± .064 | −.105 ± .130 | −.08935 | .61 | +.17871 |
| .934–1.321 | +.026 ± .066 | +.149 ± .129 | 0 | .39 | 0 |
| 1.321–1.484 | −.001 ± .066 | −.152 ± .097 | 0 | −.02 | 0 |
| 1.484–2.330 | +.240 ± .231 | +.159 ± .314 | 0 | 1.04 | 0 |

The first two monochromatic contrasts have GPR log likelihoods versus transparency of −2.02 and −4.74. At two-sided .025/64, their design powers against transparency are .197 and .134. The second contrast changes sign under the color stress because V saturates first. Its nominal GPR residual becomes −4.16 SE, versus −2.79 with FKM. This illustrates the danger of treating standardized supernova magnitudes as raw photons through a narrow filter. Neither reconstruction supplies an exact full-pipeline test of this chromatic kernel. No late-time color stress is credited as a detection or rejection. GPR and FKM are alternative reconstructions of the same data. Neighboring intervals share endpoints. Never sum these diagnostics or pool them with the direct Pantheon+ calculation.

[Li et al., Table II](https://arxiv.org/pdf/2507.13811#page=5) find the DESI plus Pantheon+ linear coefficient $.060^{+.120}_{-.210}$ when fitting the absolute magnitude freely, $-.098\pm.052$ for the $-19.230\pm.040$ mag prior, and $-.035\pm.056$ for the $-19.396\pm.016$ mag prior. With a shorter 138.3 Mpc ruler the first fixed-prior result changes to $-.037\pm.052$ in Table III. The apparent offset depends on calibration. A count-induced slope and an evolving intrinsic absolute magnitude can be exactly degenerate in one band.

**Scoring.** Each row in the log is a marginal Gaussian diagnostic for reported x, error s, prediction p and null q. It lists $(x-p)/s$, log likelihood against the saturated mean, log likelihood against q, two-sided power $\Phi(|p-q|/s-c)+\Phi(-|p-q|/s-c)$ at $c=3.54634$, and the SE sufficient for 90% power. Identical means give log ratio zero, power equal to test size and no finite precision that distinguishes them. There is no direct propagation-only likelihood beyond the stated transfer assumptions. These checks cannot exclude arbitrary chromatic mechanisms.
