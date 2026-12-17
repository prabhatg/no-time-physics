# Reopening the share and matter assignment

[Mode checks](site.py) · [Couplings, torque and evidence](shares/README.md) · [Radiation histories](cosmo/README.md) · [Field placement](gauge/README.md)

**The fitted share is optional once the inherited synthetic targets are released.** [LAW-0230](../LAW-0230/gravity.md) introduced a counterexample with two massless-pole charge readings and nonunique finite responses. [LAW-0231](../LAW-0231/reply.md) constrained p≤.008654906401 under those additional synthetic calibration conditions. That inference was conditional. We retain the pole spectrum as a testable mechanism and do not use those responses as observations. The interchange symmetry fixes equality of the two outer coefficients. It leaves their common share free. The endpoints p=0 and p=1/2 are singular.

## An unscreened force comparison, with one choice of site throughout

Here M is the distant Planck mass. Source, light, reading apparatus and test bodies use the same site. A leaf has kinetic fraction p. The hub has r=1−2p. The [vacuum eigenvectors](site.log) show a zero odd residue for hub matter, an even strength 8p/(3r) and range √r ℏc/m. Leaf strengths are 2/(3p),2r/(3p). Even p approaching 1/2 leaves summed leaf strength at least 4/3.

| Test | Visible leaf | Visible hub |
|---|---|---|
| Both ranges long on solar paths and slow calibration | No p passes the constant-γ comparison | Pass at p≤3/159998 using two quoted errors |
| 6.3 meV, short on solar paths | Torque score passes above p≈.24004 | All sampled p pass |
| 13.4 meV | Pass above p≈.008812 | All sampled p pass |
| 20 meV | Pass above p≈.000459 | All sampled p pass |
| A=B=0, corresponding cosmological test | At p=.1 a large curvature reading survives the sampled signs. At .25 it fails G at the same load. | A different radiation history with H_hub≤m/2 |
| Dilute near-zone cone | Visible angular excess for all p and A | Even mode exceeds visible in at least one direction for A≠1 |
| Cold high load, static unit lapse, regular roots | Strict leading signs incompatible | Same problem in the dual coefficients |

The torque rows use a **numerical fixed-gap score** with Δχ²≤6.17 relative to the reconstructed Newton fit. The [285 measured amplitudes](range/README.md) support nearly parallel templates at the old p. The apparatus reconstruction underestimates single-mode uncertainties and omits some nuisance data. None of these rows is a new confidence limit. A solar long-range result is conditional on unscreened linear response down to the calibration radii. Small observed fifth force alone cannot ensure this regime. At R≫ℏc/m the near-zone vacuum shear expansion is inapplicable.

A useful prospective joint benchmark is A=B=0, p=.1, m=20 meV with leaf matter. The fixed-gap Δχ² is −.0466, the solar light response has only the massless pole over macroscopic paths, and a synthetic radiation event at split .00867774468 and total load 10 gives C_L=1.37209 with positive sampled signs. At 6.3 meV the same p gives Δχ²≈173. At p=.25 that torque score drops to 4.68 but the synthetic G fails. The 20 meV example still lacks an early history, a fully verified cutoff and a dark abundance. Passing local force tests does not select it.

## Why a tiny coupling can leave a cone problem

Keep a weak spherical rest source on one site and normalize load by that site's kinetic fraction. For the [first-order static maps](../LAW-0236/family.md), write K=I+c11ᵀ with c=p/r. The inverse Hessian shear on each link is s_i T diag(−2,1,1)/3. In the linearized radial constraint the time-curvature source appears as the difference between leaf and hub. Thus Ks=(1,0)ᵀ on L or Ks=−(1,1)ᵀ on the hub, with solutions (1−p,−p) and (−r,−r). Equivalently multiply the linear central residual by 1/9 and use ρ=3T before differentiating the integrated mass profile. The vacuum cubic reduction gives

    G_j=K−2(1−A)σ_j T C_s/3+O(T²),
    (C_s)_ik=δ_ik s_i + c(s_i+s_k+δ_ik Σs)/3,   σ=(-2,1,1).

With leaf matter the visible metric also shifts. The lower bound on fastest angular excess is 2(1−p)T/3 at leading order. With hub matter the visible reference equals one. The even and odd generalized eigenvalues of C_s are −r and −r(1+2c/3). The even mode suffices since it couples to the hub for every p>0. Angular excess for A<1 becomes radial excess for A>1. The A=1 cancellation at first order does not establish all-order containment. Cone excess requires a physical detector and causal test, as discussed in [the parent](../LAW-0237/matching.md).

For a dense hub source, reverse the map on each edge. Its coefficients are (1−A,1−2A+B). With separately conserved cold material, bounded leaf curvatures and regular static unit-lapse maps each leading hub curvature variation carries a positive link weight. For reversed coefficients denoted by A′,B′, the background requires B′d²=1. Positive J gives W=1+A′d>0. Kinetic and gradient signs require X′=W/d>0 and −B′d=−1/d>0, impossible together. This uses the same weak ordering and nondegenerate hypotheses. It does not apply to the heavy small-load cases.

## Cold relic and identifiability

At a fixed p a leaf can produce the odd mode through a linear coupling 1/(M√(2p)). Moving all visible matter to a symmetric hub removes this production channel by parity. Pair production and symmetry breaking remain separate possibilities. The [thermal control](site.log) grants prior equilibrium to five bosonic polarizations with no chemical potential and relativistic freeze-out. Take T_odd=u T_γ, u=(3.91/g_s)^(1/3), T_γ today .2348 meV, T_γ at equality .8 eV, and n=5ζ(3)T_odd³/π². Use the [parent cold target](../LAW-0237/condensate/README.md) 9.7125×10⁻¹² eV⁴ and the ratio mn/ρ_target. At 20 meV and g_s=106.75 this is .000595 with a speed proxy .99961 at equality. Even u=1 gives only .0163. A 33.64 eV particle would saturate the first abundance estimate but has speed proxy .0213 at equality. These proxies use momentum 2.701T_odd. They are not a free-streaming calculation. Varying p changes production and possible decoupling epoch. It cannot make the meV equilibrium relic cold within the assumed entropy range. Colder nonthermal spectra, higher masses and entropy injection lie outside this result. Photon decay alone becomes relevant on an age of 4.35×10¹⁷ s at p around 1.77×10⁻³⁰ for 20 meV on a leaf, with other channels and effective-theory validity unverified.

At inherited p, constant-γ Cassini information for a leaf is 2.68×10⁸ in the long-range model and zero in the solar short-range approximation. At 20 meV, [fixed-gap torque information](shares/shares.log) on p falls from 828 to 2.39 after profiling ln m. The four simulated 1% expansion readings give 1.85×10⁶ after profiling the radiation ratio in their own design. These informations belong to distinct regimes or data sets. Adding them blindly is invalid. Calibrated visible histories can identify p on restricted branches. Unknown m, radiation composition, source placement, gain or a free stress history can remove that identification.

The force comparison at 6.3 meV yields a conditional leaf/Einstein evidence ratio 1.26 for a uniform p and 5% gain prior, falling to .369 with a 1% gain prior. The [synthetic hub null](cosmo/README.md) gives .182 versus .996 for two different share priors. A best fit is not a prior. There is no empirical joint odds ratio for all sectors.
