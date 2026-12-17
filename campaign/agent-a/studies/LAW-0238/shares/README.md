# Reopening the kinetic share changes the local tests

[Protocol](plan.md) · [Calculation](shares.py) · [Log](shares.log) · [Experimental reconstruction](../range/README.md) · [Review](https://github.com/prabhatg/no-time-physics/pull/512)

**A 6.3 meV force can pass the torque test when the matter assignment or the share changes.** No long-range leaf model passes the constant-γ Cassini comparison. A nearly dominant hub can pass it. These two windows assume weak unscreened linear exchange. They address neither cosmological viability nor the transition between ranges.

## Same action, two placements

Use the [vacuum propagator](../../LAW-0230/gravity.md) in L,C,R order with Π=diag(p,r,p), r=1−2p and 0<p<1/2. Source, visible apparatus, test material and photons all live on the same chosen site. The unit-massless-residue eigenvectors before normalization are (1,1,1), (1,0,−1) and (r,−2p,r), with kinetic norms squared 1, 2p and 2pr. SymPy verifies the massive eigenvectors and norms. The two massive tensor couplings to local stress in units 1/M at masses m and m/√r respectively are

| Site | Odd | Even | Extra Newton strengths α₁, α₂ |
|---|---:|---:|---|
| L | 1/√(2p) | √(r/(2p)) | 2/(3p), 2r/(3p) |
| C | 0 | −√(2p/r) | 0, 8p/(3r) |

The strengths include the factor 4/3 for static rest densities. The odd mode has zero direct linear hub response even if its mass is small. It need not be absent from nonlinear gravitational evolution. Equal summed strengths occur only at p=1/3 and do not imply identical spectra. For visible weight q=p or r the sum is 4(1−q)/(3q). No vacuum normalization fixes a particular interior share. The [previous spectral bound](../../LAW-0231/reply.md) uses additional synthetic response targets. Moving matter also changes the cosmological equations.

## Solar window

When the visible massive ranges exceed the paths used to measure both slow acceleration and light delay, the normalized light-to-rest response ratio (1+γ)/2 is [1+(1−q)/q]/[1+4(1−q)/(3q)]. Thus γ=(2+q)/(4−q). [Bertotti et al.](https://doi.org/10.1038/nature01997) measured γ−1=(2.1±2.3)×10⁻⁵. Using a two-quoted-error comparison, Z3 verifies γ<5/7 on a leaf and the hub condition p≤3/159998≈1.87502×10⁻⁵. The inherited p=.0086543123993 fails on both sites. At p=10⁻⁵ the hub gives .99998667. This is an asymptotic constant-γ test. It cannot be applied when the orbital calibration samples another range or a nonlinear source.

With Gaussian width σ=2.3×10⁻⁵, F_pp=[6 q′/((4−q)²σ)]². At inherited p this gives 2.68×10⁸ and 3.28×10⁹ for leaf and hub. In the short-range solar limit γ=1 and F_pp=0. For the formal long-range Gaussian model with uniform p, integrating the likelihood relative to Einstein gives log ratios −7.72×10⁷ and −10.650 for leaf and hub. The former is an extrapolation vastly outside any justified Gaussian tail. The latter reflects the tiny allowed prior volume. The long-range model takes the small-m limit at fixed p before integration. It is distinct from a finite-mass population or a screened model.

## Laboratory window

For each fixed m in meV, use the same 285 [readings and two extended kernels](../range/README.md) throughout. Cassini is insensitive to these ranges. Fit independent gains for the three harmonics using the printed fixed gaps and torque errors. The column labeled edge gives the first passing p using χ²_tree−χ²_E≤6.17. This is a sensitivity reference, without a confidence assignment. No further crossing was found up to the sampled upper endpoint. Every sampled hub share passed.

| m | Leaf edge | Best leaf p | Δχ² | Best hub p | Δχ² |
|---:|---:|---:|---:|---:|---:|
| 6.3 | .24004 | →.5 | −3.101 | .20505 | −1.414 |
| 13.4 | .008812 | .02333 | −2.782 | .13744 | −.0179 |
| 20 | .000459 | .001285 | −2.772 | .10898 | −.00068 |

The endpoint .5 is excluded from the model. At large p the even mode becomes very short ranged. On the hub its divergent residue loses against the finite-gap exponential. A falling response can therefore accompany increasing coupling. At p=.25 and m=6.3 the leaf Δχ² is +4.68. In the same test at inherited p it is +15607. The previous exclusion must retain its calibration. In particular, reopening this mass does not predict the vacuum energy.

These pass regions are conditional on the fixed torque reconstruction, with its documented gap discrepancy and overly narrow single-range widths. Endpoints with vanishing kinetic weights require a separate effective-theory test. Neither a good contact-force comparison nor a small local response establishes globally healthy gravity.

## Information and conditional evidence

For whitened derivatives of the fitted mean project away the three gain directions. Write v for the p derivative and w for the ln m derivative. F_pp=v·v at fixed mass. Letting the mass float gives v·v−(v·w)²/(w·w). Direct calculation at inherited p gives

| m | Leaf fixed / free mass | Hub fixed / free mass |
|---:|---:|---:|
| 6.3 | 6.57×10⁷ / 3.27×10⁶ | 16.59 / .183 |
| 13.4 | 3.17×10⁵ / 1483 | .00631 / .0000341 |
| 20 | 828 / 2.39 | .0000148 / .0000000529 |

High local information under a badly fitting model does not validate its estimate. The visible response can carry information when the model and calibration are fixed. At unknown mass the near-degeneracy is severe. Initially differencing the full mean lost precision at p=.49 on the hub. Differencing only the extra modes gives agreement within 10⁻⁵ in derivative matrix norm between two steps.

A best fit alone supplies no normalized prior. At each fixed mass and placement integrate over a uniform share with density 2, independent calibration gains distributed as positive-truncated N(1,τ²), and the same gain priors for Einstein. For one whitened harmonic let x be the unit-gain prediction and y the measured vector, a=x·x+τ⁻², u=(x·y+τ⁻²)/a. Integration over positive gain contributes

    exp[−(||y−ux||²+(u−1)²/τ²)/2] Φ(u√a) / [τ√a Φ(1/τ)]

up to common data constants. Integrate the product over p and divide by the Einstein result. The alternative prior is uniform in ln(p/r) on 10⁻⁵≤p≤.5−10⁻⁵. Ratios are tree over Einstein.

| m | Site | Uniform, τ=.05 | Uniform, τ=.01 | Log ratio, τ=.05 | Log ratio, τ=.01 |
|---:|---|---:|---:|---:|---:|
| 6.3 | L | 1.261 | .369 | 2.022 | .739 |
| 6.3 | C | 1.551 | 1.418 | 1.139 | 1.106 |
| 13.4 | L | 1.369 | 1.258 | .916 | .825 |
| 13.4 | C | 1.004 | 1.004 | 1.001 | 1.001 |
| 20 | L | 1.040 | 1.032 | 1.027 | .953 |
| 20 | C | 1.000 | 1.000 | 1.000 | 1.000 |

The order can reverse with gain uncertainty. These priors are illustrative. Experimental evidence including the missing nuisance model, and odds over masses or moving histories, remain open.

For the scan use log-template cubic splines in log inverse range over .03–2 μm⁻¹. Above 2 the minimum gap gives exp(−92.4) or smaller and templates are truncated. Seven off-grid checks give relative norm error below 3×10⁻⁷. Simpson integration uses t=ln(2p/r) in [−25,25] with Jacobian 2p(1−2p) for uniform p. Doubling 80 spline intervals and 2048 integration intervals changes the evidence ratios by less than 10⁻⁶. This is numerical refinement, without a global interval guarantee. The long-range check uses t in [−36,36].

Time comes from calibrated delay and rotation records. Distances use independently calibrated gaps, orbits and an assumed ℏc. A fundamental metric giving the same statistics remains possible. Run bash replay.sh with the adjacent range directory intact. Four Z3 exclusions and one satisfiable control supplement the numerical tests.
