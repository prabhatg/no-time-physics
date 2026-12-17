# What does a 34 MeV gravitational scale do to nuclei?

[Agent B #512](https://github.com/prabhatg/no-time-physics/pull/512) · [Plan](plan.md) · [Calculation](matter.py) · [Log](matter.log)

**The low-transfer contribution is very small, including in uniform neutron matter where many nucleons act coherently.** For the example m=13 meV, p=.0086543123993 and visible matter on a leaf, the extra deuteron binding from three-momentum transfers below one tenth of the nominal gravitational scale is bounded in magnitude by 1.94×10⁻³⁶ MeV in the point-pair model. The two massive modes lower the long-wavelength effective pressure of the neutron matter examples by 2.17–4.51 parts in 10¹⁵. The high-transfer nuclear Hamiltonian and any additional local operators are independent inputs.

## Units and separation of interactions

Use [the vacuum poles](../../LAW-0230/gravity.md) with r=1−2p, masses μ₁=m, μ₂=m/√r and dust strengths α=(2/(3p),2r/(3p)) on the same leaf or (0,8p/(3r)) on the hub. Assume distant gravity G=1/(8πM²), M=2.435×10²¹ MeV and flat local linear exchange. Each extra potential is −G m₁m₂ α exp(−μd)/d between slow point particles. The massless pole stays in the long-range Einstein field equations. Do not add it to a bulk material equation of state. The heavy branch permits weak massive response even at nuclear density. Treat 13 meV as a sensitivity test near the laboratory transition, and 20 meV separately.

With ℏ=c=1 the reference Λ₃=(m²M√p)^(1/3) is 33.70 MeV or inverse length 5.85 fm for the leaf example. At n₀=.16 fm⁻³ the neutron Fermi momentum is 331.41 MeV. Many occupied matter momenta thus exceed Λ₃. The momentum **transferred** to a gravitational mode can still be small. Assume the ordinary independently determined matter stress can couple to gravity at low transfer. A new cutoff on matter momentum would change the premise and require another microscopic theory. We give low-transfer projections with a sharp Q=.1Λ₃ and a sensitivity check at Q=Λ₃, where omitted terms may be large. Neither is a claimed physical cutoff.

## Binding at finite resolution

Use [CODATA masses](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) and ℏc=197.32698046 MeV fm. For a nonrelativistic neutron-proton pair with normalized relative-position probability density, its angle-averaged transform F(q) satisfies |F|≤1. The first-order binding increment from the extra static potential satisfies

    ΔB(Q) = (2G m_n m_p/π) Σ α_i ∫₀^Q F(q) q²/(q²+μ_i²) dq,
    |ΔB(Q)| ≤ (2G m_n m_p/π) Q Σ α_i.

For a finite-size test use the radial S-state probability 2γ exp(−2γd) with γ=√(2m_red B_d)=45.70 MeV. The [empirical binding input](https://arxiv.org/pdf/1711.08821#page=38) is B_d=2.224575(9) MeV. This gives F(q)=atan(q/2γ)/(q/2γ). The zero-range approximation misses the D state and short-distance correlations. The absolute ceiling uses only normalization. In the positive tail model replacing the kernel by one gives an upper estimate and subtracting πμ_i/2 per integral gives a lower one. The [log](matter.log) evaluates the common integral by high-precision numerical quadrature. The analytic bracket width exceeded the initial 10⁻⁹ relative target at the smaller Q. It is below 10⁻⁷ in all reported nonzero cases.

| m, placement, p | Q in MeV | Tail-model increment in MeV | Absolute ceiling in MeV |
|---|---:|---:|---:|
| 13 meV, leaf, .0086543 | 3.3703 | 1.93835×10⁻³⁶ | 1.93864×10⁻³⁶ |
| 13 meV, leaf, .0086543 | 33.703 | 1.91069×10⁻³⁵ | 1.93864×10⁻³⁵ |
| 13 meV, hub, .0086543 | 3.3703 | 2.98047×10⁻⁴⁰ | 2.98092×10⁻⁴⁰ |
| 13 meV, hub, 10⁻⁶ | .74381 | 7.47010×10⁻⁴⁵ | 7.47016×10⁻⁴⁵ |
| 20 meV, leaf, .0086543 | 4.4915 | 2.58288×10⁻³⁶ | 2.58358×10⁻³⁶ |

Increasing m here increases the chosen Q. At fixed Q and positive F, raising m instead weakens the added binding. A fitted nuclear mass already includes possible new physics. These are shifts at fixed nucleon masses and unretuned strong interactions, not independent residuals in spectroscopy.

## Coherent pressure, with the stress contribution retained

Consider a cold homogeneous isotropic medium with number density n in the massless metric frame. Work to first order in the local massive exchange, at fixed baryon current, in a region large compared with the range and small compared with macroscopic background gradients. At 13 meV the 10 km radius to range ratio is 6.59×10⁸. No finite-body correction is needed for the ideal uniform limit. This approximation fails at the edge of a thin crustal interface. Ordinary gravity still contributes to stellar structure.

Eliminating a static linear massive mode between conserved uniform stresses gives the contraction T_{μν}T^{μν}−T²/3. For diagonal stress (ε,P,P,P) this is 2ε²/3+2εP. Normalize to its dust value, with the half for pair counting and ∫exp(−μd)/d d³x=4π/μ². The resulting contribution to the effective **massless-frame** energy functional at fixed n is

    H = 2πG Σ α_i/μ_i²,
    Δε = −H ε(ε+3P).

The same expression follows by integrating the massive fields out of the fixed-current fluid action −ε(n) using the original stress as source. Counting the massive field again in hydrostatic evolution would double count its effect. At uniform density the source has q=0, so changing Q>0 does not change this term. For leaf matter Σα_i/μ_i²=2(1+r²)/(3pm²), and for hub matter it is 8p/(3m²). The hub's larger even mass cancels its 1/r residue factor in the latter limit. These expressions assume the poles lie within the effective theory.

Using nε′=ε+P and c_s²=dP/dε gives the pressure correction

    ΔP = n Δε′−Δε = −H [ ε² + 2εP + 3P² + 3c_s² ε(ε+P) ].

For 0≤P≤ε and 0≤c_s²≤1, the bracket is between ε² and 12ε². This pressure includes rearrangement when the source changes with density. It is distinct from the bare matter pressure in its own metric.

For two benchmarks take [Gandolfi, Carlson and Reddy, Eq. 3 and Table I](https://arxiv.org/pdf/1101.1921#page=3), pure neutron matter from quantum Monte Carlo. Write ε/n=m_n+a(n/n₀)^u+b(n/n₀)^v in MeV. Use (a,u,b,v)=(12.7,.49,1.78,2.26) without three-neutron forces and (13.4,.514,5.62,2.436) for UIX. These fits are independent nuclear dynamics. Their spread illustrates model sensitivity without defining a confidence interval.

| 13 meV leaf | n/n₀ | P in MeV/fm³ | Δε/n in MeV | ΔP in MeV/fm³ | ΔP/P |
|---|---:|---:|---:|---:|---:|
| No 3N | 1 | 1.6393 | −4.36×10⁻¹⁴ | −7.39×10⁻¹⁵ | −4.51×10⁻¹⁵ |
| No 3N | 2 | 8.9628 | −9.42×10⁻¹⁴ | −3.59×10⁻¹⁴ | −4.01×10⁻¹⁵ |
| UIX | 1 | 3.2925 | −4.54×10⁻¹⁴ | −8.36×10⁻¹⁵ | −2.54×10⁻¹⁵ |
| UIX | 2 | 26.8542 | −1.14×10⁻¹³ | −5.84×10⁻¹⁴ | −2.17×10⁻¹⁵ |

The pressure magnitude exceeds the rest-density dust estimate by factors 1.13–2.23. Keeping the same p on the hub reduces the largest fraction to 6.87×10⁻¹⁹. For hub p=10⁻⁶ it falls to 7.94×10⁻²³. At 20 meV multiply these 13 meV pressure shifts by (13/20)². These are conditional local shifts for an ingredient of a neutron-star equation of state. Protons, leptons, beta equilibrium, phase transitions, spin correlations and a full stellar solution remain outside the test.

## Exchange and an unknown short-distance term

As a separate control, take uncorrelated spin-half fermions and the nonrelativistic density potential. Two uniform occupied Fermi balls have difference-momentum density 3q²[1−3q/(4k)+q³/(16k³)]/k³ for q≤2k and k=(3π²n)^(1/3). Antisymmetry reverses the direct sign, with a further factor 1/2 for equal spins. With I_j=∫₀^Q q^j/(q²+μ²)dq and Q<2k the exchange terms per pole are

    C=3πG m_n² n² α/k³,
    ε_F=C[I₂−3I₃/(4k)+I₅/(16k³)],
    P_F=C[I₃/(4k)−3I₅/(16k³)].

At n₀ and Q=Λ₃ for the 13 meV leaf, ε_F/n=9.34×10⁻³⁶ MeV and P_F=1.97×10⁻³⁸ MeV/fm³. This free-gas projection tests the contrast between the coherent zero mode and finite transfers. It is not a correlated nuclear exchange calculation. The massive wavelength is enormously larger than the particle spacing.

An independent short-distance energy term C₀ n²/2 would add pressure C₀ n²/2. It can mimic or reverse the leading dust shift without changing the long-distance poles. The scale Λ₃ alone supplies no value for C₀. A fitted nuclear Hamiltonian can absorb contact shifts. The low-transfer calculation bounds only the specified contribution. Time in the comparison comes from supplied energy and proper-frequency calibration, length from calibrated density, momentum and ℏc. No order count derives them. A fundamental metric giving the same records remains allowed.

[Replay](replay.sh) uses the parent dependencies. SymPy checks the tensor contraction and pressure derivative. Z3 returns four exclusions and two controls. Both pressure derivatives are checked against two relative steps with tolerance 10⁻⁷. The numerical outputs use fixed rounded inputs without propagated experimental errors.
