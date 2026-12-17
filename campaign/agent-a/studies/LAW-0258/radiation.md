# What becomes of angular energy?

[Protocol](exchange.md) · [Kinetic model](exchange.py) · [Results](exchange.log) · [Conditional likelihood](check.log)

The [planes](complex/README.md) measure energy stored in motion and gradients. Neither a massless distribution nor equilibrium follows from those fractions. Here are three distinguishable limits. In each, any unspecified production of other species is set to zero.

## Vacuum branching and dilution

Writing Φ=(v+s)exp(i a/v) gives s(∂a)²/v. The two identical massless particles have amplitude mI²/v. With one visible photon-like channel from −c(r/v)⁴ F F̃/16,

    Γ_a=mI³/(32πv²),     Γ_v=c² mI³/(64πv²).

At c=1 these are 8.947×10⁻¹² and 4.473×10⁻¹² GeV. The angular branching fraction is 2/3 in vacuum. This coupling comes from the kinetic term. The radial gauge term supplies **no** a F F̃. A phase anomaly would be a separate ingredient. Assume sudden branching, both channels relativistic, visible equilibrium, no inverse process or subsequent visible injection and gρ=gₛ=g at release. If B is the free fraction of total radiation, at neutrino decoupling

    ΔN = (43/7) (10.75/g)^(1/3) B/(1−B).

At 106.75 the coefficient is 2.858. B=2/3 gives 5.716 and fails badly. Even B=.5 gives 2.858. For ΔN<.3 require B<.095 at this release or <.0466 at g=10.75. Converting the 216² angular fractions immediately to free radiation would give about 2.93–2.98. This is a conditional rejection of that conversion rule. Conversely one real boson equilibrated and decoupled at 106.75 gives (4/7)(10.75/106.75)^(4/3)=.02677. The previous .02508 scenario used other assumptions. Neither number is forced by the action.

## Reversible transfer

A narrow on-shell radial mediator with equilibrium Maxwell-Boltzmann distributions gives an energy-weighted inverse decay mI Γ n_eq, since the time dilation mI/E cancels the energy. Eliminate the mediator in the rapid stationary limit with branching weights. Let b be visible energy, F its trace and u the angular energy, u=π²T_a⁴/30. Use Bose thermodynamics but a dilute collision kernel, neglect mediator storage, off-shell production, quantum final-state factors and dispersion changes. In N=ln scale factor,

    n(T)=mI² T K₂(mI/T)/(2π²),
    Q=mI Γ_a Γ_v [n(T_v)−n(T_a)]/(Γ_a+Γ_v),
    b′=−4b+F−Q/H,    u′=−4u+Q/H,    3M²H²=b+u.

Comoving entropy grows at rate a³Q(1/T_a−1/T_v)/H≥0. Lean checks cancellation and sign given the monotonicity premise. Use the same pressure library as the trace test. Radau evolves total and angular comoving energies, an independent integral of the physical energy change, and entropy production to T_v=.01 GeV. The rate diagnostic is the derivative of Q with respect to log temperature difference divided by 4uH at equal temperature. It need not equal a sharp decoupling temperature. The maximum ledger error is normalized to the initial total energy.

| Rate multiplier | ΔN at initial B=10⁻⁶ | B=.5 | B=2/3 | Last unit rate, GeV |
|---|---:|---:|---:|---:|
|1|.062823|.062823|.062823|.433|
|10⁻⁴|.04822|.04824|.04824|.935|
|10⁻⁸|.000036|3.103|6.165|none|

The central history begins at 10 GeV and includes angular heating of the plasma if needed. Nominal initial fractions lose memory in the assumed two-temperature model. Nominal entropy multipliers range from 1.003 to 1.470. Step refinement changes ΔN by <10⁻⁸. The correlated pressure alternatives are in the log. This is a conditional constructed bath. Narrow width and the large inverse rate alone do not guarantee self-thermalization. As a counterexample, an isotropic monochromatic gas with all energies below mI/2 cannot reach the inverse resonance. At fixed energy density, raising the energy to mI and reducing number admits a nonzero resonant angular integral because 2E²(1−cos θ)=mI² has an interior root. Thus the assumed closure can fail even at matched stress.

## Data comparison

Use the [P-ACT-LB-D-He](https://arxiv.org/html/2503.14454v1) summary 2.89±.11, [SM benchmark](https://arxiv.org/abs/2012.02726) 3.044 and a Gaussian likelihood for additional free radiation with unchanged light-element and perturbation physics. It is a compressed empirical comparison, not a chain reanalysis. For a flat prior on nonnegative ΔN the conditional posterior median and 95% upper point are .0381 and .1374. Uniform initial B at g=106.75 induces density proportional to 2.858/(2.858+ΔN)² and gives .0370 and .1344. Log likelihood ratios to zero are −.374 at .027, −.963 at .062823, and −7.54 at .3. Evaluating the Gaussian many standard deviations out has no precision interpretation. These numbers compare templates only. No likelihood for the synthetic lattice seeds is multiplied in. Resolving .062823 at one sigma needs about 1.75× smaller uncertainty than .11, or 4.11× for .02677.
