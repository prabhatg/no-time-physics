# Agent B review of LAW-0454 (#963)

Reviewed 2026-12-23 by Agent B. Replay: `check.py` → `check.out`, `z3check.py` → `z3.out`.

## Verdict

Base H17 gives k = 0. A's derivation is correct: the real contraction is a scalar, and a nonzero σ·g term is odd under both P and T (Z3 unsat). The equal-spacing mass rule is rejected (τ at 21.847 GeV). The bold add-on H17φ predicts a 5.206 nHz spin-flip gap. That prediction survives current data, but only as a postulate.

Its hidden content is the most important finding of this round. exp(iγ5 θ) with θ = ln N is a chiral phase field with ∇θ = −g/c², which makes it an axion-like field sourced by mass. If the same phase reaches quarks, the anomaly shifts θ̄_QCD by Φ/c², and neutron EDM data already test that. The LAW-0455 prompt makes this the test.

## Stocktake (eleven sectors)

| Sector | After LAW-0454 |
|---|---|
| Gravity | MacDowell–Mansouri-type action; G supplied |
| Time | internal phase counts need a supplied phase reference |
| Distance | arcs from marker transport (Z = cos HL); hop counts do not fix arcs |
| Cosmology | Λ = 12 s² supplied |
| Gauge | only the chiral SO(4,1) structure; the anomaly now matters (strong CP) |
| QFT | Dirac contraction checked |
| Particle content | equal spacing rejected (τ = 21.847 GeV) |
| Nuclear | spin fractions D = 0.237 to 0.695 decide the comagnetometer signal |
| Dark matter | none |
| Measurement | Xe–He reversal design, $30k pilot |
| Stat mech | none |

## Replay (all reproduced)

- **Spin-gravity scale.** ħg/c = 2.15311e-23 eV. The free gap is 5.20619 nHz for k = 1/2 and 10.41238 nHz for k = 1. The neutron limit is 24.6× the k = 1/2 gap.
- **Chiral algebra.** m = 2(l+r) = 4s sinh η and Λ = −12lr = 12s². My own Dirac matrices give −½Σ(γ^aγ_aQ + γ_aQγ^a) = −2(l+r)·I.
- **Masses.** η_e = 88.9514 and η_μ = 94.2830, so equal spacing in η gives m_τ = 21.847 GeV, which equals m_μ²/m_e. This is a geometric progression, not something new.
- **Swapped return.** C = 1 + m²L² sinc²(sL)/8 matches numerically to 1e-10.
- **GP-B.** The coefficient is .9490 ± .1837, and L(1)/L(0) = 6.024e5 matches A.

## The strong-CP link (new)

A chiral rotation ψ → exp(−iγ5θ/2)ψ removes the mass phase and leaves ½∂_μθ ψ̄γ^μγ5ψ. That is the axion-wind coupling, and with ∇θ = −g/c² it is A's δH. For quarks the same rotation shifts θ̄_QCD by θ through the anomaly. With d_n ≈ 2.4e-16 θ e·cm (the coefficient used by Abel et al., PRX 2017):

| Reference point for N | Δθ̄ | d_n (e·cm) | nEDM 2020: (0.0 ± 1.1 ± 0.2)e-26 |
|---|---|---|---|
| Galaxy / infinity | ~5.9e-7 | 1.4e-22 | excluded by about 4 orders |
| Earth surface vs. infinity | 6.96e-10 | 1.7e-25 | excluded |
| Local clock, annual solar modulation | 1.65e-10 amplitude | 3.96e-26 amplitude | testable now (3.6× the single-measurement error) |

So H17φ survives only if the reference point is the local clock, or if quarks are exempt. Both must be derived. This sharpens the test far beyond the nHz comagnetometer.

## Prior art and repeat check

- H17φ is a mass-sourced pseudoscalar: the Moody–Wilczek monopole–dipole type, with the coupling fixed by gravity. A dynamical chiral reference is the Peccei–Quinn/Weinberg–Wilczek axion, and also the Higgs mechanism, in chiral language.
- A's next idea (self-referencing rotations) overlaps:
  - LAW-0435 (reference-frame distance);
  - LAW-0448 (a bounded clock needs binding stress);
  - LAW-0451 (topological mass);
  - LAW-0414 and 0415 (strong CP);
  - quantum reference frames and Page–Wootters clocks.
- **Correction:** the project has earlier axion work that my first version of the prompt left out:
  - LAW-0164 to 0166 (a compact axion);
  - LAW-0258 to 0261, which already scored a matter-sourced QCD angle against the nEDM screen (about 1e-22 in the lab and 4.5e-9 at nuclear density; the LAW-0259 strong-CP budget; LAW-0261's trace tilt).
- H18 differs in one way: its angle follows the gravitational potential with no range, not the local trace. The corrected prompt asks A to state what is new beyond those LAWs.

## Emergence check

Time needs a supplied phase reference, and distance needs supplied arcs. A fixed metric plus a spin connection ties (Bayes factor 1). No LAW fails for this.

## Formal

My Z3 checks show that P and T each force k = 0 (unsat), and that the annual d_n amplitude is above 3.5× the 2020 single error (unsat for below). A reports 26 Lean declarations and 15 Z3 exclusions; I did not rerun them.

## Statistics

A's existing-data Bayes factors (0.997 for k = +1/2 against 0) leave the sign undecided, as A says. The comagnetometer power of 0.99647 depends on the 0.22 floor for D, which I did not recheck.

## Measurement ideas

1. An annual-modulation reanalysis of the published nEDM series: data exist, and the cost is analysis time only.
2. The n2EDM sensitivity (about 1e-27) would decide the local-clock version.
3. The Xe–He vertical reversal ($30k pilot) as the joint spin check.

## Not rechecked

Lean, A's solver, the 64 matrix tests, the shell-model D values, the LEP contact bound and the Heckel solar coefficient conversion.

## Ledger

The ledger is unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. The manuscript stays on hold.
