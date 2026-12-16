# A finite chord can cancel the massive modes, but the apparatus is costly

[Pre-score design](plan.md) · [Deterministic evaluator](free.py) · [Outputs](free.log)

**Independent physical challenge.** The investigator requested a finite dust ball and sums of timelike and null focusing. I used the [parent pole residues](../../LAW-0231/sky/README.md) and developed a radial integration rule. Work in the 3+1 stationary linear approximation with −+++ signature and c=ℏ=μ=1. The receiver is on L. Its equipment may exchange light among itself. The ball is a separate, electromagnetically transparent dust population on either outer site. Its rest density is constant inside radius 1 and zero outside, C=GM=10⁻⁷. No source clock, callback, transponder or drive. The background generator supplies center, clock, spacings, alignment, rest preparation and established fields. Actual optical access through matter remains an assumption.

## Matched windows

Set g₀₀=−1−2Φ and gᵢⱼ=(1−2Ψ)δᵢⱼ in scalar coordinates. The potentials are Φ=V+4Y/3 and Ψ=V+2Y/3, with V the Newton potential and Y all massive terms including signed residues. Pure linear coordinate derivatives drop out of curvature. For the ball V′/r=C and the unit residue Yukawa solution matching the decaying exterior is

    Yₘ = −3 C [1−(1+m) exp(−m) sinh(mr)/(mr)]/m².

Use the source at rest at zeroth order. Its stress is conserved at that order. Pressureless dust falls at first order, changing its density and hence its field at the next order. This is a short-time approximation, not a permanent supported sphere. A tidal scale up to 160C gives order 10⁻⁵ fractional displacements in time .8. Nonlinear screening, evolution and the history needed to prepare the field are not solved. The weak-field ball scale 160C is small compared to 1 and s. Tiny compactness alone cannot certify linear theory.

Measure on three axes, averaging both senses. By spherical symmetry every diameter gives the same expected signal. The slow channels release pairs at ±r and compare separation with initial rest separation over T=2L. D(r)=3Φ′(r)/r, inferred as 6 times the inward displacement per end divided by rT². At finite r this is a chord quantity, not a local Laplacian. Null rays launched parallel in the transported screen frame have first-order expansion change −∫Rₖₖ dz between −L and L with k⁰=1. The screen needs initial and final angular calibration. For central radial rays

    Rₖₖ = Δ(Φ+Ψ) + ∂zz(Ψ−Φ)
         = 2ΔV + 4Y″/3 + 4Y′/r.

Write angle brackets for the uniform mean over [0,L] and N for mean Rₖₖ. Since ⟨Y″⟩=Y′(L)/L, the massive terms cancel exactly in

    3N − 3⟨D⟩ − D(L) = 3 [V′(L)/L + ⟨V′/r⟩] = 6C = 8πGρ.

Only the last two equalities require uniform density. A thin shell outside the chord gives zero Newtonian radial derivative and a regular homogeneous Yukawa addition. The supplementary shell test at radius 1.5 with mass M changes same-site N by −8.469C, shifting the four-node corrected answer by only 5.6×10⁻⁹ fractionally. This estimator cannot determine exterior mass or the central density for arbitrary profiles. A static local point rule applied naively as 3N−4D(L) leaves 12[⟨Y′/r⟩−Y′(L)/L] for the ball.

## Finite probes and drift

At L=.4, use four Gauss–Legendre nodes plus the endpoint on each radial arm. The ideal pencil reconstruction has the following fractional biases.

| Source | Endpoint alone | Corrected | Corrected with finite beam and slow drift |
|---|---:|---:|---:|
| Same | −4.3130 | +1.16×10⁻⁸ | +.0062634 |
| Split | +.05046 | +1.77×10⁻¹⁰ | −.0000745 |
| Massless | 0 | 0 | +1.1×10⁻⁸ |

A circular incident bundle measures the disk average of expansion by the transverse divergence theorem. Under axial symmetry the change in relative angle of rays at opposite offsets ±b is −2Lb times this average N. The same relation holds after translation-invariant transverse Gaussian blurring. The extra sampling term at offset d inside the disk uses Y′(√(L²+d²))/√(L²+d²) in the integrated longitudinal derivative, and the displaced Laplacian along the chord. Use b=.01, per-axis RMS blur .003 and the unperturbed null paths. The calculation treats angular centroid transport, without deriving finite instrument tetrads or a wave detector. A broader constant blur matching the free diffraction width at the ends gives .00634 same-site bias as a sensitivity check. Width propagation is not modeled exactly. At b=.04 the same-site finite-width error rises to 7.53%. A relative gain change of only .000226 in N alone spends the whole same-site 1% allowance.

Numerical checks include a radial potential finite difference, 2/4/8 slow quadrature nodes, 12/16 optical integration nodes along chord and squared impact, a fixed seven-node Hermite rule per blur axis, and 8/16 step velocity Verlet integration for slow radial motion. Refining the trajectory and optical quadratures changes the displayed finite biases by under 10⁻⁷. The interior Taylor series is retained through order 40. Gaussian tails beyond the sphere at these widths are neglected. These are convergence checks on the surrogate, with no bound on omitted physics.

## Resource screen

For L=.4, let each error source alone spend .01×6C in RMS curvature error. These allowances cannot be claimed simultaneously as a 1% success probability. The required relative angular difference error is 1.6×10⁻¹¹. Independent Gaussian spots of RMS width w=.003 have minimum angular spread 1/(2wω) in the paraxial model. At ω=10⁵, the difference of the two mean angles needs 2.17×10¹⁶ detected photons per spot, costing 4.34×10²¹ per pair. Three axes and two propagation senses cost six pairs before losses, calibration and reading slow arms. Correlated photons could change this example. The carrier itself exceeds the [parent weak-case scattering ceiling](../../LAW-0231/cutoff/README.md) as a frequency. A single null frequency is not a collision energy. All invariant energies and absorption physics would need separate checks.

Reserve a total instrument gravity budget G M_lab=.001 C b a²/160=5.625×10⁻²⁰ with resolved equipment radius a=.003. This caps the chosen estimate 160G M_lab/a² at .001 C b outside resolved bodies. It is a conservative design allocation, not a bound on internal fields or dust particle encounters. Allocate 1/64 to each marker mass m, with 30 radial markers plus central and end equipment sharing the pool. Photon energy must fit remaining capacity. For free markers [x(0),x(T)]=iT/m gives larger endpoint RMS ≥√(T/(2m)). Use independently optimized symmetric endpoint packets, ideal known initial means and relative arm RMS √(T/m). Comparing to the common displacement allowance 1.90×10⁻¹¹ screens localization. The angular baseline uses a conservative 2√(T/m)/T proxy. Actual opening measurements also disturb the packets.

| G at fixed C | Packet RMS / allowance | Six optical pairs / lab capacity | Unbalanced drift / allowance |
|---|---:|---:|---:|
| 10⁻¹² | 1.59×10¹⁵ | 4.63×10²⁹ | 2.08×10⁴¹ |
| 10⁻³⁰ | 1.59×10⁶ | 4.63×10¹¹ | 2.08×10²³ |
| 10⁻⁵⁰ | .000159 | 4.63×10⁻⁹ | 2083 |
| 10⁻⁶⁰ | 1.59×10⁻⁹ | 4.63×10⁻¹⁹ | 2.08×10⁻⁷ |

Each directed pulse transfers momentum E, giving possible displacement ET/m over T. Equal opposite pulses must balance on each platform or be compensated locally. Global zero momentum is insufficient. At 10⁻⁵⁰ balancing the mean leaves Poisson momentum RMS √(2N_ph)ω, giving velocity RMS 1.48×10⁻⁵ times the angular allowance in the pair model. A balancing beam can cost extra energy and increase noise. At the larger G entries formal nonrelativistic ratios far above unity indicate a failed premise. Changing G while keeping C fixed increases all available rest masses. No viable autonomous instrument follows even from the best rows. A freely falling receiver still needs aligned phase-space preparation, inertial angular references, readout pulses, energy storage, memory, cooling, and causal delivery of measurements after the endpoint. Absent channels must count as unresolved.

Both timing and arm dimensions are background inputs in this audit. The dimensionless cancellation does not select an underlying duration or distance law. A fundamental metric with identical records survives.

Run `bash replay.sh` with the parent Python and NumPy versions.
