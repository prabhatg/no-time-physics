# When a hot plasma looks denser than a cold star

This tests the **auxiliary** four-form action on the fixed μ=0 branch. The dynamical scalar repair in `../repairsky` has its own history. Neither the transfer functions below nor a rejection of this auxiliary model automatically transfer to it. Here K is positive and constant, signature is −+++, and Δ=ρ−3P denotes the negative of the matter trace. All predictions require a valid continuum description and a stable matter completion. Local failures of that completion elsewhere in this LAW remain failures.

## Expansion and the independent amplitude test

**Analytic reduction.** Let A=q^(1/4) a be the matter scale factor and a the Einstein scale factor. In flat FLRW their conformal time is common. Use the given stress E=qρ−K(q−1)²/2, Π=qP+K(q−1)²/2, q=1+Δ/(4K) and material conservation dρ/d ln A=−3(ρ+P). Along one adiabatic trajectory put s=dP/dρ. Then

- D=d ln a/d ln A=1+3(ρ+P)(1−3s)/(16Kq), H_g=q^(1/4) D H_γ.
- dE/dρ=qD and dΠ/dρ=q[s+(D−1)/3]. Thus the one-fluid propagation coefficient is c_eff²=[s+(D−1)/3]/D. It lies between s and 1/3 for 0≤s≤1/3, D≥1. This does not check independent relative entropy or microscopic modes.
- For Δ>0 put r=1−1/q, u=Δ/(8ρ), B=3(ρ+P)(1−3s)/(4Δ), so D=1+Br. With H_GR²=ρ/(3M²) at the same temperature and dilute gravity calibration,

  F=(H_γ/H_GR)²=(1−ur)/[√(1−r)(1+Br)²].

For strictly conformal radiation Δ=0 and s=1/3 identically, giving q=D=F=1. At fixed nonzero Δ with B≥1/2 and 0<u≤1/8, the sign of dF/dr is that of

N=1−2u−4B+(u+5B+2uB)r−3uB r².

N increases from negative to positive on [0,1]. F starts at one, dips and then diverges. One measured Einstein expansion rate can therefore correspond to a finite K. The derivative factor D matters even for a tiny fractional trace.

**Independent record.** The free tensor kinetic and gradient terms share coefficient M²a²/8=M²A²/(8√q) in conformal time. A high-frequency free wave has strain ∝1/a after removing geometric dilution. Relative to fixed local strain and a transverse electromagnetic distance referenced to A, the propagation-only gravitational wave distance is multiplied by (q_emit/q_obs)^(1/4). At q_obs=1 this breaks the finite-K expansion degeneracy. This comparison assumes slow variation over a period, no anisotropic stress, independently known emission, redshift, gain and geometry. A free source amplitude can exactly absorb it. The early plasma is opaque to photons, so these are theoretical transfer factors against a geometric reference. They are not standard siren observations. Compare the general distance formalism of [Belgacem et al.](https://arxiv.org/abs/1805.08731).

## Thermal challenge

**Numerical.** `thermal.py` integrates a zero chemical potential toy gas with photons and four electron/positron spin and charge states at m=.511 MeV. With x=p/T, z=m/T, y=√(x²+z²), f=1/(exp y+1), its massive contribution to (ρ,P,Δ,C,Q) integrates

(2T⁴/π²) x² f [y, x²/(3y), z²/y, y²(1−f), z²(1−f)] dx,

where C=dρ/d ln T, Q=dΔ/d ln T at fixed masses. Add the photon values π²T⁴(1,1/3,0,4,0)/15. Thermodynamics gives s=(ρ+P)/C, 1−3s=Q/C and B=3sQ/(4Δ). Quadratures and roots agree to 10⁻⁹ relative at two tolerances. See `thermal.log` for all eight temperatures.

- K^(1/4)=.23598627 MeV gives H_γ/H_GR=1 at 1 MeV, 1.312499 at 2 MeV. At 1 MeV the independent tensor distance multiplier is 1.415993.
- Requiring H within 1% of Einstein everywhere on this eight-point grid gives K^(1/4)≥2.233886 MeV. The 10 MeV row alone also permits .806025–.848942 MeV. Adding 1 MeV fails to remove this interval. The 2 MeV row accepts .348648–.366028 or ≥1.006302 MeV and removes it. The derivative test controls disconnected intervals, while the endpoints are numerical. The second-branch analysis was exploratory.
- This is a synthetic accuracy requirement. The calculation omits neutrinos, plasma corrections, other species, decoupling, reaction networks and abundance data. Compare the realistic thermal history in [Saikawa and Shirai](https://arxiv.org/abs/1803.01038).

**Formal high-temperature extrapolation of this gas.** Δ approaches m²T²/6 at leading order since the massless occupation integral of x f is π²/12. At fixed K, q grows as T², D approaches 3/2, E grows as T⁶, Π/E and c_eff² approach 1/3, and H_γ grows as T^(5/2). The expanding branch has no classical density ceiling in this gas. Its matter proper age to T→∞ is finite since d ln A approaches −d ln T. A postulated mean K per matter four-volume gives order K/H_γ⁴ counts in a local Hubble-sized spacetime cell, tending to zero. This limit cannot justify a smooth count reconstruction into the past. New physics, interactions or microscopic breakdown may intervene much earlier.

## Agent B's trace switch

**Literature inputs and conditional arithmetic.** For a cold pressureless reference 10¹⁸ kg/m³, ρ_star≈4.31013×10⁹ MeV⁴ using c=299792458 m/s, 1 MeV=1.602176634×10⁻¹³ J and ℏc≈1.9732698046×10⁻¹³ MeV m. Write b=ρ_star/(4K). Then q−1=bR with R=Δ/ρ_star. Actual stellar pressure reduces Δ at fixed ρ. This reference favors the cold switch.

| State | Δ/T⁴ input | R | K^(1/4) for q−1≤.01 |
|---|---:|---:|---:|
| Cold reference | — | 1 | ≥573 MeV |
| HotQCD peak near 204 MeV | 4.05 | 1.627 | ≥647 MeV |
| Standard Model near 160 GeV | .4 | 6.08×10¹⁰ | ≥285 GeV |

The QCD entry uses the normalized trace peak 4.05(15) of [HotQCD, p. 8](https://arxiv.org/pdf/1407.6387#page=8) for 2+1 flavors alone. This peak temperature differs from the chiral crossover temperature. The electroweak entry uses an illustrative rounded value from [Laine and Meyer, Fig. 3](https://arxiv.org/pdf/1503.04935#page=13), including QCD contributions. A broad sensitivity scan .2–.8 gives floors 239–338 GeV. These are equilibrium, vacuum-subtracted trace estimates. A new vacuum term V shifts q by V/K at fixed μ. Across either crossover an expansion prediction also needs the derivative of the trace and the full remaining plasma. The table tests q directly.

A monotone response in absolute trace already switches at least as strongly in these hot states as at the cold reference. Keeping q−1≤.01 at the illustrative electroweak point implies b≤1.64×10⁻¹³. This imposed tolerance is not measured. The prediction at b=1 is instead a formal electroweak tensor distance factor about 497 with a dilute observer, subject to the validity caveats above. A switch in Δ/ρ would be a different action. Dependence on thermal history, cancellation by other stresses or a separate dynamical response would require separate tests.

**Synthetic local Fisher information.** Two hypothetical log distance ratios with independent .01 Gaussian errors have derivatives d_i=R_i/[4(1+bR_i)] at fixed source physics. At b=0 the one-sided curvature Σd_i²/.01² is 2.312×10²⁴. Profiling one common additive log gain leaves (d₁−d₂)²/(2×.01²)=1.156×10²⁴. Independent gains leave zero. At b=1 the respective results are 865, 45 and zero. These numbers concern design sensitivity at fixed traces. They carry no empirical likelihood, prior or Bayesian evidence.

## Does the same q make dark matter?

**Analytic reduction.** Vacuum has q=1, E=Π=0 on this branch. There is no independent cold density here. Insert separately supplied cold material dust as a single dominant fluid in a separate epoch and write σ=ρ/(16K). Then q=1+4σ, E=ρ(1+7σ/2), Π=ρσ/2, w=σ/(2+7σ), c_eff²=σ/(1+7σ). At low density Newtonian balance c_eff² k_J²=ρ/(2M²) gives physical k_J²=8K/M². The synthetic thermal floor implies 2π/k_J≤2.139×10⁸ m for M=2.435×10²¹ MeV. This is a pressure scale in a supplied continuum. A fluid description down to that length needs independent justification.

For scalar perturbations in longitudinal gauge with zero Einstein anisotropic stress, write Φ for both Einstein potentials, N=ln a, z=k/(a k_J), k comoving. The linear Einstein barotrope equations (compare [Malik and Wands](https://arxiv.org/abs/0809.4944)) give

- d ln σ/dN=−3q/(1+7σ),
- Φ_NN+(5/2+3c_eff²−3w/2)Φ_N+[3z²/(2(1+7σ)(1+7σ/2))+3(c_eff²−w)]Φ=0.

The material temporal and spatial potentials are Ψ_γ=Φ+δq/(4q) and Φ_γ=Φ−δq/(4q). Their lensing mean remains Φ. The time constraint δE=−2M²[(k/a)²Φ+3H_g²(Φ_N+Φ)] gives

δq/(4q)=−[z²Φ+2σ(1+7σ/2)(Φ_N+Φ)]/[q(1+7σ)].

**Numerical.** Normalize infinitesimal initial Φ to unity, Φ_N=0, a=1. The actual amplitude must be small enough for linear density perturbations. At σ=10⁻⁶ and z=2 the initial material force potential has opposite sign to the lensing potential, with ratio −2.999958. After tenfold Einstein expansion the lensing transfer at initial z=.1,1,2,10 is .99711, .73281, .15641, −.08703. Einstein dust with matched initial potential and velocity has constant Φ. These are conditional transfer tests, without primordial spectra or galaxy data. Scale-dependent initial conditions or a different material stress could imitate suppression. At σ→0 with z fixed the potential solves the Bessel equation after factoring out v^(5/4), v=√(3/2) z. The order is 5/4. `growth.py` compares this limit to σ_initial=10⁻⁸ and checks two integration tolerances and dust conservation. The sign reversal is a pressure response, not a growing high-frequency instability.

## Audit

**Separate emergence checks.** Durations use matter proper time and a supplied temperature scale. Distances use metric propagation, strain calibration and a supplied mass scale. Neither is reconstructed from event counts. A fundamental metric with matched matter and count statistics remains possible for each.

Run `bash replay.sh` with the parent requirements. The three SHA files preserve the initial plan, exploratory extension and later review addition. SymPy checks exact identities. Z3 certifies the listed reduced polynomial queries in `checks.log` and `switch.log` (eight unsatisfiable counterexample queries and one satisfiable witness). The tensor check uses the calibrated transfer equation alone. The cosmological differential equations and their interpretation are analytic arguments, outside these certificates. Numerical replay tolerances are 10⁻⁷ relative or 10⁻¹² absolute with exact text and solver flags. Each script also applies its own assertions.
