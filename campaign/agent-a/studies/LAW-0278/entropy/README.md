# Does the vacuum change the stellar clock?

**Independent physical challenge.** At the same reference history, varying the fraction of matter available in collapsed objects changes the median vacuum fraction from .902 to .890. The primary full-prior evidence rises from .286 to .304 relative to U. This is a sensitivity calculation on a selected integration constant. No new field drives acceleration.

[Pre-score design](design.md) · [Implementation](collapse.py) · [Scores](check.log) · [First-light extension](cutoff.md) · [Intervals](cutoff.py) · [Bounds](cutoff.log)

## Calibrated rival

As in the [parent study](../../LAW-0277/entropy/README.md), use L=ρΛ/ρm0>0, Hm=1/26 Gyr⁻¹, b=3Hm/2, u=bt√L and a³=sinh²(u)/L. The smaller fraction of the total conformal span cubed is F(u). Use the flat dL measure. At fixed L weight proper time by the comoving rate times L^(−1/2) F(u). Set ΩΛ=L/(1+R+L), R=1/3400. Radiation enters the conversion and distances only. Matter density at the comparison surface is fixed. The method of allowing star formation to respond to changing cosmology has precedent in [Cline, Frey and Holder](https://arxiv.org/abs/0709.4443). Here use a simpler, single-scale Gaussian collapse model.

For pressureless matter, homogeneous Λ and linear growing density perturbations, choose D/a→1 at the bang. In units Hm=1 let E²=a⁻³+L. The linear equation in a is D''+(3/a+E'/E)D'−3D/(2a⁵E²)=0. Using the decaying solution E or direct substitution gives

    D=(5/2) E(a) ∫₀ᵃ dx/[x E(x)]³
     = L^(−1/3) f^(1/3) ₂F₁(1/3,5/6;11/6;f),    f=tanh² u.

Substitute f=La³/(1+La³) in the integral to obtain the second form by incomplete beta integration. The code checks the two representations at twelve inputs. Assume a Gaussian perturbation amplitude at one mass scale with fixed threshold-to-amplitude ratio A. Twice the one-sided tail gives a Press–Schechter approximation to the available mass fraction C. Adopt the template

    C(t,L)=erfc[A/(√2 D(t,L))],     S(t,L) ∝ t² exp(−t/τ) C(t,L).

Fix Lref at ΩΛ=.70 and ν=A/D(3 Gyr,Lref). Set 1/τ=2/(3 Gyr)+∂t ln C at that point, placing the comoving peak at 3 Gyr. Divide by the reference integral of this rate, stored as refHeat. This L-independent factor cancels within each model. Across different L the yield varies. Each frozen rival uses C(t,Lref) everywhere, so an entire history observed only at Lref is identical within each pair. At ν=0 recover the parent. The calibration does not fit galaxy, halo or dust observations. The threshold, cooling physics, stellar times, matter scale, fluctuation amplitude, integrated heat and dust efficiency all remain external. The template uses an available fuel fraction, without explicit star-formation delays or depletion.

## Numerical results

All logs are natural relative to U. The primary box uses Ωm=.15–.50 and B=c/(H₀ rd)=20–40. The full score keeps the same B range and integrates E over all positive L. The box score normalizes E inside the Ωm box. The U comparator is uniform inside that box in both cases. Distance constraints are the inherited six BAO pairs, compressed supernovae and conditional acoustic angle. Code in [likelihood.py](likelihood.py), [constraints.py](constraints.py) and [pairs.dat](pairs.dat) was copied unchanged from LAW-0277.

| ν | Growth | Median ΩΛ | P(.65–.75) | Prior inside box | Box ln ratio | Full ln ratio |
|---:|---|---:|---:|---:|---:|---:|
| 0 | Parent | .9290 | .0673 | .2408 | −.0100 | −1.4337 |
| .5 | Frozen | .9125 | .0749 | .2676 | −.0088 | −1.3271 |
| .5 | Varying | .9075 | .0770 | .2749 | −.0081 | −1.2996 |
| 1 | Frozen | .9019 | .0805 | .2877 | −.0075 | −1.2533 |
| 1 | Varying | .8904 | .0857 | .3054 | −.0055 | −1.1916 |
| 2 | Frozen | .8944 | .0857 | .3070 | −.0081 | −1.1891 |
| 2 | Varying | .8673 | .0993 | .3533 | −.0014 | −1.0419 |

At ν=1, τ=.99939 Gyr. For Ωm=.1–.6, B=15–45 the varying model gives −.0408 conditioned and −.8349 unrestricted. A held-out test would measure the redshift profile of absorbed energy against independently constrained mass thresholds and the growth rate. Multiple stellar mass scales and dust temperatures could mimic the effect. The difference between ν=0 and ν=1 partly reflects a changed time profile even at fixed L. Only the within-pair contrasts isolate growth dependence across vacua.

Integrate the prior on ln L in [−26,26] with spacing .025 and cubic interpolation. Split time quadrature at the diamond waist with 128 Gauss nodes per piece out to 64τ. Compare to [−23,23], .05, 80 nodes, 52τ. Changing the distance quadrature at the same time from 540 to 920 nodes moves probabilities by <.000002 and log scores by <.000008. The cuts approximate the full integral. These are convergence tests without certified numerical error for the scores.

## Which clock sets the scale?

For varying growth, t→rt and L→L/r² preserve u and send D→r^(2/3)D. Thus τ→rτ and A→r^(2/3)A together preserve the scaled history up to normalization. For ν=1 doubling τ alone changes median L from 8.12543 to 3.03158. Also scaling A gives 2.03136, restoring the factor of four. The earlier link L∝m_e⁴ requires a stellar clock proportional to m_e⁻² and a complete dilation of the entropy history. A separately fixed growth scale breaks that argument. This is not a particle likelihood. The model uses a background metric and proper time for growth and a diamond size derived from that metric. Integrated heat supplies neither elapsed time nor a calibrated length.

## Finite mean after first light

For the parent rate with τ=1.5 Gyr, impose a hard cutoff at t₀>0. The selected time has density proportional to t exp(−t/τ) above t₀ and is independent of u. With d=t₀/τ,

    mean L = mean(u²) E₁(d) exp(d) / [(1+d)(bτ)²],
    E₁(d) = ∫_d^∞ exp(−x) dx/x.

Every positive t₀ suffices. The divergence as t₀ approaches zero is logarithmic. A later cutoff lowers the mean by conditioning on larger t in a decreasing t⁻² expectation. Arb bounds mean(u²) between .64405 and .64491 by monotone cells on both sides of the waist to u=15, using F≤216 exp(−2u) beyond. Applying the exact formula gives these enclosures.

| First light in Gyr | Mean L |
|---:|---:|
| .1 | 189.29–189.55 |
| .2 | 135.84–136.03 |
| .5 | 74.61–74.72 |

These are scenarios rather than an inferred first-star date. In the varying model with A>0 the hypergeometric factor stays finite at f=1. Thus D≤constant × L^(−1/3) and the Gaussian tail bounds C by exp(−constant × L^(2/3)) uniformly in t. This gives a finite mean with no hard cutoff. For the frozen history with A>0, the early Gaussian tail suppresses t→0 as exp(−constant × t^(−4/3)), also making the inverse-square moment finite.

Run bash replay.sh with the parent requirements. The optional --skip-lean flag has no effect in this folder.
