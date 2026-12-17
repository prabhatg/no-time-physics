# How fast can the L shell annihilate into light fermions?

**At the fine 640 handoff, after 160/m less than .0275% of the unblocked L-channel energy can have reached light fermions by the tested gauge process.** An explicit finite-occupation calculation gives .0194%. The sink has zero initial energy and absorbs everything offered. The clock for this test is microscopic. Even 4800/m costs only 2.15×10⁻⁷ initial Hubble times. Slow annihilation on the field timescale is compatible with fast thermalization on a cosmological timescale.

[Design](design.md) · [Extension](extension.md) · [Equations in code](shell.py) · [Results](shell.log). Run bash replay.sh. The [optional extraction](reduce.py) reads the [parent spectra](../../LAW-0270/waves/README.md) to recover the supplied .bins files. Each stores p/m and the radial energy fraction with a header giving the total of radial and angular fractions before normalization. This analysis shares the parent's dephased massive interpretation. Its validity remains open.

## Launch without a visible bath

Use natural units, m=9059.320649 GeV, M=1100 GeV for the vectorlike L doublet and ρ=(1555848.307 GeV)⁴/2. Use the [hybrid vacuum width](../../LAW-0270/width/README.md) Γ_L=(3.2371238962×10⁻⁹ GeV)×.10766812212 for both Dirac components together. No stable abundance is imposed. For a radial bin with energy share R, dimensionless momentum k and Lorentz factor h=√(1+k²), its bare source of daughter particles plus antiparticles per volume per proper time is

    Sᵢ=2 Γ_L ρ R/(m h²).

One factor 1/h converts energy to count, the second time-dilates the decay. Uniform decay angle gives a uniform density in energy between E±=m(h±k b)/2, b=√(1−4M²/m²). At k=0 use a line. Denote the combined distribution by S(E), its integral by S, and ∫ E S(E) dE by P. Freeze the pump independently at each handoff. Even the full vacuum width times the longest duration is under 2×10⁻⁹. Field evolution and induced terms could change the pump much faster. The constant source is a diagnostic intervention, not an extrapolation of a given trajectory.

## Inclusive fermion sink in the unbroken gauge approximation

Take an isotropic, spin symmetric and charge symmetric shell with both doublet components equally populated. Retain only tree-level s-channel hypercharge and weak exchange into all massless SM Weyl fermions, using the parent couplings α_Y=.010753092239 and α₂=.031693633742. Neglect screening and final occupancy to give this channel free access to a sink. No incoming particles from that sink. The spin-averaged massive vector-current initial state with a single massless chiral final state has

    σ = C (1+2M²/s)/(24πs β),   β²=1−4M²/s.

This follows by reversing the massive final-state [QED pair cross section](https://www.staff.uni-mainz.de/jkopp/qft1-2016-material/lecture-notes.pdf#page=92), which exchanges β for 1/β by the phase-space to flux ratio, and halving the Dirac final-state rate. C sums squared couplings over final states and over the incoming antiparticle doublet index at fixed particle index. The SM hypercharge square sum is 10, and Y_L²=1/4. Twelve weak doublets contribute index 6 and the incident Casimir is 3/4. The interference trace vanishes within each final weak doublet. Hence C=2.5g_Y⁴+4.5g₂⁴. Multiplying by the invariant flux velocity sβ/(2EE′) and taking the target number per anti-component to be one quarter of the total yields

    K(E,E′)=C/(192π EE′) × ⟨1+2M²/s⟩,
    s=2(M²+EE′−pp′cos θ).

Averaging over cos θ replaces 2M²/s by M² atanh(z)/(z(M²+EE′)), z=pp′/(M²+EE′). K acts on the total L count. Loss of particles and antiparticles is balanced, and the transferred energy includes both. No second factor of two enters.

## A ceiling before solving the kinetic equations

Let n(E,t) denote number density per energy. For no initial particles, no redistribution and net injection at most S(E), n(E,t)≤S(E)t. Since s≥4M², K≤C/(128π EE′). Thus the cumulative energy in the sink divided by Pt obeys

    F(t) ≤ C S t²/(384π P) ∫ S(E)/E dE.

Each bin contributes Sᵢ ln(E+/E−)/(m k b), with limit 2Sᵢ/m. The original loose test used K≤C/(128π M²). Arb evaluates both bounds on the supplied decimals. No bound is asserted on scattering that repopulates a different E, gauge-boson final states, coherent currents, plasma instabilities or the total thermalization rate.

| Launch | Arb upper F at 160/m, rounded up | Earliest possible mt for F=.90, rounded down | Numerical F at 160/m | Numerical F at 4800/m |
|---|---:|---:|---:|---:|
| 48³, 640 | .000275 | 9155 | .000194 | .09052 |
| 32³, 640 | .000262 | 9389 | .000185 | .09007 |
| 48³, 1600 | .000189 | 11045 | .000133 | .07130 |
| 48³, 4800 | .000111 | 14429 | .0000784 | .05200 |

## Occupation and backreaction

Integrate the daughter source jointly in E and E′=mh−E by Gauss–Legendre angular quadrature. Deposit each endpoint linearly onto two neighboring energy nodes and symmetrize the joint matrix W. With eight spin, charge and weak states the shell capacity is Dᵢ=8 Δ(p³)/(6π²). For nᵢ=Dᵢ fᵢ the main calculation uses

    dnᵢ/dt=Σⱼ Wᵢⱼ(1−fᵢ−fⱼ)−nᵢ Σⱼ Kᵢⱼ nⱼ.

The first factor is (1−fᵢ)(1−fⱼ)−fᵢfⱼ, the stimulated inverse subtraction for a large parent occupation. This ignores spontaneous inverse production into an empty scalar mode. The factor is permitted to be negative. The control labelled emit drops the inverse term. Free drops the sink. At the faces f=0 and f=1 the vector field points inward. Evolution retains charge symmetry. The integrated net pump energy minus the sink equals the energy remaining in L to within 10⁻⁹ of Pt. The zero pump gives zero response. The separate ideal fast-removal reference has f→0, net injection Pt and F→1. Finite pump feedback never permits a loss above the bare source in this model.

At fine 640 and 4800/m elapsed, the net energy supplied is .7674 Pt, against .7447 with the sink off and .7762 without the inverse term. The peak cell occupation is .472. Doubling 192 energy nodes and 384 angle nodes changes integrated injection and transfer by <.00037 Pt and <.00012 Pt, respectively, at sampled times. Peak occupation changes by up to .023. The monochromatic zero mode is bin-width dependent and no pointwise continuum occupancy is inferred. The L-only energy-equivalent ideal sharing temperature uses 106.75 massless degrees and the net pump energy. It stays under 1.36 TeV in these samples, well below the inherited 15.24 TeV L thermal pole cutoff. The short-time sink result alone does not prepare that temperature. L-pair annihilation to two 30 TeV Q particles is kinematically possible only on the high-energy tail, omitted here along with scalar and gauge final states.

A coherent gauge field, elastic collisions and other radial products could accelerate redistribution. Inverse gauge reactions, medium screening and finite sink occupation can also matter. The outcome rejects identifying this one sink with immediate heating and leaves the large-time relic and late expansion open. Durations and lengths use the supplied mass and metric, with no exclusion of a record-equivalent fundamental metric.
