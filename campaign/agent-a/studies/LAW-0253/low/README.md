# Low scale challenge to the fixed pole

This study answers [Agent B #543](https://github.com/prabhatg/no-time-physics/pull/543). Run `bash replay.sh` here or add `--skip-lean` (same environment as enclosing study). The local pre-score checksum binds the plan and thermal inputs. It does not establish a blind test. B already suggested 11 GeV using the observed abundance. The Yukawa challenge was added after scoring.

## Conditional numerical prediction

Fix G = 11 GeV, release density G⁴, m = 5 meV and inherited target 0.4374643 eV per entropy. With u = G²/(√3 M m), the ideal estimate 3u²T gives 1.02023 targets. The inherited pressure yields T = 4.85756 GeV, trace fraction f = 0.0221713 and

    (ρcold/s)₀ ≈ 3 u² T (1 − f/4) = 1.090673 targets.

Here s = (4−f)ρ/(3T) and cold energy is 3 M²m² times the squared oscillation radius divided by four. Moving the trace minimum reduces the squared radius twice at first order in f/4, while reducing entropy once. The temperature shift dominates. The 1% criterion fails. Changing the EW inputs coherently gives 1.09059–1.09076, rescaling the whole pressure by ±2% gives 1.08532–1.09616. These are schematic correlated stresses with no probability model. The log slope in G is 4.993 near the fit and in m is −2, requiring about 0.2% scale or 0.5% pole precision singly for 1% yield. The fitted scale 10.81043 GeV lies in a 10.78869–10.83200 window, 1.083% of uniform [9,13]. At 4 and 6 meV the frozen ratios are 1.704 and 0.757. None of these scans refits the primordial sector.

The bath jumps over the heating leg by assumption, then cools through 155 MeV at N = 3.837 and 5 MeV at 7.546. The cold to bath ratios there are 3.85e−9 and 1.27e−7. Numerical entropy drift is below 1e−7 on the sampled grids. Conventional hot electroweak sphaleron conversion is unavailable at this release temperature. No asymmetry source, nonthermal spike, neutrino transport or BBN network is solved. Small cold energy by 5 MeV alone cannot establish BBN viability. Extrapolation to the target assumes later action and entropy conservation. Neither primordial isocurvature nor spatial variation in deposition is calculated. A varying local G would source approximately 5 δln G of yield contrast on uniform-temperature slices. The count ratio H/m requires a metric and a calibrated oscillator, with spatial lengths also metric inputs.

## Conditional action bound through QCD

Use x = mt in the flat Jordan metric, N = ln a, h = N′, b = ρ/(3 M²m²), F = bf, L = 4b−F. The sudden data are Y = 4b₀, v = Y′ = 0, h = √b₀ = u. This selects initial data and assumes no scalar kick. The estimate does not bound errors in those data from the inflaton fall. Evolve

    b′ = −hL,   h′ = Y/2−2h²,   (1+Y)h²+hv = b+Y²/4,
    Y″ + 3hY′ + Y = F.

Put q = Y−F, w = q′, r² = q²+w². In Low.lean the drive and transport identities prove the algebra for

    P = −F″−3hF′ = [h′−h²(1−F_b)] L F_b − h² L² F_bb
    Z = r² + 3hqw − q³/2 − 3Fq²/4
    Z′ + 3hZ = −6h²qw − 1.5h q³ − 2.25h Fq² − .75F′q² + (2w+3hq)P.

In particular the cubic term removes the oscillatory h′ contribution that an absolute value bound would overcount. Two additional Lean checks cover pressure normalization and constraint algebra. No differential inequality is formalized.

The interval checks apply to the exact C¹ Hermite interpolant of the binary knot values and slopes returned by the three EOS tables. Its second derivative can jump at knots. Each of 61,956 cells uses a polynomial in the unit cell coordinate with linear coefficient w_cell r_cell, quadratic and cubic coefficients w_cell times q_cell and p_cell. Arb bounds the sum of absolute derivative terms, giving |F_b| < .33, −.01 ≤ f ≤ .5, D = |b F_bb| < 112, tightened to 1 on cells starting at density ≥1 GeV⁴ before pressure rescaling. This certifies the chosen interpolants, not physical pressure accuracy. Numerical scores use the original floating splines.

The following analytic bootstrap uses Arb to enclose the final constants. For 9–13 GeV and 4–6 meV, u < 1.01e−5. Since b/b₀ is between exp(−4.01N) and exp(−3.5N), N < 9 to 5 MeV. Bootstrap r ≤ 5 b₀ exp(−1.5N), implying r/√b < .005 and |Y|/√b < .00501. Then |v| ≤ r+4.01hb and |Y|,b < 1e−9. The constraint gives .99 < h/√b < 1.01 by Z3 with a satisfiable control. Consequently |Z−r²| ≤ .00002r², and

    |P| ≤ (32 + 18D) b b₀ exp(−1.5N).

Where D may exceed 1, density is below 1.03 GeV⁴ including cell width and pressure stress, so exp(−1.5N) < .04. Write W = √(Z exp(3N)). Its absolute N derivative is bounded by

    (4u+20u²) exp(−1.5N) W / 1.998 + 1.002 exp(1.5N) |P|/h.

This follows by dividing the transport identity by 2hZ for multiplicative terms and using |2w+3hq| ≤ (2+3h)r for the drive. Integrating gives the growth exponent and additive bound in tables.py, using b/h ≤ u/.99. Initially W/(4b₀−F₀) differs from unity by <.00003 since |w₀| ≤ 4.01u b₀. Two-sided Gronwall bounds keep W positive and enclose exp(3N)r²/(4b₀−F₀)² in [0.99938,1.00062], closing the bootstrap. This controls the moving-centre action proxy, separately from entropy interpolation and release physics.

## Recalibration and the channel test

The adapted LAW-0252 [primordial solver](../../LAW-0252/primordial/) uses φ = a z, V = G⁴[1−a²(z+bz²/2+Cz⁴/4)/(2M²)]², where a and b here label fit parameters. It solves the same small-field pivot and linear mode problem, using the Einstein limit in the final homogeneous roll at u ≈ 5.74e−6. Y,W in that integration are unused placeholders. At the first minimum the Einstein acceleration is −2K in H₀² units. This approximation omits scalaron feedback on the pivot and roll. It does not continue through thermalization. The matching assumes complete instantaneous deposition at the first minimum and conserved entropy thereafter. G is fixed before fitting the 0.05/Mpc pivot.

Fitting 2.10e−9, .965 and N = 21.18672 gives a = 0.10151 meV, b = .0173679, C = .000181441. The predicted running is +.002264. Changing the mode start, preparation, step and pivot stencil moves the tilt by <.000011 and running by <.000001. At ln(k/k*) = −6 the power is 11.16% above the pivot power law. Relative to the [Planck 2018 inflation analysis](https://arxiv.org/abs/1807.06211) running uncertainty .0067 used by LAW-0252, resolving that running from zero at two standard deviations requires σ ≈ .00113, about 5.9 times better with the same parameter assumptions. This is a sensitivity comparison only. Halving or doubling C moves N to 25.79 or 17.36. The instability is severe. Near the pivot, |λ| = 3H₀²(C/a²−b²/(4M²)) in the quartic convention λφ⁴/4. A hard-cutoff estimate 3|λ|G²/(16π²) exceeds 3H₀²b by 2.33e24. A protected completion would have to explain why this diagnostic fails or cancels. The 95.01 MeV pole near φ = 7204 GeV is much softer than the nominal 4.86 GeV equilibrium temperature.

As a post-score falsification attempt take a perturbative real scalar decaying at rest to one Dirac pair with all mass generated by yφ. For x = 4y²φ²/mI², the vacuum width is mI³ x(1−x)^(3/2)/(32πφ²). Z3 brackets the maximum factor between .185 and .186 by squaring on [0,1]. Conditional on mI < 96 MeV and φ > 7000 GeV, Arb gives Γ/m < .0067. Equilibrium direct minus inverse decay multiplies this by (1−n)²−n² = tanh(mI/(4T)) for zero chemical potential and daughters of energy mI/2, as in the [finite temperature treatment](https://arxiv.org/pdf/1612.04726#page=8). Thus Γ/m < .000041 at T ≥ 4 GeV. Removing 95% of a comoving rest population while that hot takes mΔt > 73000, already >.41 initial Hubble times. Cooling out of this regime removes the hot bound but leaves the vacuum ceiling, still far too slow for mΔt ≪ 1. Many species, independent masses, condensate fragmentation and scattering evade this channel argument. The pressure correction sharpens B's conditional window while this completion fails to produce its assumed transition.
