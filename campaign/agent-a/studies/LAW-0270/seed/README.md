# Can the emitted gauge quanta act as a classical field?

**The isolated late-time window gives a very dilute gauge seed.** Even converting all its hypercharge energy into a spatially uniform electric pulse of width 2/m produces only about 8×10⁻¹⁹ of the scalar energy in L pairs in the prescribed-pulse test. Sustained amplification, a coherent background and a conducting medium are separate hypotheses.

[Design](design.md) · [Pulse protocol](extension.md) · [Form factors](loops.py) · [Independent pulse test](pulse.py) · [Results](pulse.log) · [Projection](project.py) · [Projected values](project.log). Run bash replay.sh alongside the saved [32³](../waves/base.born) and [48³](../waves/fine.born) source records. The loop coefficients are also used in the field analysis. The collision reduction is analytical, the pulse and Fourier results are numerical, and Arb encloses magnetic unit conversions given fixed inputs.

## Vacuum pair source from an inhomogeneous field

Use s=mt, m=9059.32 GeV, G=1555848.307 GeV and ρ=.5G⁴. Work in the unbroken gauge basis as a short-distance approximation with gY=.36, g₂=.65 and α₃=.073566. Write the source as −(χᵣ F²+χₐ F F̃)/4. For positive dimensionless frequency ω and spatial wavevector k let Q=ω²−k², in m² units. Transform the dimensionless sources by a spatial mean and temporal integral against exp(iωs). For one gauge group with d generators the energy fraction in vacuum at first order in amplitudes is

    ξ = d m⁴/(32πρ) ∫₀^∞ dω/(2π) Σ_{k²<ω²} ω Q² (|χᵣ|²+|χₐ|²).

The two transverse polarizations give a summed squared vertex Q²/2 for either operator. Massless two-body phase space gives 1/(8π), with an extra 1/2 for identical bosons. There is no unpolarized cross term. Signed helicity energy uses 2 Im(χᵣ χₐ*) in place of the sum, up to convention. Use all signed spatial modes, with only positive frequencies. A long homogeneous χᵣ=C cos s gives ξ per s equal to d m⁴ C²/(128πρ), reproducing the scalar width after dividing emitted energy by coherent oscillator energy. Exactly null phase waves cannot radiate by this term. Finite switching broadens a null peak. Two-wave conversion via two anomaly insertions is a distinct order. Do not re-add the vacuum scalar width for the same field in the same interval.

For r=|u| use log r and θ as sources and coefficients −α b/(2π), +α C/(2π) respectively. At Q=0 the weights in Y, SU(2), SU(3) order are

    b_fermion = (46/9,14/3,14/3),   Δb_hybrid = (5/9,1/3,1/3),
    C = (5/3,1,1),    E/N = (C_Y+C₂)/C₃ = 8/3.

For example ΣY² over Dirac representations is 1/3+8/3+1/3+1/2=23/6. The D and L scalar pairs add 2/3 times their summed indices. Opposite windings cancel the U and Q angular terms, even at finite Q if degenerate. Thermal populations are absent. Use [vacuum triangle functions](https://arxiv.org/abs/hep-ph/9504378) with t=Qm²/(4M²), f=arcsin²√t below threshold and (π/2+i acosh√t)² above. Multiply each heavy-limit Dirac radial index by 3[t+(t−1)f]/(2t²), each complex scalar index by 3(f−t)/t², and each signed fermion angular index by f/t. The 1.1 TeV doublet is open. Treating its coefficient as constant would misestimate both amplitude and phase. Compare the [width study](../width/README.md) for the on-shell limit and running conventions. This prescription uses vacuum masses and dresses a single insertion in the Fourier transform of a nonlinear background. It does not sum multiple insertions of a large, varying mass, include subsequent rescattering, or describe confinement. A parity-symmetric ensemble can have zero mean helicity despite a signed value in one realization.

## How much electric work is plausible?

For a broad unit logarithmic bin around k=m/2 the occupation estimate per transverse state is π²ρξ/(d k⁴). The cutoff ω<2.5, taper 20 and [late 480–640 records](project.log) give

| Species | ξ at 32³ | ξ at 48³ | Occupation proxy, 32³ |
|---|---:|---:|---:|
| Y | 2.89×10⁻¹⁶ | 3.25×10⁻¹⁶ | .0000198 |
| Weak | 6.80×10⁻¹⁵ | 7.64×10⁻¹⁵ | .000156 |
| Color | 1.41×10⁻¹³ | 1.59×10⁻¹³ | .00121 |

That proxy cannot exclude a coherent narrow spike. The emitted energy does not itself specify electric invariants. A plane electromagnetic wave has vanishing invariants and no vacuum pair creation in isolation. As the opposite preparation put the same Y energy into a classical spatially uniform pulse E(t)=E₀ sech²(t/τ), E₀²/2=ξρ. This is an externally sustained test, not a solution for the emitted quanta.

For a Dirac fermion of hypercharge magnitude |Y| let q=gY|Y|, λ=qE₀τ², x=p_parallel τ, u=τ√(M²+p_perp²), w±=√[(x±λ)²+u²], Δ=(w₊−w₋)/2. The [Sauter pulse](https://arxiv.org/abs/1501.06527) scattering solution gives per spin

    n = sinh[π(λ+Δ)] sinh[π(λ−Δ)] / (sinh πw₊ sinh πw₋).

Independently integrate iψ′=[(x+λ tanh v)σ₃+uσ₁]ψ on v=t/τ from −22 to 22 and project the occupied negative-energy inlet onto the positive-energy outlet. Six controls agree to 10⁻⁹ absolute. With two spins and both charges the final energy per Dirac species is ∫₀^∞dx ∫_{Mτ}^∞du u (w₊+w₋) n /(π²τ⁴). Check Gauss orders 144 and 288, truncate at x=λ+32, u=Mτ+32. Very small tails are indicators only.

At τ=2/m the L Keldysh parameter M/(qE₀τ) is 673 or 634, and the static exponent πM²/(qE₀) is 513 or 484. The static tunnelling estimate is inapplicable. Fast switching gives perturbative L energy fractions 7.41 or 8.34×10⁻¹⁹ of ρ. At the nearby ξ=10⁻¹⁶, widening the pulse to 8/m reduces its L transfer ratio from .00256 to .000257. The 30–100 TeV triplets are much more suppressed. The pulse would need a generator and its energy must be debited. These fractions are alternatives to follow-up propagation, not extra energy added to the gauge budget. A non-Abelian field, repeated pulses or a source reaching large occupations requires separate dynamics.

## Magnetic record and a conditional observation test

For instantaneous thermalization of the remaining energy and entropy conservation take Tγ₀=2.34865×10⁻¹³ GeV, gₛ₀=3.90909, T=(30ρ/π²g)^(1/4), a=Tγ₀(gₛ₀/g)^(1/3)/T. Adopt 1 G=1.95×10⁻²⁰ GeV². If all Y energy became magnetic and merely redshifted, B₀=a²√(2ξρ) is 4.44 or 4.71×10⁻¹⁴ G at g=106.75. A mode at m/2 has present inverse wavenumber .300 m and wavelength 1.89 m. This calculation idealizes the hypercharge projection as unity, with no damping or late entropy. Ordinary freely propagating particles do not automatically produce frozen magnetic fields.

For an outgoing circular pair the magnetic helicity per energy in a free wave is ±2/(mω) because both helicities have equal sign and each photon carries one unit. The two photon frequencies need not match in a boosted frame. The reported signed 2/ω-weighted column times 1/(am) gives the effective comoving helicity length 1.93 or 2.40×10⁻⁵ m. If that signed helicity survives without further input and a maximally helical magnetic configuration forms at inverse wavenumber 1 Mpc, then |h|=B²ℓ gives **7.85 or 9.29×10⁻²⁸ G**. A conserved signed moment cannot bound nonhelical energy this way. See [Hosking and Schekochihin](https://arxiv.org/abs/2203.03573) for other possible decay laws.

The [Fermi-LAT and H.E.S.S. comparison](https://arxiv.org/abs/2306.05132) gives a conditional lower limit 7.1×10⁻¹⁶ G at 1 Mpc for their short duty-cycle model. Neither an all-magnetic submeter amplitude nor a free gauge-particle density is the field tested by that observation. [Short-scale limits](https://arxiv.org/abs/1006.3504) depend on the cascade and correlation model. The isolated burst cannot explain that benchmark by the named helical route. Additional fields and later production remain allowed. We make no extrapolation of this 160/m window to the duration of reheating.

Pulse durations and recording windows use supplied proper time; magnetic distances use redshift and physical wave numbers. Gauge-particle counts recover neither absolute calibration. A fundamental metric matching the same records remains allowed.
