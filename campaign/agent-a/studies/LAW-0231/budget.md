# The range proof survives. The apparatus budget fails.

[Full block model](instrument.py) · [Outputs](instrument.log) · [Clamped comparison](tests.log) · [Independent cost attack](cost/README.md)

Use c=ℏ=μ=1 and oscillators Q=M a x with a=.01, X=.001 peak drive displacement, ω=2.5. Set GM=10⁻⁹, η=GMa²=10⁻¹³. The inertial mass M here denotes matter, distinct from the gravitational scale. Use intrinsic local viscous damping γ=.001. The vacuum radiative floor for a point quadrupole is γᵣ=2ηω⁴/5. Its power Mγᵣω²X²/2 follows by integrating the massless radiation. Exact stationarity requires dissipation and outward flux to be replenished, even with a reversible reader.

Let Δ=Ω²−ω² and D=Δ−iω(γ_B+γᵣ). For a clamped middle drive and sensing at 1, the first-order returning force amplitude and the fraction of direct force are

    F₀=M X η² |K₁K₂| / |D|,     |W₁|=η |K₁K₂/K_local(d)| / |D|.

The remote displacement amplitude is Xη|K₂/D|. Passive damping with the stated radiation law bounds 1/|D| by 1/(ωγᵣ). A collective subradiant excitation or feedback with an external power supply is outside that one-port bound. The [instrument test](instrument.log) also checks a drive on 1 and return to 1 using K₁². The receiver on B passively stores displacement and momentum and returns energy. It supplies no prepared clock or stored sign. Only A has to produce a durable reading.

## Conditional integration time

For each station assume a Gaussian symmetrized vacuum force spectral density M(γ+γᵣ)ω, two-sided in angular frequency. That is a fluctuation-dissipation model for the local oscillator. A sinusoidal amplitude estimate over long T has variance 2 times this density divided by T. Subtract two independent polarization runs, each of duration T. Requiring both components of both outer differences to be within .0003 F₀ in modulus per station uses 3.1 standard deviations per real component and a union bound. With a known direct reference this implies a complex quotient error at most .0003(1+|ρ₃|)/.9997, below .001 at the centers. This is an optimistic noise screen. The denominator reference, gains, servo noise, finite onset, correlated receiver bath, remote noise and drifts would need independent control. The times below are conditional requirements of this receiver, not universal limits.

| G | B | Same T | Split T |
|---|---|---:|---:|
| 10⁻¹² | Δ=1, γ_B=.001 | 3.33×10⁵⁴ | 4.35×10⁵⁵ |
| 10⁻¹² | Δ=0, γ_B=0 | 5.09×10³¹ | 6.64×10³² |
| 10⁻³⁰ | Δ=0, γ_B=0 | 5.09×10¹³ | 6.64×10¹⁴ |

With detuning the two fractions are 2.35×10⁻¹² and 6.51×10⁻¹³. Relative polarization drift must be controlled even more tightly. Exact resonance raises these fractions to .603 and .167 but requires a buildup time of 1.28×10¹². Even Newtonian acceleration GM at unit range moves a free body by 10⁻⁵ in about 141 time units. Actual tides, orbital motion and the massive modes can change that estimate. At G=10⁻¹² the driven occupation MωX²/(2ℏ)=.00125 and the ground-state displacement already exceeds the probe size. At 10⁻³⁰ the occupation reaches 1.25×10¹⁵ by increasing matter mass at fixed GM. That changes the physical calibration. Neither row provides a free stationary lab.

The local dissipative pump alone expends Mγω²X²T/2 per run. Even the smallest listed T would spend more than the rest energy M without recycling. Directed escaping energy E can impart momentum up to E. Symmetric quadrupoles cancel net momentum at leading isolated order but do not balance inter-body forces. A cannot hold B with a silently assumed rod. A passive self-supported orbit, finite battery, cooling channel, clamp recoil and detector bandwidth are unsolved. Bulk compactness GM/(p a) is small here. Small compactness alone gives no nonlinear screening guarantee.

## What the observer keeps

A waits for settling, integrates signed forces against its marked local phase, stores two complex differences and two references and compares their quotient. A finite digital example needs 12 signed components for the six complex quantities of two outer stations if both raw polarizations and their differences are retained, plus synchronization flags and redundancy. A count accumulator with up to 10¹² arrivals uses 40 bits before overflow. A cyclic reset of unbiased random bits against a bath of temperature Θ carries the usual ideal erasure cost k_B Θ ln 2 per bit. Actual compression, reversible storage and thermal noise are independent inputs. Incomplete runs, zero denominators, loss of phase lock and missed markers must be registered as unresolved. The synthetic calculation supplies no probability of completing the preparation. A stipulated clock, memory and clamp cannot establish autonomous unification.

The [independent resonant test](cost/README.md) uses stored excitation instead of a continuous force reference. It fails a free-orbit check and admits detuning and aliasing. Its short tidal alternative gives a distinct dimensionless target with lower timing demands. As context, [Westphal et al.](https://doi.org/10.1038/s41586-021-03250-7) measured gravity between millimetre-sized masses. The μ, material scales and placement here have no such experimental calibration.
