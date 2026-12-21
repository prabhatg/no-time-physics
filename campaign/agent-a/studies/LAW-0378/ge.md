# Which heating laws would also have produced underground X-rays?

[Extension](extension.md) · [Independent conversion](ge.py) · [Intervals](ge.log)

**Both registered white collapse benchmarks survive the older germanium comparison after conversion to the same DP convention. Both fail the newer XENONnT constraints.** The independent kicks survive the conditional germanium estimates below. They require their own detector model. No laboratory result here measures a cosmological energy source.

## Measured constraints and conventions

[Majorana Demonstrator, updated preprint, Eqs. 2, 5–7](https://arxiv.org/pdf/2202.01343) and [2023 erratum](https://doi.org/10.1103/PhysRevLett.130.239902) report 37.5 kg yr enriched Ge, 19–100 keV. The fitted inverse-energy spectrum has coefficient $R_{\rm Ge}<(0.0368\pm0.0011)$ per kg day at 95% CL, with the stated systematic on the limit. For an integrated count rate multiply by $\ln(100/19)$. Their mass-proportional CSL limit on $\lambda/r_C^2$ is $.494\pm.015$ in inverse seconds per square metre under coherent nuclear emission plus 30 quasi-free electrons. Keeping just the electrons gives $17.4\pm.5$. These are interpretations of the same spectrum.

The corrected Ge DP bound $R_{\rm M}>(2.54\pm.03)\times10^{-10}$ m uses a rate coefficient **8π times** the Diósi convention at the same Gaussian width. [Piscicchia et al., Eq. 7](https://wigner.hu/~diosi/prints/2024prl132_250203.pdf#page=4) explain the factor. See also [Curceanu et al., §§4.1–4.3](https://arxiv.org/abs/2610.35608). Retaining Majorana's nuclear-only DP template, the corresponding lower width here is $R_{\rm M}/(8\pi)^{1/3}=(8.67\pm.10)\times10^{-11}$ m. Directly applying the printed Ge width to the Diósi heating law reverses the benchmark decision.

[XENONnT, PRL 2026](https://doi.org/10.1103/2jm3-4976) and [supplement](https://arxiv.org/pdf/2506.05507#page=8) use 1.16 tonne yr in liquid xenon over 1–140 keV, with atomic structure and detector response. No significant excess was seen. The reported local significances are 0.3σ and 0.2σ for the CSL and DP templates. The former template applies at 100 nm. The DP spectral shape depends on R.

|Published white model|90% CL|95% CL|Registered point at 95%|
|---|---:|---:|---|
|Mass-proportional CSL rate at 100 nm|<3.0 × 10⁻¹⁷ /s|<3.7 × 10⁻¹⁷ /s|10⁻¹⁶ /s is 2.70 times the ceiling|
|Diósi DP Gaussian width|>4.9 × 10⁻¹⁰ m|>4.5 × 10⁻¹⁰ m|10⁻¹⁰ m is below the floor|

The implied free heating ceilings at 95% are $1.1031\times10^{-17}$ and $1.0895\times10^{-17}$ W/kg respectively, for the mass and constants in [the code](ge.py). For DP the benchmark heating ratio is 91.125. This is a ratio of inverse cubes, **not** a fit statistic or an exact xenon count ratio. The measurements have not been combined or refitted.

## Derivation and limits of the translation

Let b denote the variance growth rate of one Cartesian velocity component for an unbound mass. With isotropic increments the kinetic power per mass is $3b/2$. For a nucleon of mass m hit at rate ν by independent Gaussian impulses, $b=\nu\hbar^2/(2m^2 r_C^2)$. This equals the mass-proportional CSL single-nucleon value at ν=λ. The two models differ on distinct nucleons. In the Diósi convention, Gaussian smearing of the potential at width R gives
$$
3b=G\hbar\int \frac{d^3k}{(2\pi)^3}4\pi e^{-k^2 R^2}
= \frac{G\hbar}{2\sqrt\pi R^3}.
$$

For a freely accelerating charge e in the nonrelativistic radiation approximation, Larmor power is $e^2\langle a^2\rangle/(6\pi\epsilon_0c^3)$. For a flat two-sided acceleration spectral density b per component, $d\langle a^2\rangle/d\omega=3b/\pi$ at positive angular frequency. Divide power by photon energy and use $E=\hbar\omega$. With B the effective intensity per atom in single-charge units and N atoms per kg,
$$
\frac{d\Gamma}{dE}=\frac{N B e^2 b}{2\pi^2\epsilon_0 c^3\hbar E}.
$$
Inserting CSL reproduces the free-charge coefficient in Majorana. The rounded enriched molar mass .0757 kg/mol gives .03677 per kg day at its quoted limit, a normalization check. With DP the prefactor per unit B and atom becomes $G e^2/(12\pi^{5/2}\epsilon_0 c^3 R^3)$. Arb encloses arithmetic at fixed nominal inputs, including a common nucleon mass approximated by the proton mass and [CODATA values](https://physics.nist.gov/cuu/Constants/). Radii of these enclosures are independent of experimental errors.

**Coherence test.** A common acceleration gives a sum of charge amplitudes before squaring. In the direction-averaged scalar approximation cross terms contain $\mathrm{sinc}(E d_{ij}/\hbar c)$ times the spatial acceleration correlation and signed charges. At 100 keV, $k(5\,\mathrm{fm})=.00253$ so a common nuclear acceleration radiates nearly coherently. At 19 keV, $k(.1\,\mathrm{nm})=9.63$ but inner shells are smaller. At low energy electron–proton cancellation matters. In the perfectly common limit a neutral atom has zero electric dipole radiation even with positive kinetic heating. The modern xenon analysis uses radii, electron pairs and cancellations, not the Ge constant B. Its supplement reports about 7% and 2% limit sensitivity to an orbital separation parameter for CSL and DP. Do not rescale the xenon limit by a constant factor for independent kicks.

**Two independent-kick recasts.** Hold the Ge $1/E$ shape fixed and assume no electron drive. For independently accelerated free protons the cross covariances vanish even when the photon cannot resolve the nuclear size. With $Z=32$, $B=Z$. Neutrons contribute heating but no direct electric charge term. Alternatively, constrain the nucleus to move rigidly. The A independent impulse streams contribute to the center momentum variance. Dividing by $(A m)^2$ gives $b_{\rm cm}=b/A$, so $B=Z^2/A$ including neutron recoil. This changes the visible center heating as well. For a pure A=76 example the two conditional limits follow from
$$
\frac{\nu}{r_C^2} < (.494\pm.015)\frac{1054}{B}\quad {\rm s}^{-1}{\rm m}^{-2}.
$$
At 100 nm these give $(1.627\pm.049)\times10^{-13}$ /s for independent free protons and $(3.864\pm.117)\times10^{-13}$ /s for rigid recoil. These are illustrative translations of the 95% template coefficient. Neither claims the collaboration measured a new nuclear response, and neither brackets all physical responses. A kick law defined **only** on free nucleons has no Ge prediction until extended to bound matter. A microscopic calculation must supply binding, nuclear excitations, recoil and atomic screening. It must enforce a conserved electromagnetic current, include transverse photon emission and account for energy and momentum supplied by the noise source. No relativistic completion, weak or strong vertex, gauge-invariant prescription for kicking identical bound particles independently, or dark-sector radiation follows from specifying a variance alone.

**Frequency counterexample.** A single free kick at 100 nm injects only $3.11\times10^{-9}$ eV on average. A rare keV photon requires an energy reservoir beyond this mean. Instantaneous noise idealizes that reservoir as broadband. A causal pulse $e^{-t/\tau}/\tau$ for positive t has unit integral and the same late impulse but reduces intensity by $1/(1+\omega^2\tau^2)$. At τ=1 fs this factor is $1.20\times10^{-9}$ at 19 keV. Static heating of free matter can therefore agree while X-ray tests disagree. A UV cutoff is indispensable for total radiated power. Changing temporal color also requires a fresh bound for any bound oscillator. No underground ceiling transfers to an arbitrary positive heating law or to an uncharged species by itself.

For historical comparison, [Donadi et al., Eqs. 6 and 44](https://arxiv.org/pdf/2111.13490) quote a lower cutoff of 0.54 × 10⁻¹⁰ m with posterior probability .95 in their own underground analysis. This is a separate earlier data set and normalization. We retain that number as published, with no second likelihood factor or transfer of its prior to Majorana or xenon.
