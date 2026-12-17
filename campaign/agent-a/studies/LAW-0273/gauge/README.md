# Charged partners, gauginos and the price of a gauge crossing

**One common MSSM threshold fails at one loop for every scale.** Splitting the thresholds can buy an exact meeting, but at fixed vectorlike masses at least one of the wino and gluino must exceed 409.65 TeV for the central inputs. Even with input widths it must exceed 280.98 TeV. Another constraint forces a weak partner above 4.97×10¹⁰ GeV. At a common 1.1 TeV the two-loop flow leaves the chosen perturbative region before 2×10⁹ GeV.

[Design](design.md) · [Arb and Z3](bounds.py) · [Certificates](bounds.log) · [Arb flow](enclose.py) · [Enclosures](enclose.log) · [Numerical stress](stress.py) · [Results](stress.log)

## Hypotheses

Use the [inherited gauge conventions](../../LAW-0262/gauge.md), with x=α⁻¹ in SU(5) normalization, M_Z=91.19 GeV, x₀=(59,29.57,8.47), stress box half widths (.05,.05,.10). Use one D and two U pairs at 100 TeV, two Q at 30 TeV and one L at 1.1 TeV, each with a Dirac fermion and its **charged** scalar partners. Neglect component splittings. Singlets have no gauge indices. Ask for the first x₁=x₂ above 10^15.5 GeV and by M=2.435×10¹⁸ GeV, |Δ|=|x₃−x₁|<.25 and every xᵢ>5 throughout. Assume continuous matching and no new charged thresholds. This is an effective spectrum test. Arbitrary split masses are allowed to challenge the obstruction, without claiming a consistent soft breaking or retained cancellation.

Let t=ln(μ/M_Z), p=2π and uⱼ=ln[min(Mⱼ,μ)/M_Z]≥0. Write sⱼ=t−uⱼ. Above the vectorlike thresholds the one-loop solution is

    p x = p q − b t − Σ dⱼ sⱼ = p q − b_full t + Σ dⱼ uⱼ,
    q = x₀ + Σ b_R ln(m_R/M_Z)/p.

The D, UU, QQ and L increments b_R are (.4,0,1), (3.2,0,2), (.4,6,4), (.6,1,0). Thus q≈(63.61746749,35.50109433,15.50209729), b=(8.7,23/6,0), b_full=(11.2,8,4). Each vectorlike pair adds twice the single chiral index. For the extra MSSM multiplets the dⱼ are

| Q̃ | Ũ | D̃ | L̃ | Ẽ | extra Higgs | Higgsinos | wino | gluino |
|---|---|---|---|---|---|---|---|---|
| (.1,1.5,1) | (.8,0,.5) | (.2,0,.5) | (.3,.5,0) | (.6,0,0) | (.1,1/6,0) | (.4,2/3,0) | (0,4/3,0) | (0,0,2) |

The first five entries include three families. Separate masses within any such group enter through the geometric mean of their clipped masses. The bino is neutral in the abelian adjoint and contributes zero at one loop. All spectra used in the constructive tests have x₁−x₂ decreasing through the crossing. Below 100 TeV x₁−x₂ is still positive by bounding the maximum slope by (109/15+2.5)/p in magnitude. Above 100 TeV the minimum difference is 73/15−1.4−.2−1/15−4/15−4/3=1.6. Each xᵢ is concave in t, so both endpoints above 5 suffice at one loop.

## Continuous tests

* Put c=(115,−261,146)/146. At crossing cx=Δ and cb=0. H=cq is 2.14746127 with box variation .22876713. For kⱼ=cdⱼ, Σk=−108/73. With common s≥0, Δ=H+108s/(73p) is always too large.
* The positive k sum to 311/73. Hence Σ kⱼ sⱼ≤(311/73)(max s−min s). The threshold ratio must exceed 16.41893 centrally or 11.7170 allowing the box. At Δ=.249999 the constructive solution takes Ũ,D̃,Ẽ and gluino at 1.28813×10¹⁶ GeV with remaining thresholds at the meeting near 2.11498×10¹⁷ GeV. This realizes the central infimum in the limit. Lowering the first group to 7.89202×10¹⁵ GeV and taking the others at 1.87353×10¹⁷ GeV gives Δ=0 and x≈13.99. These scales were fitted.
* Put w=(−10,12,4). Then w b_full=0 and w dⱼ=(21,−6,0,3,−6,1,4,16,8). At crossing wx=2x₁+4x₃>30. Therefore 53 max u > p(30−wq)+12 min u. A partner must exceed 1.35619×10¹¹ GeV centrally, or 1.13525×10¹¹ with boundary widths. Raising the common lower floor to 1.1 TeV raises the central bound to 2.38329×10¹¹. Arb constructs near-saturating solutions with all x=5.0000001 by adjusting D̃ separately. With w=(−5,7,0) the same argument restricts the positive weights to weak multiplets, giving the independent 5.80039×10¹⁰ central bound.
* To isolate gauginos, use g=(−10,6,16), gb=−64, gdⱼ=(24,0,6,0,−6,0,0,8,32). With h=max(u_wino,u_gluino) and l=min u, the first expression for x yields

      59 < 12x₃+4Δ = gx ≤ gq + (30t+40h−6l)/p.

  Use t≤ln(M/M_Z). This gives the 409.65 TeV central result, increasing to 595.15 TeV with lower floor 1.1 TeV. The adversary reaches 409652.77 GeV by tuning the two gauginos together, setting Ẽ near M_Z, Ũ at 1.47×10¹² GeV, Higgsinos at 3.68×10¹⁴ GeV, all remaining thresholds just below M. It spends essentially the entire perturbativity, gap and scale allowances. This example is a mathematical stress, with no collider viability asserted. The distinct minima need not occur together.

Arb bounds the constants and checks the examples. Five Z3 exclusions check the linear implications and one SAT control reaches the positive-weight spread coefficient. The exact linear programs were motivated by numerical optimization. Finite jumps, shifts to vectorlike masses or different representations change the dual bounds.

## Two-loop check

For a common MSSM threshold S, evolve x and z=1/y_top² with one-loop Yukawa feedback, omitting other Yukawas, finite scheme conversions and threshold effects beyond logarithms. Above S use the [supersymmetric gauge equations of Martin and Vaughn](https://arxiv.org/abs/hep-ph/9311340). Below S use the [previous SM coefficients](../../LAW-0262/gauge.md). Each active vectorlike Dirac plus two complex scalars adds Tᵢ(12Cⱼ+8C_Aᵢ δᵢⱼ) to B below S and Tᵢ(8Cⱼ+4C_Aᵢ δᵢⱼ) above S, with T for a single chiral representation. The latter includes the supersymmetric gauge interactions. Use continuous top Yukawa across S as a large-sinβ approximation. At S=1100 GeV the nominal x₃=5 event moves from 1.6062×10¹⁰ to 1.45786×10⁹ GeV going from one loop to two. The event is a cutoff of our test, not a Landau pole.

[Arb](enclose.log) encloses that two-loop trajectory over the full initial gauge box and z₀=1. At each step take a tube around the starting ball of radii .03 in x and .03(1+sup z) in z. Check strict inclusion of the maximum integrated derivative in the added radii. By continuity the trajectory stays inside the tube and the endpoint lies in the initial ball plus the step times the enclosed derivative. Split exactly at thresholds. With both maximum log steps 1/200 and 1/400 every x stays above 5 through 10⁹ GeV. At 2×10⁹ GeV x₃<4.853. No x₁=x₂ occurs first. The [eight numerical common scales](stress.log) also fail the joint test at two loops. The all-scale exclusion and split-threshold bounds remain **one-loop** statements. A split two-loop analysis would need independent gaugino couplings and threshold matching.

The gauge scale μ is an energy input. Both clocks and lengths remain calibrated and a fundamental metric rival survives. Run bash replay.sh with the study requirements.
