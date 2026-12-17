# A charge bound on vacuum energy transfer

[Lean](Vacuum.lean) · [Arb and Z3](check.py) · [Numbers](check.log) · [Independent massive-current test](portal/README.md) · [Changing thermal network](network/README.md)

## What the extra fermion changes

The [empty gauge calculation](dynamics.md) deliberately has no charges. Now add one exactly massless vectorlike Dirac field of charge e between .3 and 1, with the same axial coupling of the rolling field to a single Abelian field strength. The vector gauge anomaly cancels. Chiral charge does not. The anomaly and the work involve the **same signed electric–magnetic correlation**. Choose the axial sign so that the anomaly contribution j=e²⟨E·B⟩/(2π²) and work transferred from φ is α v j, v=φ̇ and α=2π²/(e² f). Reversing orientation changes the corresponding signs together. See [Domcke and Mukaida](https://arxiv.org/abs/1806.08769) on simultaneous gauge and fermion production and [Domcke, Ema and Mukaida](https://arxiv.org/abs/1910.01205) on the massive problem. We test a finite-duration consequence of those equations. No claim of literature priority.

Let n be signed physical axial density. Average over a periodic volume, assume zero net axial flux, homogeneous φ, expanding FLRW and total received sector density ρ with mean pressure P≥0. Include in ρ any radiation to which the sector transfers energy. Take initially n=ρ=0. R is an optional signed removal rate, set to zero in the main bound. Assume the averaged balance laws

    v̇+3Hv = −V_φ−αj,     ṅ+3Hn = j−R,
    ρ̇+3H(ρ+P) = α v j.

The total matter energy φ̇²/2+V+ρ never increases, starting at most A. No other pump, negative subtraction reservoir, initially populated charge, nonperturbative axial breaking, gravitational anomaly source or inflaton gradients are included. Vacuum polarization must be absorbed consistently into the couplings and stress. These assumptions are strong. In particular the regulated, charge-free calculation is not a solution of this charged theory.

## Eliminate the fast field before bounding anything

Set w=v+αn, so ẇ+3Hw=−V_φ−αR. With B=αwn−α²n²/2 the exact local work identity is

    α v j = Ḃ+3HB + α[(3Hw+V_φ)n+wR] − (3/2)Hα²n².

[Vacuum.boundary](Vacuum.lean) verifies the polynomial identity after substitution. The correction has favorable sign even if j changes sign arbitrarily often. Integrate to a first hit using weight ω=(a/a_hit)³. Since ∫3Hω dt≤1, P≥0 and the initial boundary term vanishes, any abundance of work reversals is allowed. A bound on |n| suffices. No Ohmic law, field coherence time or choice of a Schwinger rate enters this step.

## Conditional fermion capacity

Assume local, approximately uniform magnetic cells, the positive excitation spectrum of a massless Dirac gas and a kinetic axial number counted relative to the same vacuum as in the anomaly equation. This last identification needs checking for a spatially varying field with spectral asymmetry. Count both particle and hole excitations with occupancy at most one. Below energy L the transverse degeneracy is |eB_mag|/(2π) per area, longitudinal momenta have density at most L/π per length, and there are at most 1+L²/(2|eB_mag|) Landau indices. Overcount all levels with two spins and both signs. States above L cost at least L each. Thus

    |n| ≤ (2 e ⟨|B_mag|⟩ L + L³)/π² + ρ/L ≤ C ρ^(3/4),
    C = 1+(1+2√2)/π² < 1.4.

Use L=ρ^(1/4), magnetic energy ≤ρ and Cauchy. The zero-field case follows by the free-state count. This permits uneven field amplitudes under the cell assumption. Pauli exclusion alone does not prove a general interacting gauge-background density-of-states inequality. Boundary, zero-mode, vacuum and chirality-coherence effects outside this closure are decisive possible counterexamples.

## First-hit result

Let G=A^(1/4)=1500 GeV. At first hit ρ=z⁴A every earlier |n|≤C z³G³. Put d=αG, W=√2+dC so that |w|≤WG². The hilltop implies q²≤2 and |V_φ|≤3A/M. For duration t and dimensionless integrated loss J=∫ω|R|dt/G³ the identity yields

    z⁴ ≤ d C (2W + 3G²t/M) z³ + d W J.

For J=0 and z>0 simply cancel z³. The pressure and first-hit steps are in [Lean](Vacuum.log). The integration and density-of-states assumptions are analytic. [Arb](check.log) encloses the coefficients at 128 and 192 bits at the largest duration t=5200/m, with e=.3. The upper bound decreases with f and e. At the smallest f/M=.0025 the ceiling on ρ/A is **2.20×10⁻²⁷** after outward rounding. At .01 it is **8.58×10⁻³⁰**. The 170 GeV benchmark needs .005794. Even the deliberately looser rational test needs J>63 million to reach .0057 at the most favorable coupling. A witness for J in the relaxed inequality tests the logical limit of the bound. It supplies no model of chirality loss.

This is a conditional obstruction to converting a vacuum burst to radiation with a massless charged mediator. It is independent of the [one-sign patch test](portal/README.md), which treats massive particles with a constitutive current floor. The two results do not exclude all intermediate masses, weak charges or quantum states.

## Escape by changing the action

With two independent vectors consider a drive proportional to X₁X̃₁−X₂X̃₂ instead. Give two vectorlike Dirac species charges e(1,1) and e(1,−1). Write x=⟨E₁·B₁⟩, y=⟨E₂·B₂⟩ and 2z=⟨E₁·B₂+E₂·B₁⟩. Their anomaly rows are x+y±2z. Neither linear combination spans the driven x−y. Equal opposite helicities x=−y with vanishing cross term can give both zero anomaly and finite work. This implements the charge geometry suggested by [LAW-0249](../LAW-0249/transport.md). A new independent (1,0) massless charge closes that null direction. In the basis X₁±X₂ the drive is mixed and each fermion couples to a different combination. Electric pair production can still damp both. Z3 verifies only the rank witness and counterexample. Missing are stability against asymmetric fluctuations, full conductivity, light relics and a visible portal. The proposed diagnostic is simultaneous opposite helicities, vanishing mean anomaly and nonzero current noise, tested against the single-vector charge bound with identical initial energy.

## A separate attack on the thermal bound

The [network reviewer](network/README.md) replaced the earlier reversal count by a path integral of the moving equilibrium in the inverse susceptibility metric. For charge-aligned drive this bounds stored error plus twice the generated entropy even with switching passive rates. The previous failed hot path yields less than 1.82×10⁻⁹ of final hot entropy in the tested interpolation and stresses. A switched two-charge rival beats a scalar 16-cycle ceiling by a factor 30.4, using a bank of 1,024 prescribed directions at each extremum per the stated construction. These controls require independent resources. The calculation uses the older thermal preparation and a quadratic free energy. It supplies no missing vacuum bath.
