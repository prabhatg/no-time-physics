# Can a measured swerve fix the spacing?

[Review #761](https://github.com/prabhatg/no-time-physics/pull/761) · [pre-search expectations](milestoneplan.md) · [calculation](diffusion.py) · [output](diffusion.log)

**No unique spacing follows.** Even a fixed prescription for selecting a successor can leave the spacing and memory time degenerate. An exploratory cross-check finds that the cosmological best-fit example below would exceed the differential acceleration noise of LISA Pathfinder by roughly twelve orders in amplitude **if transferred intact to two independent macroscopic bodies**. The assumption about composites dominates that comparison. The passive order forces no such transfer.

## What has been observed?

|Channel|Primary evidence and status|
|---|---|
|Massive relics|[Kaloper & Mattingly](https://arxiv.org/abs/astro-ph/0607485) estimate $k_ν ≲ 10^{-61}$ GeV³ for relic neutrinos above about 0.01 eV using heating and hot matter constraints. This is an order estimate in natural units. Across masses compare rates only after specifying how momentum diffusion depends on mass.|
|Massive dark matter|[Albertini, Nasiri & Panella](https://arxiv.org/html/2409.02188v2), Table 2 and Eqs. 75–79, use $Γ=3κ/m^2$ and a compensating dark energy sector with heat flux. With Planck CMB and lensing, SDSS clustering and Pantheon+ they find a best fit $Γ=0.157×10^{-4}$ km s⁻¹ Mpc⁻¹. Adding a DES prior on $S_8$ gives $1.44×10^{-4}$. In those same units of $10^{-4}$ the corresponding means and quoted errors are $1.29^{+0.24}_{-1.29}$ and $2.00^{+0.84}_{-1.18}$. Flat nonnegative prior up to 1 km s⁻¹ Mpc⁻¹. The reported 1.2–1.7σ preference with the extra prior is weak. No 95% upper limit is inferred here. [Late-time fits with variable matter exchange](https://arxiv.org/abs/2608.15950) use different dynamics and likelihoods.|
|Photons|[Philpott, Dowker & Sorkin](https://arxiv.org/pdf/0810.5591), Eqs. 43–44 and Fig. 4, give $k_1 < 3×10^{-44}$ W with drift zero and $-10^{-43}< k_2 <10^{-43}$ W with diffusion zero. Direction is preserved. This is a 50 ppm FIRAS RMS spectral distortion test after refitting temperature, with a static propagation approximation. In their matter-dominated example the effective time falls to 3/5, relaxing the bounds. The two separate cuts do not form a joint 95% region.|
|Stochastic gravitational waves|[Mentasti & Nasiri](https://doi.org/10.1103/wkyz-8yy5) ([preprint](https://arxiv.org/pdf/2505.24620)) estimate potential sensitivity around $10^{-56}$ W to graviton transport using future LISA observations of a structured primordial spectrum. This requires a suitable background and spectral model. No measured graviton limit is credited. A coherent merger, a photon spectrum and a stochastic graviton population need separate transfer laws.|

Contrary to the initial emphasis on high energies, accumulated heating, structure growth and low-frequency spectral distortions are especially informative in these models. The entries constrain different operators. The null coefficients carry energy per time, while $Γ$ is an inverse time. Neither converts to an event density by units alone.

## Independent check of the disjoint shell in [0336](../LAW-0336/README.md)

This construction, its error bracket and the laboratory transfer below are analytical checks beyond the pre-search plan. Assume a flat 3+1 metric, proper times in seconds, spatial coordinates divided by $c$, Poisson intensity $d^{-4}$ with $d=ℓ/c$, an initial massive velocity and a memory time $σ$. Select the event in the future shell $aσ≤τ≤σ$, $a=1/2$, minimizing rapidity $χ$ relative to the incoming velocity. Adopt its unit displacement as the next velocity. The reverse timelike triangle places each subsequent search outside earlier shells almost surely. Conditional on the revealed shells the remaining Poisson process is fresh. Successive kicks therefore have the same independent law in their respective rest frames. This argument needs the lower cutoff. It also uses access to an entire future shell and an embedding.

The volume element $τ^3 dτ\sinh^2χ\,dχ\,dΩ$ factorizes. The angular law is isotropic and the mean proper step is $Mσ$ with $M=4(1-a^5)/[5(1-a^4)]$. Integrating a rapidity cap gives the void probability

$$
P(χ>x)=\exp[-λ(\sinh 2x-2x)],\qquad λ=π(1-a^4)R^4/4,\qquad R=σ/d .
$$

Hence $U=λ(\sinh 2χ-2χ)$ is a unit exponential. Write $b=2\sinh(χ/2)$ and $w=(3U/(4λ))^{1/3}=c_0 R^{-4/3}U^{1/3}$. A direct change of variables gives

$$
b^3 ≤ w^3=3\int_0^b r^2\sqrt{1+r^2/4}\,dr ≤ b^3(1+3b^2/40).
$$

Concavity gives $w^2(1-w^2/20)≤b^2≤w^2$. Match the mean fractional energy gain per mean proper step, $Γ_{step}=E[b^2]/(2Mσ)$, to the cold small-kick heating rate. With $G$ the Euler gamma function,

$$
Γ_0(1-D R^{-8/3}) ≤ Γ_{step} ≤ Γ_0,\qquad Γ_0=C R^{-8/3}/σ,
$$

$$
C=c_0^2 G(5/3)/(2M)=0.5527620…,\qquad
D=c_0^2 G(7/3)/(20G(5/3))=0.0667603… .
$$

The bound concerns a single-step expectation. Matching a diffusion generator, transporting it through cosmic history and providing a conserved energy reservoir are additional physical assumptions. A possible discriminator at **one resolved step** is $E[b^4]/E[b^2]^2→G(7/3)/G(5/3)^2=1.4610$ versus $5/3$ for an isotropic three-dimensional Gaussian at a fixed duration. Many unresolved kicks suppress the difference. A metric model using this same shell reproduces it exactly.

## Conditional inversion

Set $L=ℓ/ℓ_P$, $F=σ/t_P$, $g=Γ t_P$. At leading order $F=(C L^{8/3}/g)^{3/11}$. Compare the extrapolation $g≈6 L^4/F^5$ from [Philpott’s 1+1 numerical study](https://arxiv.org/pdf/0911.5595) as used in the dark matter discussion above. Dimension and search rule matter.

|Input rate|Rate in s⁻¹|Shell F at L=1|Extrapolated F at L=1|
|---|---:|---:|---:|
|Baseline best|5.0880 × 10⁻²⁵|2.2684 × 10¹⁸|4.6557 × 10¹³|
|Best including DES prior|4.6667 × 10⁻²⁴|1.2394 × 10¹⁸|2.9888 × 10¹³|

The second row corresponds to $σ=6.6822×10^{-26}$ s in the shell model. Changing $L$ to 0.01 or $10^8$ reproduces that leading rate at $F=4.3519×10^{16}$ or $8.1547×10^{23}$. Fixing $F=10^{13}$ by hand instead gives $L≈9.93×10^{-8}$. An externally justified memory time is necessary. One adjustable memory scalar costs two in the stated comparison rule when fitted on the same likelihood. A separate transfer function per species costs more.

Run `python diffusion.py`. The 256-bit Arb tests use [CODATA 2022](https://physics.nist.gov/cuu/pdf/all.pdf) $t_P=5.391247(60)×10^{-44}$ s, exact au and the conventional parsec. The displayed ball radii enclose arithmetic at fixed inputs. The code varies the Planck time separately. At $L=1$ the exact step rate decreases continuously with $F$ since each coupled exponential draw gives a smaller kick and a longer wait. Evaluating its bounds at the leading inverse times $1±10^{-39}$ brackets the exact solution for these central inputs. The small numerical error implies no comparable observational precision. SciPy quadrature is a separate floating-point check.

## A low-frequency consistency test

[Armano et al.](https://doi.org/10.1103/PhysRevLett.120.061101) measured a differential acceleration amplitude of $1.74±0.05$ fm s⁻²/√Hz in the February 2017 minimum-noise band of 2–4 mHz. The dominant process is attributed to residual gas. Use the [one-sided PSD convention](https://arxiv.org/pdf/2405.05207), Appendix B. Suppose each body independently inherits white acceleration noise with $d\operatorname{Var}(v_i)/dt=2Γ_{eff} c^2/3$ along a measured axis, with unit response and no cancellation. The one-sided spectrum doubles this variance rate and differencing doubles it again.

$$
\sqrt{S_{Δa}}=\sqrt{8Γ_{eff}c^2/3}.
$$

The best fit with DES would then give $1.058×10^{-3}$ m s⁻²/√Hz for full transfer. Assign the entire $1.84×10^{-15}$ m s⁻²/√Hz budget to diffusion, taking the central measurement plus two quoted errors as a screen. This gives $Γ_{eff}≤1.413×10^{-47}$ s⁻¹, about $3.03×10^{-24}$ of the benchmark. There is no new 95% inference. Holding the shell memory at its DES value for $L=1$ would give a leading conditional ceiling $L≈1.51×10^{-9}$ for full transfer, incompatible with that joint benchmark.

Independent equal-weight constituent kicks can dilute the rate by an effective number of at least $3.304×10^{23}$. Common motion can cancel in the difference. Dark-sector-specific kicks need never reach ordinary matter. The calculation tests universality, composition and correlations together. A fundamental metric remains allowed throughout. Durations and lengths here use the supplied metric, memory time and density calibration. Counts determine random records conditional on those inputs.
