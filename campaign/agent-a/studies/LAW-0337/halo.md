# When do independent kicks destroy structure?

[Agent B #714](https://github.com/prabhatg/no-time-physics/pull/714) · [Forecast](halo-plan.md) · [Lab and halo log](halo.log) · [Second forecast](halo-growth-plan.md) · [Growth log](halo_growth.log)

The strongest tension in the elementary Compton model comes before a halo forms. At the masses that just meet the mean halo heating budget for .001c, a linear gravitational calculation leaves **17.6% of matched cold power** at $10h/{\rm Mpc}$ and $z=5$. This is a prediction inside a specified transport model. Observational exclusion would require a fit.

## Assumptions and laboratory checks

Use [LAW-0336](../LAW-0336/motion.md)'s leading small-step diffusion
$k=Cm^{17/3}\ell^{8/3}$, $C=\Gamma(5/3)(16/(5π))^{2/3}/(6·62/75)$. Each Cartesian momentum variance grows by $2k$ per natural time. Set $\ell^{-1}=1.22089·10^{19}\sqrt g$ GeV with $g=11.545,18.419$ for A,B. The clock, lengths, Lorentzian background, independent noise, masses, proper-time horizon and entropy calibration all enter from outside. A fundamental metric can reproduce these records. Neither time nor distance emergence follows.

For sodium use eleven protons, twelve neutrons and eleven electrons, each independently kicked. For $N$ atoms of mass $M=21.424$ GeV, define $K=\sum_i k_i$ over one atom. Then $K_{body}=NK$, the speed RMS in units of c is $\sqrt{6NKt}/(NM)$, and a nonrelativistic internal heating proxy per atom is $3(\sum_i k_i/m_i-K/(NM))$ per natural time, subtracting the translational energy of the body. For a kilogram after one second the speed is $9.90,7.25$ times $10^{-20}$ m/s. Internal injection is $2.20,1.18$ times $10^{-11}$ eV per atom per year, below the stipulated .01 eV and 1 nm/s screens. Without cooling this still adds .220,.118 eV per atom in 10 Gyr. The missing free-to-bound mass is about .177 GeV per atom. The simple kinetic estimate mixes physical mass and free constituents and cannot determine nuclear transition probabilities. The noise requires an energy and momentum source. See the separate [recoil test](bath.md). For a whole kilogram the small-step approximation fails outright. The exact previous shell distribution implies $P(Y≤1)≤(5π/16)(M_{\rm Pl}\sqrt g/M_{body})^4≤7.48·10^{-29}$.

Under Gaussian decoherence, ideal triangular path separation with $T=.983\,{\rm m}/v$, $d=133$ nm and unit initial visibility, the first-harmonic loss exponent is $2NKT(2πT/(NMd))^2/3$. For [the 172 kDa experiment](https://www.klaus-hornberger.de/pdf/nature2.pdf) use $N=7478$. Over 120–170 m/s the additive exponent stays below $4.68·10^{-9}$ and preserves the .06 illustrative fringe floor. At 150 m/s the two exponents are .00001791/N and .00000961/N over 100 to 100000 atoms. For independently kicked whole atoms they are 38.75/N and 20.79/N. The whole-cluster rule grows as $N^{11/3}$ and already fails at 100 atoms. This distinction assumes a common rigid translation of both branches and no additional internal path record. A classical variance alone cannot fix a visibility.

## Elementary dark matter and a collapsing halo

Before formation the stochastic momentum redshifts as $dp=-Hp\,dt+\sqrt{2k}\,dW$ per axis. Start cold at $z=3400$ with the flat expansion in the forecast. At $z_f=1$ set the positional perturbation to zero, retain the velocity, and put its perturbation in a fixed harmonic potential with $ω=10H_f$. Write $T_p=t_0-t_f$, $T_b=\int_{t_i}^{t_f}(a/a_f)^2dt$. The velocity response to a kick is a cosine, the frequency times position response a sine. Thus the effective kinetic and total energy times are

$$T_k=T_b\cos^2(ωT_p)+T_p/2+\sin(2ωT_p)/(4ω),\qquad T_E=T_b+T_p.$$

Here $T_b=2.442$, $T_p=7.950$, $T_k=6.209$ Gyr. The RMS speed in units of c is $\sqrt{6kT_k/(m^2\hbar)}$ with seconds as inputs. Replace $T_k$ by $T_E$ for the energy-equivalent speed. The mass at mean injected specific energy $v^2/2$ is $[(v/c)^2\hbar/(6C\ell^{8/3}T_E)]^{3/11}$.

|Speed screen|Free 10 Gyr A/B, GeV|Form at z=1 A/B, GeV|A and B sensitivity to g, GeV|
|---|---:|---:|---|
|30 km/s|5.088 / 6.030|5.035 / 5.967|4.31–6.66 and 5.27–7.22|
|.001c|17.858 / 21.164|17.671 / 20.943|15.11–23.38 and 18.49–25.35|
|550 km/s|24.864 / 29.468|24.605 / 29.160|21.05–32.55 and 25.74–35.30|

This recovers B's approximate 18–29 GeV range and passes the 20% forecast. No collapse gives 21.36 / 25.32 GeV at .001c, forgetting all prior kicks at formation gives 19.01 / 22.53. Earlier formation at $z_f=10$ gives 16.45 / 19.49. Arb at 144 bits encloses the integrals and inversions for the specified constants and leading coefficient, cross-checked with SciPy quadrature. Arithmetic intervals in the log exclude input and model error. The halo is stipulated, static after collapse and unbounded. No potential evolution, evaporation, virial distribution, dissipation or survival likelihood enters. As a post-score check, unabsorbed perturbation energy is a nonnegative submartingale with positive Itô drift. Doob's inequality bounds the probability of ever crossing the energy screen after formation by the final mean divided by the screen. A sufficient .05 criterion multiplies each mass by $.05^{3/11}$, giving 7.81 / 9.25 GeV for .001c. Actual escape requires a different calculation.

## Linear gravitational challenge

Use $y=H_0t$, comoving positions in $c/H_0$, $w=a v_{pec}/c$, $D=k/(m^2\hbar H_0)$ and $q=6.74\,{\rm Mpc}^{-1}c/H_0$. Free evolution obeys $dx=w\,dy/a^2$, $dw=a\sqrt{2D}\,dW$. Define
$λ(s,y)=\int_s^y du/a(u)^2$, $J(s)=\int_i^s a^2du$ and

$$B(s,y)=J(s)λ(s,y)^2+\int_s^y a(u)^2λ(u,y)^2du.$$

The two parts are the transported variance of the homogeneous momentum at the source and the subsequent independent noise, both divided by $2D$. The Gaussian Fourier factor is $F(s,y)=\exp[-q^2 D B(s,y)]$. Without forces, power relative to cold is $F(i,y)^2$. At the respective .001c ceilings this gives .13236 at $z=5$, one-axis comoving RMS .211 Mpc.

For the second forecast let all matter gravitate as the same species and add $-\nabla Φ\,dy$ to $dw$, with $\nabla^2 Φ=3Ω_mδ/(2a)$. A force impulse gives displacement $-λ\nabla Φ\,dy$, whose negative divergence contributes the density source multiplied by the homogeneous Gaussian factor. Linear superposition with initial $δ=dδ/d\ln a=1$ as a normalization gives

$$δ(y)=[1+a_i^2(H_i/H_0)λ(i,y)]F(i,y)+\int_i^y \frac{3Ω_m}{2a(s)}λ(s,y)F(s,y)δ(s)\,ds.$$

The cold integral solution at 1024 log intervals gives 419.472 versus 419.479 from the dust growth ODE. The 512 and 1024 power ratios differ by under .000008 absolute across the tests. Extremely suppressed 100 GeV tails lack relative precision. At 5 and 10 GeV the retained power fractions are respectively .9830 and .8048 for A, .9909 and .8900 for B. Self-gravity raises .13236 to .17645 at the corresponding halo ceilings. Retaining .9 of cold power requires **8.21 / 9.73 GeV or below** in this calculation. This sensitivity target is arbitrary. Radiation only affects expansion. Initial radiation-era transfer, baryons, perturbed noise sources and nonlinear structure are absent.

[LZ, 4.2 tonne-years](https://arxiv.org/abs/2410.17036) probes WIMPs from 9 GeV and quotes a strongest 90% spin-independent nucleon limit of $2.2·10^{-48}$ cm² at 40 GeV. No xenon interaction cross section follows here, and altered halo velocities may change event rates. [High-redshift Lyman-α forest](https://arxiv.org/abs/2309.04533) and [strong lensing plus Milky Way satellites](https://arxiv.org/abs/2101.07810) give respective 95% thermal relic lower bounds of 5.7 and 9.7 keV. These concern different transfer functions. Continuous heating strengthens with mass in this proposal. Applying thermal mass bounds directly would even get the direction wrong. Testing it requires flux and subhalo predictions for its redshift-dependent growth.

Replay with python-flint, NumPy and SciPy.

```sh
python -B halo.py > halo.log
python -B halo_growth.py > halo_growth.log
```

## Independent physical review and species dependence

A second calculation [kinetic.py](kinetic.py) uses the same expansion and linear equation, with a velocity Fourier moment hierarchy in place of the displacement integral. Factor out the homogeneous Gaussian and expand the residual in $z=p a^2 E$, with p the conjugate momentum coordinate scaled by the spatial wave number, $E=H/H_0$, $h=a^4E^2$ and $d=q^2D$. With prime denoting log-scale differentiation and $J'=a^4/\sqrt h$, the coefficients obey

$$c'_j=(j+1)c_{j+1}-(2dJ/h)c_{j-1}-jh'c_j/(2h)+\delta_{j1}3\Omega_m a c_0/(2h).$$

Start $c_0=c_1=1$ and the rest zero, truncating beyond 12,20,32,48 terms. [Results](kinetic.log) give .17645617 at the two respective ceilings and .8047802 or .8899633 at 10 GeV, within .000003 of the fine integral. This corroborates the solver. The value at the ceilings is **one** prediction because substitution gives $d=q^2(v/c)^2/(6H_0T_E)$ at either ceiling. For a horizon $\eta/m$ the whole transport model depends on $m/(\eta g^{4/11})$. Ten times the mass with ten times the horizon has the same transfer. A mass determination requires separate evidence for that horizon.

If each of N copies induces the same area coefficient, $g$ becomes $Ng$, the inverse spacing in Planck units becomes $3.398\sqrt N$ or $4.292\sqrt N$, and every tabulated mass threshold grows as $N^{4/11}$. The .001c A through 550 km/s B energy screens after formation become 94.3–155.6 GeV at N=100 and 100.8–166.3 GeV at N=120. The corresponding 90% linear power screens are 43.8–51.9 and 46.8–55.5 GeV. Do not identify this N with the two-dimensional graph field count.

There is an explicit risk in counting polarizations. In a four-dimensional covariant proper-time example, measure the Einstein heat-kernel coefficient in units of a minimal real scalar. The signed curvature terms of [Solodukhin §§3.1–3.4](https://arxiv.org/pdf/1502.03758) give $1-6\xi$ for a real scalar, $-4(1-6/4)=2$ for a Dirac field and $4-6-2=-4$ for a gauge-fixed Maxwell field including ghosts. For the vector the two propagating modes alone would give +2. The surface contribution is essential. [Donnelly and Wall](https://arxiv.org/abs/1506.05792) relate the contact term to the electric flux edge modes in their regulated entropy calculation. These are scheme-specific coefficients of a curvature divergence. They do not measure entropy on the causal orders. Even one vector with two Dirac fields cancels in this example. An absolute area calibration for these fields on the same order regulator, with physical boundary algebra and any bare Einstein term specified, remains open.
