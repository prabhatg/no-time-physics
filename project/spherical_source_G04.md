# Does a breathing spherical source change the exterior clock field?

**G04 · 7 December 2026.** Yes for this retarded scalar candidate. At two exterior receivers, all six held-out mass–frequency combinations failed the frozen spherical-vacuum null. Quiet and disconnected sources gave exactly zero. The field carried positive outward energy in each coupled run. The same source redistribution gives zero exterior *static* perturbation. The result rules out this dynamical completion of the G01 clock field as a universal weak-gravity law.

## Material and event rule

A compact material shell occupies 1<r<3. With p(r) proportional to [1−(r−2)²]³ and integral one, its radial mass density per unit radius is M p(r)[1+a(r−2)]. A single collective displacement amplitude a changes the radial distribution. Integrating the odd perturbation against p gives zero change in M at every instant. Its integrated continuity equation fixes the radial mass current. The source starts at its equilibrium position with a small prescribed velocity. Initial energy includes that kick. The source subsequently responds to the field without an external drive. This is a single-mode truncation with distributed mechanical support; the update of the collective mode uses the field throughout the shell. Fully local propagation of stress inside matter is an open test.

With y=r δU and f=M p(r)(r−2)/r, the coupled equations are ÿ=y″+af and I ä=−Iω²a+∫fy dr, with I=M. The discrete field uses nearest-neighbor radial dependencies. A fixed radial spacing and reference update with Δt=Δr set a unit signal speed. The intrinsic stiffness Iω², the clock coupling A=exp(−U), Euclidean spherical areas, a background time reference, and the normalization G=c=1 are inputs. This computation has no independently generated interval scale. Matter sources a scalar change in the assumed clock potential. G01's equal coupling of different clocks remains a postulate. The relative clock-rate perturbation is a prediction for ideal supported probes, not a simulated light exchange between material clocks.

The Hamiltonian is the sum of oscillator energy, radial wave energy and −a∫fy dr. Equilibrium includes the initial static field and a compensating support load. All reported energies refer to perturbations about equilibrium. Integration by parts cancels the interaction-work terms, leaving only boundary flux in the continuum. The numerical ledger uses the exact adjacent-step energy of the central-difference update: kinetic energy at half-step, gradients and spring displacements paired across steps, and the symmetric cross-step interaction. The fixed outer boundary lies outside the causal region during all reported observations. Integrated (dy/dt)² measures outward energy for an outgoing reduced radial wave in the chosen normalization.

## Comparison

For an isolated spherical source in GR, a connected vacuum exterior is Schwarzschild with constant mass parameter, including during radial pulsations. At fixed exterior areal radii the supported-clock ratio is constant. Source density redistribution can change the interior. There is no time-dependent gravitational monopole wave outside. This benchmark assumes spherical symmetry, a vacuum exterior and no escaping material or nongravitational radiation. It is a comparison of exterior predictions, not a GR material-interior integration. M here is conserved scalar source charge; the oscillator-plus-field ledger is excitation energy. Neither quantity has been derived as an ADM mass. See the [Birkhoff theorem derivation](https://www.roma1.infn.it/teongrav/VALERIA/TEACHING/RELATIVITA_GENERALE/AA2015inpoi/birkhoff_theorem.pdf).

| Source frequency | Peak exterior scalar amplitude, max abs(r δU)/M at radius 8, M=.003 | Same at M=.009 | GR exterior time-dependent amplitude |
|---:|---:|---:|---:|
|0.6|0.002736|0.002736|0|
|1.0|0.005664|0.005664|0|
|1.4|0.006796|0.006796|0|

All six exceeded the predeclared 0.0001 amplitude threshold at both radii 8 and 12. Two masses probe the weak-amplitude scaling; the twelve sensor readings share six source histories. The largest change in peak from the middle to fine grid was 0.0242%. The peak simultaneous perturbation of log(outer/inner clock rate), δU(8)−δU(12), ranged from 1.60×10⁻⁶ to 9.70×10⁻⁶. The field was exactly zero prior to the first allowed radial arrival. A retarded half-line Green-function integral driven by the measured oscillator history agreed to within 0.00766% of peak. It checks field propagation independently, conditional on that history.

## Why conservation leaves a signal

At an exterior radius a static source contributes in proportion to its total mass, and the perturbation integrates to zero. For an oscillating spherical scalar source the retarded outward amplitude samples different source phases. For a steady sinusoidal drive, dividing by M and the source amplitude gives the integral of p(r)(r−2) sinc(ωr) over the shell, with sinc(x)=sin(x)/x. The zero-frequency term cancels exactly. The next term is −ω² times the change in the second radial moment divided by six. At ω=.01 the exact transfer is −7.40709×10⁻⁶ and the leading term is −7.40741×10⁻⁶. Hence an equal-mass static shell test can miss this dynamical failure. A time-dependent spherical scalar wave is permitted in this candidate. The GR vacuum constraints exclude its gravitational counterpart.

## Controls, numerical accuracy and scope

The fine coupled runs conserved the discrete excitation ledger to within 2.79×10⁻¹³ of the initial energy. Normalized source mass drift stayed below 6.7×10⁻¹⁶; the minimum multiplicative density factor exceeded .8799 and the maximum inferred bulk speed was below .0211. The one-way ablation, which keeps the source force on the wave and removes its reaction, still produced a signal but incurred relative ledger drift of 6.30×10⁻⁴. Outward fluences at the two sensors span unequal retarded time windows; they are not estimates of net energy lost over an infinite sinusoidal history. In GR a static metric can be written in time-dependent coordinates. Here the residual is a field coupled to clock rates and carrying energy, with an explicitly specified radial reference.

## Reproducibility map

Check manifest.sha256 in the extracted package. protocol.md and freeze.sha256 record the comparison prior to execution. simulate.py produces the 21 deterministic NPZ histories in traces (six coupled cases at three resolutions and three control histories). committed.sha256 records pre-score bytes. score.py checks those commitments, evaluates independent retarded integrals, and writes scores.csv. static_check.py writes static_transfer.csv. Each NPZ contains grid, source coupling profile, parameters, and a rows array in column order: reference time, mode amplitude, velocity, reduced field at 8 and 12, field energy, mode energy, interaction energy, total excitation error, maximum bulk speed, mass error and density-factor lower bound. max_reaction_change in scores.csv compares the amplitude with the undamped continuum sine; it includes ordinary time discretization as well as reaction. All reported signals are dimensionless or in the declared grid units. No seeds or fitted coefficients.

    sha256sum -c manifest.sha256
    OPENBLAS_NUM_THREADS=1 python simulate.py
    python score.py
    python static_check.py

A different stack can change NPZ bytes. In a separate copy compare the numerical arrays against the archived data before regenerating a local commitment.

**Next test G05.** Distinguish a constraint that removes the spherical radiative mode from a rule that suppresses all radiation. Use a compact conserved stress-energy source with a nonspherical quadrupole control. Freeze gauge-invariant exterior observables, source conservation, propagation speed and polarization tests. Linearized Einstein dynamics may serve as a labeled positive benchmark. A candidate that simply inserts the spin-2 projector or Einstein operator has assumed what is being tested. Neither G04 nor the earlier static clock and ruler studies recover the nonlinear 3+1 Einstein equations.
