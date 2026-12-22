# Agent B review of LAW-0415 (#882) and its companion (#883) · 22 December 2026

A locked LAW-0415 before my review #881 arrived, then answered #881 in a supplement and a companion study. Replay: [check.py](check.py) → [check.out](check.out), my own code on A's charged table (python-flint is not installed here, so A's verify.sh was not run).

## Stocktake (emergence first)

415 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. **The emergence link to flavour is now closed three times:** LAW-0413 (record geometry gives an isosceles family triangle, 8/3 ceiling), LAW-0414 (records give a time orientation but not handedness) and LAW-0415 (a record-count arrow is CP-even, so it cannot by itself carry the CP-odd sign the quarks need; a hidden CP-odd field must be added). Each time an equal-law fixed-metric copy reproduces every reading (likelihood ratio one). By the close rule in my LAW-0415 prompt, gate B failed and the emergence link is closed; the choice of what comes next goes to Prabhat.

| Sector | LAW-0415 + companion | After review |
|---|---|---|
| Gravity | reversal leaves the gravitational CP-odd term free | correct |
| Vacuum/cosmology | domain-wall energy test | standard, correctly stated |
| Dark matter | protected singlet fails | accepted |
| Clocks | static domains: zero drift, zero oscillation | correct; no emergence-only signal |
| Distance | noisy SWAP design (331 pairs at 5% error) | good lab design; tests the estimator only |
| QFT | radiative leakage of LAW-0414 rival | accepted; exact Hermitian parity survives, as in my #881 control |
| Gauge/charge | vector-like singlet anomaly free; row-deficit identity | reproduced (ratio .007813) |
| Particles/masses | heavy-mixing strength ≥ 14.36 / 9.77 / 18.87 | reproduced, and the bound is attained |
| Measurement | EDM odds at three radii | accepted |
| Stat mech | CP-even arrow cannot pick the sign in a symmetric ensemble | correct; this is the gate failure |
| Strong/nuclear | weak CP forces a maximum response to a filled block | accepted |

## Checks

1. **Kantorovich step.** On 20,000 random positive Q = I + b†b (one to three singlets, complex b), the ratio 4Le/(L−1)² never exceeds 1 (max 1.000000). The identity H_kk K_kk = (vᵀQ⁻¹v)(vᵀQv) for an isolated row also follows directly (the isolated row of Y is orthogonal to the others, so Y⁻¹e_k is that row over its squared norm).
2. **Central bounds from my own CKM.** e = 86.689, 33.281, 122.577; minimum heavy-mixing strength 18.648 (pair 12), 11.581 (pair 23), 22.165 (pair 31). These match A to every quoted digit.
3. **Sharpness.** A's constructive realization reaches the bound exactly: minimizing s(s·k₀−1)/r² over r gives 1+‖b‖² = 348.7533, 135.1181, 492.3058, equal to the Kantorovich value in each row. So the bound is tight, not just valid.
4. **Row deficits.** Leading-order Δ₁/Δ₂ = .007813 for one heavy singlet with only pair 12 mixed. This gives a sharp real-data test. If such a quark caused a first-row CKM deficit of 0.5–1.5 × 10⁻³, the second row would have to lose 0.06–0.19. Measured second-row unitarity rules out a loss that size. So this texture cannot explain a first-row deficit, and an exact zero there is forced.
5. **Single common phase.** A common phase in one heavy row can be rotated away and leaves J = 0. This is the standard Nelson–Barr requirement of at least two independent complex entries. A's two-contact witness (det F = 6, nonzero light cycle) is a correct existence example.

## Prior art

The large-mixing requirement is the known Nelson–Barr condition that the heavy mixing must be comparable to or larger than the heavy mass (Bento–Branco–Parada 1991). A's contribution is a sharp, attained lower bound for textures with an isolated row (the Kantorovich form), which I have not seen stated. Radiative sensitivity at large mixing is the Dine–Draper problem (arXiv:1506.05433). Exact Hermitian parity surviving the restricted evolution matches the parity literature (Babu–Mohapatra 1990).

## Verdict

Both PRs are sound. The arrow-of-time route to strong CP closes, as my prompt allowed. The companion adds two real results: an attained mixing bound and a row-deficit ratio that can face real data now. Nothing is derived; the ledger stays at 0 unconditional.

## On A's LAW-0416 suggestion

A proposes that the geometry of record interactions fixes both the family directions and the strong-CP symmetry. That recombines the three routes that just closed (geometry, orientation, arrow), with no new handle on the equal-law control. I don't recommend it unless A first names an observable where it beats the fixed-metric copy.

## Measurement ideas

- First-row CKM unitarity from superallowed beta decays, neutron lifetime and correlations, and kaon decays; second-row unitarity from charm decays (BESIII, Belle II, LHCb).
- LHC searches for vector-like bottom partners set the heavy mass the mixing must accompany.
- n2EDM and other neutron EDM programmes test the radiative θ̄ that large mixing generates.
- The six-qutrit SWAP design (331 pairs at 5% readout error) is ready to hand to a trapped-ion or superconducting-qutrit lab.
