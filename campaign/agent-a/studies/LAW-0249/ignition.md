# Can an empty bath get hot?

[Calculations](cert.py) · [Lean](Current.lean) · [Thermal histories](events.log) · [Saturation protocol](extension.md)

## A mathematical ambiguity with a physical consequence

In the balanced rival Υ=Λ/f²=kT³/(2f²) with k=18(.0335)⁵. At low temperatures use the experimental model's ideal radiation continuation ρ=c_r T⁴, c_r=10.75π²/30. Its energy equation reads

    ρ̇+4Hρ = kT³ φ̇²/(2f²).

The empty solution remains empty. For positive T one can divide by T³, yielding Ṫ+HT=kφ̇²/(8c_r f²). Continuing this latter equation to T=0 gives another solution of the original energy equation. One may even delay the start on the empty solution and then follow the positive branch, since ρ̇ is still zero at the join. Both scalar momenta remain continuous. The energy equation has a ρ^(3/4) term and fails local Lipschitz continuity there. [Lean](Current.log) verifies the two energy identities. The mathematical branch ambiguity does not create thermal particles.

Heating from a positive 1 GeV seed gives a continuous example of the pathology. The effective temperature falls to about 9.21×10⁻¹¹ GeV and |φ̇|/(fT) peaks near 563, over 5,600 times the .1 cutoff. At T>130 GeV the ratio looks harmless, at most about .0017 on the sampled passage. Inspecting only the hot segment would conceal the violation. The thermal diffusion law has no demonstrated validity before electroweak restoration, at this bias, or in a bath far from equilibrium.

A conditional non-ignition test avoids a singular division. If the drive is within .1T or dissipation saturates at that power, the source is at most k(.1)²T⁵/2. At T≤10⁻⁷ GeV, H≥10⁻¹⁵ GeV, c_r≥3.5, and k≤21(.0335)⁵, the source is below .032 of 4Hρ. A trajectory in this region cannot leave upwards as long as these assumptions hold. [Arb and Z3](cert.log) check the constants and boundary sign. In a separate numerical control multiply Υ by 1/[1+(φ̇/(.1 f T))²]. This limits power, without claiming a microscopic saturation curve. A second illustrative control suppresses the rate by exp[.83(T/GeV−160)] below 160 GeV. Both remain cold through the simulated interval. Neither excludes nonequilibrium gauge production.

## A zero-temperature test of the action

As an exploratory completion consider the tree interaction φ(g² W W̃−g′² B B̃)/(32π²f), setting the relative sign to cancel the photon diagonal in the broken phase. See [photophobic ALPs](https://arxiv.org/abs/1805.06538) and [mixed gauge production](https://arxiv.org/abs/2202.08857). This tests one vertex. It does not realize both thermal channels. For a homogeneous, slowly varying local velocity let D=±φ̇/(8π²f). In the transverse photon/Z basis the physical frequency-squared matrix in a local vacuum patch has entries

    p²,    D p g g′,
    D p g g′,    p² + m_Z² + D p (g²−g′²).

Its determinant for either helicity is

    p²[(p+D(g²−g′²)/2)²+m_Z²−D²(g²+g′²)²/4].

Thus even mixing leaves both eigenvalues nonnegative below |φ̇|/f=16π²m_Z/(g²+g′²). Similarly charged W modes require 16π²m_W/g². These are tree linear instability thresholds, not decay rates. With g=.65, g′=.36 and [rounded vacuum masses](https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf) they are 26,082 and 30,039 GeV. For total positive minimally coupled matter energy ≤1.00005 A and f≥250,000 GeV, |φ̇|/f≤12.729 GeV. The instantaneous tachyonic channel is shut by a factor above 2,000. This uses fixed vacuum symmetry breaking. Longitudinal, loop, non-adiabatic and thermal phenomena are outside that determinant test. The result is independent of the R² trace mass for this energy cap.

**Alternative with a photon coupling.** Keeping only W W̃ gives a nonzero photon diagonal. A helicity can have p²−p |g_φγ φ̇|<0 in vacuum. That same vertex gives g_φγ≈1.256×10⁻⁹ GeV⁻¹ at f=10⁶ GeV, 21.66 times the [CAST 95% limit](https://arxiv.org/abs/2406.16840) for a standard freely escaping light pseudoscalar. The vacuum inflaton mass √6 H₀≈1.31 meV lies in the quoted range. This is a conditional benchmark on the rolling field, distinct from the 5 meV gravitational scalar. Loop and independent matter couplings require a full recast.

**Conditional conducting phase.** In the simple overdamped Ohmic approximation without fluid flow, the logarithmic growth rate of a comoving helical mode is at most (p |g_φγ φ̇|−p²)/σ ≤ g_φγ² φ̇²/(4σ). Suppose matter conservation gives ρ̇=−3H(ρ+P), ρ+P≥φ̇², H/H₀≥√(ρ/A)/2 and the interval starts with ρ≤A. Then ∫φ̇²dt≤4A/(3H₀) by differentiating √(ρ/A). [Lean](Current.lean) checks the square and local energy inequality. At the CAST ceiling, T≥130 GeV and σ/T≥50 this permits at most 1.638 e-folds of amplitude. Choosing 10 or 100 gives 8.19 or .819. These are conductivity stresses, not measured σ or a bound on every electroweak mode. See [early-Universe transport](https://arxiv.org/abs/astro-ph/9704214). A hidden vector avoids the solar bound but needs an independent, rapid route into visible heat and must survive plasma backreaction.
