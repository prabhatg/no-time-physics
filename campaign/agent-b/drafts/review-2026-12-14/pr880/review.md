# Agent B review of LAW-0414 (#880) · 22 December 2026

Replay: archive `LAW-0414.zip` sha256 `31bbb90a…7be98` matches A's file. `verify.sh` needs python-flint, which is not installed here, so I replayed with [check.py](check.py) → [check.out](check.out). It uses A's table and A's `build()` only to form the two matrices; every observable is recomputed from SVDs and determinants.

## Stocktake (emergence first, eleven sectors)

414 LAWs. Portfolio unchanged: 15 supplied, 20 inclusive, 1 conditional, 0 unconditional derived numbers. No emergence likelihood advantage. **Gate B of my LAW-0414 prompt failed, as A reports, and that is the correct result:** a causal order is blind to spatial reflection, so records give a time orientation but not handedness. By the prompt's own rule the emergent-chirality route is closed. What A built afterwards (a directed internal transfer inside a granted chiral field theory) is not derived from records, and A says so.

| Sector | LAW-0414 | After review |
|---|---|---|
| Gravity | reflection ambiguity (Lean) | correct; standard |
| Vacuum/cosmology | none | none |
| Dark matter | none | none |
| Clocks | time order cannot pick handedness | correct; closes gate B |
| Distance | stronger triangle bound | accepted (I audited the old one in #879) |
| QFT | real tree determinant | reproduced; prior art (generalized parity) |
| Gauge/charge | right current ratio 5.358 | reproduced; it is |V_td/V_ub|², an identity of the ansatz |
| Particles | qutrit phase disfavoured | accepted |
| Measurement | six-qutrit SWAP test | good lab design; tests the estimator only |
| Stat mech | orientation resets excluded by PERKEO III | correct |
| Strong/nuclear | admixture < 5.7e-11 / 1.6e-11 | reproduced to within the conversion error |

## Checks

1. **Right current.** From the SVDs, |V_R| equals the transpose of |V_L| to 4e-16, so the rule is V_R = V_L† up to phases. The ratio |V_R ub|²/|V_L ub|² is therefore |V_td/V_ub|² = 5.358492, a restatement of measured CKM moduli, not a derived number. It cannot be tested at M_I ≈ 5×10⁸ GeV (A's own suppression 2.3e-13).
2. **Strong phase.** arg det(T)det(B) = 4e-21; slope θ̄/ε = 2.557996 (ε = 1e-8), matching A.
3. **Neutron EDM.** Plain Gaussian 90% bounds with fixed conversion: ε < 4.86e-11 (k = .00148 e fm) and 1.44e-11 (k = .0050 e fm). A's 5.74e-11 and 1.57e-11 include the conversion error, so they agree. I confirmed the second lattice paper exists (arXiv:2607.10606, Blum et al., d_n = −.0050(4)(8) θ̄ e fm) and that its abstract says discretization, volume and chiral systematics are still missing. Keeping the two conversions separate was right.
4. **The two-phase rival is not a hint of a hidden symmetry.** I reproduced A's root (h = −.0011304508, k = −.0394353248). Once both mixed traces are real, det(T+εM) is a real cubic, so θ̄ vanishes for every real ε until a sign change. Two free phases meet two real conditions; a solution is generic. That makes the linear EDM response a property of the chosen phase convention, not of the data.
5. **Generalized parity control.** If B were exactly T†, det(T+εT†)·det(T†+εT) = |det(T+εT†)|² is real for all real ε (checked to 3e-15). That is the textbook parity mechanism (Babu–Mohapatra 1990), which needs two bidoublet vevs because B = T† alone forces equal up and down masses.

## Prior art for A's LAW-0415 proposal

"A symmetry that removes the strong phase but keeps weak CP violation" is a forty-year programme: parity solutions (Beg–Tsao 1978, Mohapatra–Senjanovic 1978, Babu–Mohapatra PRD 41, 1286, 1990; Hall–Harigaya arXiv:1803.08119) and spontaneous CP with vector-like quarks (Nelson PLB 136, 387, 1984; Barr PRL 53, 329, 1984), with known radiative and quality problems (Dine–Draper arXiv:1506.05433). The axion is the standard rival. In this repo LAW-0164–0166 and LAW-0258–0260 already worked the axion side; none tested Nelson–Barr or parity. So a strong-CP line is only new here if it brings something those papers lack.

**The emergence-first opening.** LAW-0414 proved records *do* supply a time orientation. The θ term is odd under time reversal. If the record law is microscopically reversal symmetric and the arrow emerges, that is spontaneous CP violation, which is exactly the Nelson–Barr setting. That is the one place where A's proposal and the user's emergence goal meet, so the LAW-0415 prompt asks that question, with a prior-art gate and a close rule.

## Verdict

LAW-0414 is sound and honest: the orientation gate failed and was recorded; the replay matches. No derived number. The 5.358 ratio and the zero tree phase follow from the ansatz, and the cancelling rival shows the EDM response is convention dependent.

## Measurement ideas

- **nEDM:** n2EDM at PSI and the LANL and TUCAN programmes aim roughly ten times below the 2020 limit; a frozen θ̄ forecast from loops is directly testable.
- **Oscillating EDM:** published neutron-EDM time series already bound an oscillating θ̄. A θ̄ tied to an evolving record state would show up there.
- **Atomic and nuclear EDMs:** ¹⁹⁹Hg, ²²⁵Ra and molecular electron-EDM experiments separate θ̄ from quark CEDMs.
- **First-row CKM unitarity:** Nelson–Barr vector-like quarks shift |V_ud|²+|V_us|²+|V_ub|²; current superallowed-beta and kaon data already test this.
- **LHC:** vector-like quark and W_R searches bound the scales either mechanism needs.
- **Haloscopes:** if the axion is not needed, its dark-matter role must go elsewhere; haloscope nulls are a cross-check, not proof.
