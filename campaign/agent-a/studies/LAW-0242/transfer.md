# From a measured spectrum to a spatial arm

[Extension](cross.md) · [Derivation checks](Tide.lean) · [Numerical holdouts](radar.log) · [Independent continuum solution](support/README.md)

## A constrained prediction

Use an isolated symmetric body, remove translation, and work in mass-normalized mechanical modes of positive frequencies Ω_j. Let x be its equilibrium affine displacement in these coordinates. Let ℓ act on physical displacement to report fractional arm change with ℓ·x=1. This fixes the geometrical calibration. Let q=ω² be the squared drive frequency off all poles. For the particular solution of the linear tidal equation, a homogeneous f=ε cos ωt produces fractional mechanical change −q ε R(q) at the crest, with

    y_j=Ω_j x_j,   z_j=ℓ_j/Ω_j,   F_j=1/(Ω_j²−q),
    B=Σ y²,   J=Σ z²,   R(q)=Σ y_j z_j F_j.

J is compliance to a generalized force conjugate to fractional extension. Its product with B is dimensionless. In the simple end-displacement experiment J is the usual static displacement compliance divided by L², so its calibration may already use the baseline. Here and below no absolute ruler is claimed. Add the geometric propagation term to get Y/ε=sinc(ωL)−1−q R(q) for an arm of light length L centered as in [the support solution](support/README.md). This neglects light force, slew, damping and transient free oscillations. Common drive time, orientation, crest selection and the particular solution are assumptions. The phase-blind exit experiment does not supply the crest.

Measure p_j=y_j²/B from relative oscillator strengths after calibrating flux and correcting for efficiencies. A separate broadband measurement is required. A single cold line does not scan a whole body. Put μ=E_p F. Since y·z=1,

    R−μ = (z−y/B) · [y (F−μ)],
    |R−μ|² ≤ (BJ−1) Var_p(F).

This is Cauchy applied to a measured-strength problem. [Lean](Tide.log) verifies the finite result after rescaling y to unit norm and z inversely. The physical mapping is analytical. Dark modes with y=0 can consume compliance and do not contribute to R. A useful null test is BJ≥1. For BJ=1 the spectrum predicts the radar transfer at **every** off-resonant frequency. Uniform stiffness along a rod realizes equality because the elastic bilinear form with affine displacement is proportional to endpoint extension. Density can vary. Equal frequencies alone do not establish this condition.

An extra calibration R(0)=E_p F(0) forces the residual vector orthogonal to y F(0) as well. Replace the variance by the squared residual after regressing F on 1,F(0) with weights p. More generally each known signed response fixes a projection, reducing the available squared norm. Damping or complex readout requires a new model.

## Sharp rivals

Use parallel symmetric pairs with the same unit normalized equilibrium displacements and modal masses. Set Ω=(1,2). Choose positive output mixing fractions (.1,.9) or (.3,.7). These can be optical weighted averages. The force used for J has to use the corresponding weights too. There is no change in total energy or absorption at any frequency. Both have J=.2125, B=5 and identical gain on uniform stretches. At q=.25 the admissible interval is [.373333,.586667] and the two readings are its endpoints. These are equal-information rivals when internal readout weights are unavailable. Inspecting the weights distinguishes them.

Even adding the static tidal response leaves a three-mode ambiguity. With Ω=(1,2,3) take ℓ=(1,4,9)/14 ± (5,−32,27)/200. Each gives R(0)=3/14, J=.08047857 and identical p. At q=.25 they give .238803 and .250993, saturating the tightened bound. A second signed frequency can resolve this pair. [Independent passive filters](inverse/README.md) show why a few phase readings still need model restrictions.

## Separate timing and length holdouts

For a uniform half-arm L of sound speed c_s, R(0)=I/B=L²/(3c_s²). Acoustic transit duration is √(3 E_p Ω⁻²). This uses spectral frequencies in an independent clock unit. The earlier diamond duration reconstruction instead uses tagged counts and a calibrated rate. With matched light gate half-width L, weak homogeneous drive and ωL/c_s small, the [fractional diamond residual](../LAW-0241/cells/README.md) n and Y give

    Y/n → −(5/16)[1+6 R(0)/L²],
    L² ≈ 6 R(0)/(−16 Y/(5n)−1).

The second test uses a fractional shift, a reference reading for the undriven arm and a matched gate, all requiring timing information. It is a consistency reconstruction of light length conditional on those inputs. Matching a gate by radar already gives its light time. This protocol cannot claim an autonomous derivation of length.

In [the numerical test](radar.py), c_s=.5, true duration .4 and light length .2. At ωL/c_s=.01, 512 resolved odd modes yield .400079 and .200035. Using only the fundamental gives .44106 and .22053. Losing 75% of higher-mode events without correction gives .42953 and .21476. Increasing drive to ωL/c_s=.5 with full detection gives .18941 by the short-gate formula. The finite transfer using known normalization agrees with direct propagation within 10⁻⁹ on these points. This is synthetic high-speed material. The low-frequency arm and the resonantly absorbing module are distinct operating regimes. A gravitational line cannot be both far below and on the same resonance. An independent calibrated experiment, a tunable body or different modules are necessary.
