# Can a bath, once prepared, take over the expansion?

**Yes within a conditional kinetic closure.** Starting at half energy with 40% radial, 59% angular and 1% visible, the hybrid thermal example passes 90% visible after .92846 e-fold and ends at 99.25% visible. Suppressing hard thermal rates by 10⁻⁴ leaves only 3.64% visible at the same total density. With zero seed this thermal channel never turns on. Neither the initial angular thermalization nor the visible seed follows from scalar fragmentation.

[B #577](https://github.com/prabhatg/no-time-physics/pull/577) · [Design](design.md) · [Integration](solve.py) · [Results](solve.log) · [Refinement](refine.log) · [Initial resonance](recapture.py) · [Arb](recapture.log). Run `bash replay.sh`. The trajectories are numerical and the two-body reduction analytical. Arb checks the nonthermal initial projection. This uses a copy of the [heavy rate module](../heavy/rate.py).

## Starting state and accounting

Use [the earlier half-energy state](../../LAW-0268/README.md) as a calibration of two moments. Set ρᵢ=.5 G⁴ with G=1555848.307 GeV, M=2.435×10¹⁸ GeV, Hᵢ=√(ρᵢ/3)/M=4.05845×10⁻⁷ GeV. The initial angular share .6 and w=.2581 are approximate. Pay for each visible seed by reducing the angular share. Represent the remaining .4 by an isotropic effective radial cell with momentum P=Pᵢ exp(−n), n=ln(a/aᵢ), energy E=√(m²+P²) and m=9059.32 GeV. Solve Pᵢ²/(3Eᵢ²)=(.2581−.2)/.4 for Pᵢ=7961.20 GeV. This matches pressure before a seed is added. The small visible trace then adjusts the initial pressure. A radial gas at this momentum need not be the spectrum of an oscillon or a coherent wave. We impose dephasing.

Denote the visible, radial and angular **energy fractions** by v,r,a. Put b=m²/E², V=vρ, V=π²gρ(T)T⁴/30 and ξ=4[1−gₛ(T)/gρ(T)] from the ideal gas in [rate.py](rate.py). Sterile here means the original fermion thresholds without charged partners. Hybrid adds D and L scalar partners. The gas uses fixed vacuum masses and no entropy from unseen spectators. Define D=4−ξv−br. Let s transfer from radial to angular and Q from angular to visible, each divided by Hρ. With prime the derivative in y=ln(ρᵢ/ρ),

    D n′=1,   D Hᵢ t′=Hᵢ/H,   H=Hᵢ exp(−y/2),
    D v′= Q+(ξ−ξv−br)v,
    D r′=−s+(b−ξv−br)r,
    D a′= s−Q−(ξv+br)a,       w=(1−ξv−br)/3.

The currents cancel in the sum. The excess over radiation is ∫(ξv+br)dn/4. This assumes no direct inflow from other channels. In particular the [color seed](../ignition/README.md), the doublet width, radial loops and nonperturbative orbital work are not added on top. Visible heat includes a gluon plasma in chemical equilibrium with the entire indicated gas. It does not count gluons alone.

## Two collision integrals in one energy approximation

For σ⇄aa take Γ₀=m³/(32πf²)=.00797626 Hᵢ, f²=.938272 M GeV. A boosted scalar gives isotropic rest-frame emission with daughter energies k uniformly distributed from k₋=(E−P)/2 to k₊=(E+P)/2, the other daughter carrying E−k. The net Bose weight is fσ(1+f₁+f₂)−f₁f₂. In the hot model assume zero chemical potential, Tₐ=(30aρ/π²)^(1/4), n_B(k)=[exp(k/Tₐ)−1]⁻¹ and keep one effective radial log-bin width W. Then f₁f₂=n_B(E)(1+f₁+f₂). Use

    F=(Tₐ/P) ln[(1−exp(−k₊/Tₐ))/(1−exp(−k₋/Tₐ))],
    s=(Γ₀/H)(m/E)(1+2F)[r−W P³ E n_B(E)/(2π²ρ)].

This transports both daughter energies and repopulates the same moving radial cell. It does not resolve the creation of radial states at other momenta. Use W=1 for hot and W=.1 for thin. In the vacuum stress set F and the inverse contribution to zero, with the same prescribed visible relaxation. The simultaneous thermal and vacuum assumptions of this stress serve only to isolate the radial kernel.

The hard-particle approximation takes Q=η(Γ_light+Γ_heavy)(a−v/gρ)/H. This vanishes at equal thermal temperatures. Use the [heavy Maxwell–Boltzmann projection](../heavy/rate.py) with four 30 TeV and three 100 TeV colored species and its stepped αₛ. For a representative transfer 2T the additional light-quark term is

    Γ_light = [54ζ(3)T³/π²] [αₛ³/(4π²f²)] [(2 ln 3−.75)/6] [asinh(T/10⁵)/(T/10⁵)]⁴.

The [hard interval](../../LAW-0268/visible/README.md) excludes soft scattering. The opposite winding Q and U pairs cancel from this anomaly form factor when masses coincide. The hard energy coefficient, chemical equilibration and extrapolation away from equal temperatures are assumptions, especially for very cold incident waves or for a seed much colder than Tₐ. η scales both directions. The last log column is integrated ηΓ/H in n, not a measured number of scatterings. If V lies below the 20 GeV table floor this exchange shuts off. This regularization leaves zero visible invariant and excludes an inference of ignition from a singular continuation at T=0.

## Quantitative controls

Terminate at ρ=10⁻⁸G⁴. Pure radiation takes 4.4318834 e-folds from the starting state. The 90% event is the first upward crossing. A −1 triplet in the log marks no crossing. Times are from this starting slice, in units of Hᵢ⁻¹. The following rows use the hybrid spectrum and default pressure.

| Seed | η and radial model | n₉₀ | Hᵢt₉₀ | T₉₀ TeV | Excess n | Final v | Final w |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 hot | — | — | — | .01389 | 0 | .33333 |
| 10⁻¹² | 1 hot | .91940 | 2.4966 | 184.45 | .08738 | .99250 | .32316 |
| .01 | 1 hot | .92846 | 2.5458 | 183.01 | .08854 | .99250 | .32316 |
| .01 | .01 hot | .58327 | 1.0802 | 251.62 | .05953 | .99407 | .32314 |
| .01 | 10⁻⁴ hot | — | — | — | .01525 | .03639 | .33329 |
| .01 | 0 hot | — | — | — | .01438 | .01122 | .33331 |
| .01 | 1 vacuum | 3.74492 | 378.04 | 18.09 | .50026 | .99250 | .32316 |

The intermediate rate can outperform the larger rate because more angular occupation stimulates radial transfer. The visible fraction on the terminal surface can conceal a large expansion difference. In the 1% hot unit example, n_final=4.52042 at Hᵢt=3578.8, T=6088 GeV, Γ/H≈3.89. The inverse bin-width stress changes n₉₀ by less than 10⁻⁶. Taking initial w=.21 or .30 changes n₉₀ to .87145 or 1.05012. Without charged partners the central crossing is .91592, the final visible share .99203. These are local contributions from an assumed starting slice. A calibrated cosmological pivot also needs the prior history, later entropy evolution and composition.

Numerically use a stiff Radau solver and shape-preserving interpolation on 200 log temperatures plus thresholds. Implicit trial steps initially overflowed at nonphysical n. The evaluator now confines trial n to [0,y_final/2] and checks that all accepted n lie inside. Accepted total fractions sum to one within 2×10⁻⁶. [Doubling resolution and tightening tolerances](refine.py) changes n₉₀ by less than 3.1×10⁻⁸ and final v by less than 10⁻⁷ in the four tested examples. This does not bound closure errors.

## The unmeasured spectrum can reverse the radial response

For the initial .59 angular share, the assumed thermal state at Tₐ=1.514 PeV has only .001108 times the particle count of a monochromatic shell with the same energy at m/2. The [particle-number obstacle](../ignition/README.md) therefore precedes any hot trajectory. The existence of a seed alone does not solve it.

As an independent initial test set fₐ constant in [l,u]=(1±δ)m/2, zero elsewhere and normalize it to 8π²aρ/(u⁴−l⁴). Let d₁ be the fraction of [k₋,k₊] covered by the shell and d₂ the fraction simultaneously covered by [l,u] and [E−u,E−l]. Then replace (1+2F)r by (1+2d₁ fₐ)r and (1+2F)n_B(E) by d₂ fₐ². This includes spontaneous, stimulated and inverse processes.

At fixed fractions and pressure δ=.25 gives d₂=0 and sH/m=+.00932. At δ=.5, d₂=.1920 and sH/m=−.01488 for W=1 but +.00564 for W=.1. Angular recapture can dominate or disappear. These are initial slopes only. A sustained shell solution would require a momentum-resolved treatment of the states into which the daughters are actually emitted. No cold yield, phase survival or real thermalization time is proved. The effective exposure and wavelengths are background-calibrated. A metric giving the same counts remains possible.
