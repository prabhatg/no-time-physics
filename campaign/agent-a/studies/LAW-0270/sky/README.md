# Reheating can succeed too late

**In all nine transport examples, even ideal redistribution at the recorded endpoint fails the inherited expansion budget if it also satisfies the early radiation bound.** This is a conditional model test. A local tilt near .965 can still occur. The expansion tolerance is a requirement of the inherited calibration and is not a cosmological confidence interval.

[Initial test](design.md) · [Endpoint extension](release.md) · [Arb](limit.log) · [Sudden-decay scores](score.log) · [Transport scores](released.log). Run bash replay.sh with the sibling transport directory present. The source spectrum is a verified copy from [LAW-0269](../../LAW-0269/cosmology/README.md). All results use the same initial launch, with no inflationary refit.

## Expansion floor

Set a=1 at total density .5G⁴. At the chosen release slice let D=2a⁴ρ/G⁴, shift=ln D/4. V denotes the fraction in a visible thermal gas of energy and entropy counts g and gₛ, g₀=106.75. Assume g₀≤gₛ≤g≤207.25, gₛ/g≥3/4. The latter follows from nonnegative pressure in equilibrium at negligible chemical potentials. The effective visible entropy count gₑ is gₛ for immediate release. If one fully equilibrated real axion remains coupled to visible matter until g₀≤d≤gₛ, gₑ=(gₛ+1)d/(d+1). Hold subsequent visible entropy fixed. Take all escaping energy to be relativistic through nucleosynthesis. No new late matter, stiff phase or entropy injection is included.

Relative to a single neutrino species the extra radiation from free quanta of energy fraction h is

    ΔN = (43/7)(10.75/gₑ)^(4/3) (g/10.75) h/V.

Since gₑ≤gₛ+1, this coefficient on h/V exceeds K=(43/7)(10.75/207.25)^(1/3)[g₀/(g₀+1)]^(4/3). For a coupled real axion the contribution is (4/7)(10.75/d)^(4/3) with h/V=1/g, also above K times h/V. Therefore ΔN≤.226 requires V≥.90918. The small residual radial energy is ignored or reassigned at release. Under the [parent mapping](../../LAW-0269/cosmology/README.md),

    s = s_pre + shift + (ln V)/4 − ln(g/g₀)/4 + ln(gₑ/g₀)/3.

The last two terms sum to at least −ln(4/3)/4−ln(1+1/g₀)/3, by gₛ≥g₀, g/gₛ≤4/3 and gₑ≥gₛ/(1+1/g₀). All nine [numerical shifts](../transport/summary.log) exceed .4164. Thus **s>.31757** even at s_pre=0, above the inherited .1874414 ceiling. The ordinary dust prelude from unit density costs another ln 2/12. [Arb](limit.py) encloses these constants, not the numerical evolution. A redshift law that changes before this endpoint could evade the argument.

Independently, leave fraction f≤.60133 as free angular radiation and the rest as dust up to H=Γ. For q=Γ/H₀≤.01274 one has D=f+(1−f)a=2q²a⁴. Consequently a≥[(1−f)/(2q²)]^(1/3)>10.70, D>4.87 and s>.29697 with zero prelude. With dust to half, a necessary condition for rescue by changing the sudden lifetime alone is q>.04314. The proof assumes the initial share is the one tested. A pressure distribution in motion, continuous conversion, a different inflationary calibration or a surviving massive relic requires a new test.

## Conditional release projections

[released.py](released.py) holds the transport endpoint fixed and releases both axion populations there. It assigns the hard component an effective Bose temperature ratio (g hard/V)^(1/4), and uses the provided energy-weighted inverse momentum for the soft yield

    Y_soft = 3g T soft ⟨1/p⟩_energy / (4gₛV).

Multiply total yield by .003771204 eV × 2891.2/10536.7 to obtain a rest-density proxy Ωₐh². The table excludes any coherent misalignment component. The spline uses ℓ=s−.0874414, N*=33.0203971−s, n_s=1+∂ℓ ln P and running ∂ℓ² ln P. Local running has inherited numerical uncertainty up to about .00019. Use s_pre=ln 2/12 here.

| Input | ΔN early | Ωₐh² | Ω_Lh² with extra expansion | s | N* | n_s | Running |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bare | .1224 | .000174 | .12050 | .5114 | 32.509 | .96417 | −.00529 |
| Shifted | .5054 | .01280 | .12725 | .4738 | 32.547 | .96435 | −.00476 |
| Inert | 22.684 | .11568 | .32876 | −.0622 | 33.083 | .96528 | −.00027 |
| Hot proxy | .02049 | .00000220 | .11863 | .5228 | 32.498 | .96410 | −.00546 |
| Blocked | .6504 | .01295 | .12971 | .4771 | 32.544 | .96434 | −.00480 |

The stable-doublet column repeats [the constant-g thermal freeze-out](../transport/cascade.py) with 2×10⁻⁹ GeV⁻² divided by √(1+R), R=(soft+hard)g(86.25/gₛ)^(4/3)/(86.25V), to represent extra radiation in H at g=86.25. Without R all give .11825. These are conditional stress tests of thermal stability. Neither absolute stability nor freedom from direct-detection constraints follows. The soft harmonic-mean momenta reach p=mₐ at redshifts around 300 and 4698 in bare and shifted histories. A single recombination ΔN cannot be deduced from the early value. The [inherited fully equilibrated](../../LAW-0269/cosmology/README.md) .0218 signal would correspond to only .31 standard deviation at a Simons Observatory .07 benchmark and .73 at the historical CMB-S4 .03 design sensitivity.

## Likelihood and limits of identification

Use the same [Planck summaries](https://arxiv.org/abs/1807.06209) as the parent, with independent Gaussian factors .9641±.0044 for tilt and −.0045±.0067 for running. Optionally add ln(10¹⁰ A_s)=3.047±.015. Integrate Ω_c h²=.120±.0012 over additional adiabatic matter uniform on [0,.24], with equal weights for an additional 0 or .001508×.120 coherent relic. Use a Gaussian width .113 about zero as an early-radiation penalty motivated by the [one-sided .226 benchmark](https://arxiv.org/abs/2207.13133). The real likelihoods are correlated, and the early test and cosmological CDM fit are proxies when free streaming matters. No hard expansion cut is included in these scores.

With equal odds, marginalizing equally over base, refined and later spectra, the bare/shifted ratio is 5087 with no stable L, almost entirely due to extrapolating the radiation tail. Giving each hypothesis 5% probability of the other's transport law reduces this to 18.93. With the fixed stable L assumption the sharp-label ratio reaches log₁₀ 21.29, or 59.90 with extra expansion, both collapsing to 19 under the same ambiguity. The hot/base ratio at fixed base input with no stable L is 1.76. These numbers do not identify a regulator or validate a closure. The theoretical opacity uncertainty is much larger than the numerical quadrature error.

[score.py](score.py) also tests instantaneous release. At q=.00636668 and angular branching .885873, the free control gives ΔN≈21.21 even granting immediate visible disposal of L and all nonaxion products. This optimistic entropy assignment requires secondary processes, since the [width audit](../width/README.md) rules out simple collisionless storage. Draw q log-uniform within a factor two, independent equal endpoint weights on branching ±.02 and the two #576 shares, and let exp(−τ) of all angular energy escape. The rest pays for a visible bath and one thermal axion if τ>0. Treat the old shell as redshifted and the new shell as emitted at m/2. Weighting τ log-uniform over [3,100] versus [.1,4] gives 12.71, or 15.8 fixing g=106.75 with immediate release. Varying packet momentum by two barely moves this ratio. The free τ=0 likelihood lies thousands of log units away, outside meaningful tail calibration. The priors describe alternative outcomes, not microscopic rates. The opacity needed to enter the low-radiation branch remains an output to derive.

## Magnetic transfer

Assign zero or 10⁻⁸ of release energy to magnetic fields with equal weight in the sudden test. For transport, stress 10⁻⁸ at the endpoint, neglecting order 10⁻⁸ feedback. This is a sensitivity choice above the short [seed](../seed/README.md) estimates. Flux freezing gives B=3.24 μG √[(mag/V)(g/2)(3.90909/gₑ)^(4/3)]. Take inverse comoving k of a p=m/2 quantum as ℓ_B today. For a test spectrum proportional to k² exp(−k²ℓ_B²), Gaussian smoothing at R multiplies B by [1+(R/ℓ_B)²]^(−5/4). Bare gives B≈2.60×10⁻¹⁰ G but B₁Mpc≈1.19×10⁻⁷² G. The [Planck nonhelical benchmark](https://arxiv.org/abs/1502.01594) of 4.4 nG at 95% supplies an illustrative Gaussian width of 2.2 nG, not a likelihood for this particular spectrum. It has negligible leverage even if the sudden test assigns all field amplitude to the Mpc scale. The [H.E.S.S. and LAT conditional lower bound](https://arxiv.org/abs/2306.05132) 7.1×10⁻¹⁶ G assumes 1 Mpc coherence and a specified blazar history. It cannot be imposed directly on microscopic modes or attributed uniquely to primordial sources. Thermal readings, comoving lengths and durations all use supplied scales. A record-equivalent metric remains possible.
