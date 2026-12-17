# Can the bulk A₁ phonon carry a gravitational trace in ZnO?

[B #524 · Bi₂Se₃, Bi₂Te₃ and mixed samples](bi.md)

[Design](plan.md) · [Precision extension](extra.md) · [Checks](checks.py) · [Outputs](checks.log) · [Lean](Polar.lean) · [Replay](replay.sh)

**The electrical boundary condition can extinguish the scalar line.** The nominal internal relaxation is already small in a short circuit. In an insulating bulk at timelike momentum the macroscopic field changes both the relevant frequency and the vertex. Two precise calibrations reproduce the same rounded static electrical and normal stiffness tables while giving zero and nonzero bulk strength. Both give an optical gap well above 20 meV.

This independent response audit received the proposal to use internal relaxation and the parent budget. The calibration is a published first-principles calculation at zero temperature. No new observations or phonon computation are claimed.

## Stress, charge and the electromagnetic boundary

Consider a gapped, nonmagnetic, nonconducting wurtzite crystal at equilibrium with zero macroscopic electric field. Use long wavelengths compared with the lattice, photon energies far below electronic transitions, and negligible damping. A small common dilation f changes each of the three normal strains by f. It transforms both the electronic and nuclear Hamiltonians. In material coordinates take the strain at fixed reduced lattice vectors from the conformal change in the matter metric. The force obtained by differentiating the binding energy includes the electronic contribution in the adiabatic approximation. A universal mass rescaling at fixed proper material cell gives no static signal. The following calculation assumes the affine drive acts at optical frequency, before macroscopic dimensions can relax. No independent scalar charge is assigned to a phonon.

By symmetry the drive is totally symmetric. Wurtzite ZnO has just one A₁ optical mode at Γ. The accompanying polar translation has vanishing total Born charge and zero restoring force by translation symmetry. A uniform force on the center of mass cannot excite the assumed internal mode. Nonzero projection requires differential force under dilation. Let u be the internal relative displacement, k its stiffness per volume, μ its reduced mass per volume, Z its polarization derivative, and g its force per unit dilation per volume. Use proper piezoelectric coefficients and electric flux through the material face, so merely transporting a background polarization under dilation is excluded. The [Wu–Vanderbilt–Hamann treatment](https://arxiv.org/pdf/cond-mat/0501548#page=12) uses the proper convention. Assume no bias or unscreened equilibrium surface field. For electric field E along the polar axis take the quadratic electric enthalpy density

    H = B̄ f²/2 + k u²/2 − g f u − E(t f + Z u) − K E²/2,
    D = −∂H/∂E = K E + t f + Z u.

Here B̄=2(C̄₁₁+C̄₁₂)+4C̄₁₃+C̄₃₃, K is the absolute electronic permittivity including vacuum, t=2ē₃₁+ē₃₃ and bars denote clamped ions. All elastic coefficients here are energy densities. The ionic dielectric contribution d=Z²/k uses **fixed strain**. The ionic piezoelectric change s=2(e₃₁−ē₃₁)+(e₃₃−ē₃₃)=Zg/k. At E=0 and modal frequency Ω_T²=k/μ the transition strength from the [parent budget](../../LAW-0242/spectrum.md) per volume is

    b_E/V = g²/k = s²/d.

Indeed a volume V gives matrix element Vg/√(2VμΩ_T) in natural units. Its square times 2/Ω_T has the stiffness normalization above. With several modes s²/d is only a lower bound by Cauchy. In coordinates with unit stiffness, Z=(1,0) and g=(1,0) or (1,1) give the same s,d but different strengths. A symmetry-forbidden Z or zero d needs its own test.

For zero variation of D add (t f + Z u)²/(2K) to the mechanical energy at zero E by Legendre transformation. This is a dynamical depolarizing field cost. Elimination of the internal coordinate gives

    Ω_L²/Ω_T² = 1 + d/K,
    b_D/V = (g−tZ/K)²/(k+Z²/K)
          = (s K−t d)²/[d K(K+d)]
          = s²/d + t²/K − (s+t)²/(K+d).

Neither e₃₃ alone nor the total hydrostatic piezoelectric coefficient determines the vertex. The scalar perturbs the complete lattice energy including electron-mediated forces. The field is gauge invariant, and the ideal dielectric term is quadratic about zero field. The extra force arises through matter polarization. Ignoring Born charge neutrality, reintroducing the field already in LO force constants, or also multiplying the oscillator by a putative electromagnetic scalar charge would change the calculation.

In source-free bulk Maxwell theory ∇·D=0 and curl E=−∂B/∂t give δD=0 for a longitudinal field. For transverse polarization along the optical axis and wave vector perpendicular to it, δD=ε_vac v² E with v=c_light |q|/ω. Thus replace K by K−ε_vac v² in the mode equation and vertex. A timelike incoming massive wave with v≈.001 is close to the zero-D limit even for this transverse orientation. In the transverse case the replacement is frequency dependent at fixed q. The script reports a fixed-v effective stiffness diagnostic. A polariton residue calculation would also differentiate the photon kernel with respect to ω, giving relative corrections of order v² away from any vertex cancellation. See [phonon polaritons and long-wavelength dielectric response](https://arxiv.org/abs/2505.03915). Finite surfaces, free carriers, oblique propagation, polariton leakage, bias, electrode motion and contact work require solving new boundary conditions. A subwavelength grain need not reproduce bulk D=0. Enforcing E=0 in the whole solid at this frequency is an extra control assumption. Corrections of order q², finite electronic frequency and anharmonicity matter near a null.

## Retrospective material check

Use the ZnO entries of Wu, Vanderbilt and Hamann, [Tables I, III–VI](https://arxiv.org/pdf/cond-mat/0501548#page=7) and [Tables VII and IX](https://arxiv.org/pdf/cond-mat/0501548#page=9). Electronic and total relative permittivities 5.12 and 10.27 give d=.045599 nF/m. The independent Born-charge expression 2(2.163 e)²/(cell volume × reduced mass × Ω_T²) gives .045600 with two ZnO pairs, a=3.197 Å, c=5.166 Å, approximate masses 65.38 u and 16 u, and TO frequency 390 cm⁻¹. These are related outputs of the same theory. Piezoelectric coefficients in C/m² give t=−.01, s=−.05. The large axial and basal ionic changes +2.03 and 2×(−1.04) almost cancel.

At printed centers the strength per volume is .05483 GPa at zero E and .01744 GPa at fixed D. Relative to the corresponding clamped dilational stiffness these are 3.74×10⁻⁵ and 1.19×10⁻⁵. The latter denominator includes t²/K. These are linear lattice budgets within the chosen low-energy subspace. No total microscopic inertia fraction follows without size, boundary and electronic spectra.

The normal elastic changes provide a holdout. With a=e₃₁−ē₃₁ and b=e₃₃−ē₃₃ the predicted relaxations for C₁₁+C₁₂, C₁₃, C₃₃ are (2a²,ab,b²)/d. Open-circuit stiffening relative to relaxed zero E uses (2e₃₁²,e₃₁e₃₃,e₃₃²)/(K+d). The two triples are (47.44,−46.30,90.37) and (9.87,−9.43,18.02) GPa against printed (47,−46,91) and (10,−9,18). All pass the 2 GPa tolerance on the compared projections. The rounded hydrostatic combinations alone would give 1465,1464,1466 GPa, too imprecise to resolve the tiny differences. The dielectric frequency prediction 552.35 cm⁻¹ is within 2% of calculated LO 548 but **incompatible with strict last-place rounding** of both frequencies and permittivities. Experimental entries in the same paper give 583.41 predicted from the experimental TO and dielectric values versus LO 574 or 579. These checks do not establish a halo-band resonance.

Allow each printed normal piezoelectric and dielectric coefficient ±.005 and each normal stiffness and C₆₆ ±.5 GPa. Z3 verifies .0087≤b_E/V≤.141 GPa for the electrical boxes alone. With all these static boxes, hexagonal C₁₁−C₁₂=2C₆₆ and unchanged C₆₆ on going to fixed D, two feasible assignments have the **same** dielectric pair. The chosen (e₃₁,e₃₃,ē₃₁,ē₃₃) values are explicit rational numbers in [checks.py](checks.py), with b_D/V=0 and .01064 GPa. The witnesses use only normal responses, without fitting independently rounded compliance, frequency, Born-charge, or shear-mode entries. This is a restricted precision ambiguity. An unrounded internal-strain tensor or a direct measurement of polar displacement induced by isotropic strain under controlled flux would challenge it.

## Event budget and independent emergence

At 20 meV neither ideal narrow A₁ line is on shell. For illustration only, tune the incoming rest mass separately to center the [parent flat kinetic band](../../LAW-0242/spectrum.md) on each nominal resonance. From the DFT density 5911 kg/m³, take the single-line optimistic kg-year count .00507607 × [(b/V)/(ρ_mass×5000²)] × (.020 eV/m)² with numerator and denominator in Pa. The zero-E 48.354 meV line gives 3.22×10⁻⁷ and the zero-D 68.483 meV estimate gives 5.11×10⁻⁸. This assumes infinitesimal linewidth, complete capture of primary conversions and perfect readout. Actual frequency uncertainties greatly exceed the halo bandwidth. A finite linewidth needs a spectral convolution. No claim is made for other excitations, realistic cooling, counts on detuned tails, or a background estimate. A click needs no reference phase. No common phase follows from these intensities.

The input clock enters through optical frequencies and Hamiltonian dynamics. Lengths and density use lattice constants and supplied electromagnetic propagation. A fundamental metric with the same records remains allowed. [Lean](Polar.lean) checks six algebraic implications. Z3 checks five exclusions and four witnesses. The dynamical reduction and applicability to the crystal remain analytical hypotheses. Run `bash replay.sh` with the parent environment or add `--skip-lean` to omit recompilation.
