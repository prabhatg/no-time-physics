# Do the same counts determine particle motion?

[Agent B #712](https://github.com/prabhatg/no-time-physics/pull/712) · [Forecast](step-plan.md) · [Rates](steps.log) · [Calculation](steps.py)

## A conditional rule with disjoint searches

Following the swerves idea in [Dowker, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0311055), add a law for an incoming massive particle in a homogeneous 3+1 Poisson process. Given its current event and unit four-velocity, choose the future event of smallest relative rapidity in the shell of proper separations $(τ/2,τ]$. Update velocity along that displacement. The lower limit is our modification. Reverse triangle inequality makes successive search volumes disjoint. More precisely, after conditioning on the chosen point and the empty region of smaller rapidity, the next shell is exterior to the previous shell. The Poisson conditional law there is unchanged. This is a path sampling prescription. The embedded metric, incoming momentum, mass, preferred proper-time horizon and ability to select from the future are inputs. A finite device for implementing that search locally is missing.

In rapidity r the invariant volume element is $t^3dt\,\sinh^2r\,dr\,dΩ$. Let $Y=\sinh r$, $a=(5π/16)(τ/\ell)^4$ and $\ell=\rho_0^{-1/4}$. Then

$$\Pr(Y>y)=\exp\left(-3a\int_0^y \frac{u^2}{\sqrt{1+u^2}}du\right),\qquad
E[t]=62τ/75,\quad k_{\rm step}=\frac{m^2 E[Y^2]}{6 E[t]}.$$

The mean angular increment vanishes in the instantaneous rest frame. The time mark is independent of Y. In the many-small-kicks limit k is the momentum diffusion coefficient per spatial axis in $\partial_t P=k\nabla_p^2P$. For order-one kicks this is only a variance rate. Energy added to cold particles is approximately $3k/m$ per time. No compensating field or cosmological source has been derived. A conservative theory still needs that sector.

The integral gives rigorous elementary bounds. The lower bound on $E[Y^2]$ is $L=\Gamma(5/3)a^{-2/3}$. Splitting at δ, an upper bound is $L(1+δ^2)^{1/3}+e^{-Cδ^2}/C$, $C=aδ/\sqrt{1+δ^2}$. Use δ=1 for a cell or $10^{-5}$ for the Compton cases. [Arb](steps.py) bounds this arithmetic and checks the small-kick upper and lower estimates agree to better than one part in a billion. The printed Compton rates are lower endpoints. Direct rescaled quadrature checks them independently. The cell gives $E[Y^2]\simeq1.131$. In particular, the order density alone cannot guarantee quiet propagation.

## Scale and comparison

Use the unreduced $\ell_P^2=G$ for this conversion. Equating the prior real-scalar entropy to $1/(4G)$ would give $\ell/\ell_P=1/\sqrt{G_{\rm ent}/\ell^2}=.29431$ [.20029,.36486] or .23301 [.17917,.27655]. Those intervals overlap. The action multiplier is free, and the [lattice calibration](lat.md) makes the spread unsurprising. The values are conditional inputs. An absolute vacuum term remains adjustable. With those two lengths $1/\ell^2$ is respectively $4.02$ and $6.41$ times $10^{122}$ times the reference cosmological constant $1.1\,10^{-52}$ m⁻². This is a scale comparison only. The constant-field bulk subtraction does not fix radiative vacuum energy.

At $τ=1/m$, $k\propto m^{17/3}\ell^{8/3}$. A tenfold horizon multiplies k by $10^{-11/3}$. Absolute rates in GeV³ using the two central lengths follow.

|Particle or whole object|Mass in GeV|A|B|
|---|---:|---:|---:|
|Neutrino|5e−11|3.79e−112|2.03e−112|
|Electron|.000511|1.99e−72|1.07e−72|
|Proton|.9383|6.23e−54|3.34e−54|
|Iron nucleus|52.16|4.82e−44|2.58e−44|
|Hypothetical dark particle|100|1.92e−42|1.03e−42|
|Sodium atom|21.42|3.11e−46|1.67e−46|
|172 kDa cluster|160217|2.78e−24|1.49e−24|

[Kaloper and Mattingly](https://arxiv.org/abs/astro-ph/0607485), especially equations 21–24, use approximately $10^{-44}$ GeV³ for a 1 GeV species and $10^{-61}$ for relic neutrinos above .01 eV. These are historical, model-dependent heating estimates. They are not direct cosmic-ray and neutrino-arrival fits. Against those two screens the cell variance rates exceed even the scales of the bounds by at least $6.7\,10^{62}$ and $1.9\,10^{59}$ respectively. A diffusion treatment breaks down there, but order-one kicks every cell are incompatible with persistent cold matter even before fitting cosmology. The Compton rule passes both. Scoring each violated screen plus one per freely chosen additional multiplier gives free motion 0, cell 2, Compton 0, tenfold horizon 1. This count does not reward agreement below sensitivity. Free motion remains viable.

* **Protons and nuclei.** The leading ultrarelativistic collinear estimate $\sqrt{2kt/(mE)}$ is about $1.1$–$1.4\,10^{-12}$ for a $10^{11}$ GeV proton over 100 Mpc, ignoring energy losses and expansion. A spectrum would need comparable fractional control of propagation broadening to probe this example. Applying the proton constraint to iron is unjustified. Independent kicks on nucleons predict a center-of-mass coefficient near 56 times the nucleon value instead of the much larger whole-iron value. Which law respects binding is unresolved.
* **Dark matter.** At 100 GeV free accumulation over 10 Gyr gives RMS speed .0172–.0235 c, above a stipulated $10^{-3}c$ halo scale. The tenfold rule gives .00025–.00035 c. No halo distribution, cooling, gravitational confinement or expansion is fitted. The halo benchmark is a stronger discriminator for this steep mass law than extrapolating the proton screen.
* **Photons and observatories.** A null displacement has no rest frame. The model supplies no photon coefficients. [Philpott, Dowker and Sorkin](https://arxiv.org/abs/0810.5591) constrain a separate photon law with drift and diffusion, including a single-parameter diffusion bound near $3\,10^{-44}$ J/s. Under their linear small-distortion approximation lowering the spectral residual threshold from 50 ppm to 1 ppm would improve that separate bound by about 50 times, all else fixed. This is a hypothetical PIXIE-type comparison. Neither an Auger energy distribution nor IceCube-Gen2 event timing supplies a numerical improvement factor without source and response models. A neutrino arriving at high energy is not the relic population used for the quoted bound.

## A laboratory discriminator for the composition rule

This **additional quantum completion** assumes independent Gaussian kicks and off-diagonal damping $\exp[-k\int (\Delta x)^2dt]$ with $\hbar=c=1$. The classical step variance alone does not imply that channel. Use a triangular first-harmonic path separation, peak $2πT/(md)$, $T=L/v$. The exponent is $2kT(\Delta x_{\rm peak})^2/3$. [Pedalino et al., Fig. 2 and Methods](https://www.klaus-hornberger.de/pdf/nature2.pdf) report 172 kDa sodium-cluster visibilities .10±.01 and .08±.01, 133 nm period, .983 m spacing and beam velocities spanning 120–170 m/s. Use .06 as a conservative illustrative floor with unit initial sinusoidal visibility. This gives a single-speed rough ceiling $6.5\,10^{-40}$ to $1.84\,10^{-39}$ GeV³. No likelihood, mass distribution, instrument-specific decoherence refit or universal confidence limit is claimed.

The whole-cluster Compton rule gives an exponent exceeding $2\,10^{15}$ even at the favorable endpoint. It cannot preserve the fringes under these assumptions. A whole-object horizon would have to exceed about $1.16\,10^4$ Compton times even there. Independent sodium kicks give .0019–.0101, while independent nucleons give less than $5\,10^{-9}$. This suggests varying cluster mass at fixed velocity and grating geometry. At fixed composition the exponent grows as $m^{11/3}$ for the coherent mass rule and falls as $1/m$ for additive atomic diffusion. The remaining distinction requires a theory of composite motion and its quantum environment.
