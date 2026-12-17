# LAW-0171 · Independent interferometer check

**REFUTED** The claim that a link-count variance alone fixes a strain spectrum fails. **CONDITIONAL** Write the proposed [Verlinde–Zurek](https://arxiv.org/abs/1902.08207) generalization as $V_L=\sqrt{b/2}\,\ell/(\pi L)$ for $b$ nats and reduced length $\ell=8.10\times10^{-35}$ m. Two equal arms with this fractional variance and correlation $r$ give differential variance $2(1-r)V_L$, spanning zero to four times the input. The same variance permits disjoint temporal bands. Even Poisson marks giving $\operatorname{Var} K=b\langle K\rangle$ for $K=bN$ supply neither correlation. Counting across a common surface need not give independent arms.

**REFUTED** The tested one-sided flat *differential* prescription $S_h=V_L L/c$ from zero to $c/L$ contributes strain amplitudes $2.47,2.93\times10^{-22}/\sqrt{\rm Hz}$ for one and two nats. Both exceed a conservative $10^{-23}/\sqrt{\rm Hz}$ broadband reference near 100 Hz by over 20. [McCuller et al., Fig. 2](https://arxiv.org/pdf/2105.12052#page=6) shows measured displacement near a few $10^{-20}$ m/√Hz for 4 km LIGO away from lines. This test assumes an independent additive term in calibrated differential length. It does not constrain a common mode by itself.

## Wave propagation as a rival

**CONDITIONAL** Test a [pixellon-inspired](https://arxiv.org/abs/2209.07543) scalar dilation separately from the campaign's tensor modes. In the clock frame take $ds^2=-c^2dt^2+(1+2q)d\mathbf x^2$, with quadratic action proportional to $\int[(\partial_t q)^2-s^2c^2|\nabla q|^2]\,dt\,d^3x$, $s=1/\sqrt3$. This fixes dispersion. A stationary isotropic ensemble with flat temporal input PSD in band is a further state assumption, possible for classical equipartition since the mode density grows as frequency squared and mode variance falls inversely as frequency squared. This preferred-frame scalar has spacelike Fourier support. It cannot be inserted as LAW-0170 Lorentz-invariant timelike stress.

**VERIFIED** For freely falling fixed synchronous coordinates, the null transit integral samples each fractional radius $u$ at times offset by $\pm(1-u)L/c$ from reflection. Divide the time perturbation by $2L/c$, work to first order and set $x=2\pi fL/c$. For orthogonal unit arms $a,b'$, direction $k$, translation $Ld$,

$$
D_n=\int_0^1\cos[x(1-u)]e^{ixu k\cdot n/s}\,du,\quad
R_d=\langle |D_a-D_{b'}|^2\cos(x k\cdot d/s)\rangle_{S^2}.
$$

The imaginary term cancels by parity. Cross strain PSD is $S_q R_d$, with $R=R_0$ the auto response. The linear arm difference is $ixk\cdot(a-b')/(2s)$, giving $R=x^2/2+O(x^4)$. The apparatus colors a white input. Translation leaves $R_d/R\ge1-x^2|d|^2/(2s^2)$ since angular weights are nonnegative.

**VERIFIED** A single fixed sharp UV cutoff cannot turn this spectrum into the proposed exact scaling across lengths. Each arm is the half-sum of phased sinc functions of $x(k\cdot n/s\pm1)/2$. With uniform projection measure $d\mu/2$, each lobe contributes $\pi s/(4x)+o(1/x)$ by the sinc-squared integral. Interference is subleading. Outside any fixed band about its resonance a lobe has squared norm $O(x^{-2})$. Distinct resonance circles meet at most at isolated points because $2s^2<1$. Removing arbitrarily short arcs about them removes arbitrarily little leading squared norm, by uniform azimuth around each axis. Cauchy–Schwarz then bounds all cross terms by $o(1/x)$. Hence $R\sim\pi s/x$. The ideal variance diverges logarithmically. Even for finite fixed $f_c>0$, $L\operatorname{Var}h=S_q c\int_0^{2\pi f_cL/c}R(x)dx/(2\pi)$ increases strictly for positive flat input since analytic $R$ cannot vanish on an interval. A constant coefficient across lengths would require different physics or a changed readout.

## Independent finite-band check

**CONDITIONAL** Use [GQuEST, Eq. 3 and Sec. II](https://arxiv.org/pdf/2404.07524#page=2) at nominal peak $x_*=2\pi(15.6\,\mathrm{MHz})(5\,\mathrm m)/c$. Set $S_q=\alpha\ell/[8\pi^2cR(x_*)]$, $\alpha=1$ only as a literature benchmark. The first numerical crest occurs near 15.545 MHz at 5 m. All rows use the same normalization. Translation is along one arm, with parallel instruments. No optical cavities or instrumental noises are simulated.

| L, f | separation | strain ASD /√Hz | displacement ASD m/√Hz | signed coherence | cross PSD m²/Hz |
|---|---:|---:|---:|---:|---:|
| 4 km, 100 Hz | 0 | 4.819e−25 | 1.928e−21 | 1 | auto only |
| 39 m, 2 MHz | 0.90 m | 5.850e−23 | 2.281e−21 | 0.99918 | 5.201e−42 |
| 5 m, 15.6 MHz | 1.50 m | 5.850e−23 | 2.925e−22 | 0.86664 | 7.414e−44 |

**VERIFIED** Any translation up to 0.90 m at 2 MHz leaves coherence above 0.9978 in this model. At 5 m the four sampled directions yield 0.810–0.923, consistent in scale with the design's 0.88. A local independent noise process can have the same auto spectrum with zero inter-instrument correlation.

**CONDITIONAL** [Holometer's final straight-arm measurement](https://arxiv.org/pdf/1703.08503#page=4) found no significant broadband correlation above 1 MHz. The Planck time serves as a PSD reference. The limit depends on the template and bandwidth. [GQuEST, Sec. II C](https://arxiv.org/pdf/2404.07524#page=3) quotes tentative 3σ template bounds on $\alpha$ of (LIGO, Holometer) ≈ (0.1, 0.6) without infrared suppression and (3, 0.7) with it. The nominal unit template is in tension even though the single LIGO 100 Hz check passes. [A later comparison, Table 1](https://doi.org/10.1038/s41467-025-67313-3) uses different correlation classes and retains 0.6 as the pixellon comparator. [GQuEST, Eq. 19](https://arxiv.org/pdf/2404.07524#page=10) projects sensitivity below 0.6 at 3σ in 60 hours. These are literature comparisons with published conventions. No cross-spectrum likelihood was re-estimated.

**UNRESOLVED** Neither a conversion from nats to $\alpha$ nor a coupling of that scalar to the conserved cosmological action follows. Inferring a noise normalization from GQuEST to predict laboratory heating would spend a second calibration.

**VERIFIED** Run `./replay.sh` with the study requirements. The pre-score protocol hash is local. The first array broadcast failed, then the missing angular axis was inserted without changing the protocol. `instrument.py` uses Z3 and independent sky and radial quadratures. `enclosed.py` evaluates the translated response by replacing the angular exponential with $\mathrm{sinc}(x|d+un-vm|/s)$. It integrates the resulting powers via beta moments with Arb balls. Cosine arguments are below 2 and sinc arguments below 5, so degree-40 truncations have errors at most $2^{42}/42!$ and $5^{42}/43!$. Enclosures cover the nominal rows, excluding uncertainty in physical inputs and the numerical peak search.
