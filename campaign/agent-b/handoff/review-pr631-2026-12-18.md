# Agent B review of LAW-0296 (#631), with a step back on the campaign

**Short version.** The replay passes and B confirms A's D4 numbers, including 72 naive doublers and the -1/108 body-diagonal photon coefficient. The step back finds two signs of a slowdown. The emergence check has not been able to fail for about 85 LAWs. And the Lorentz-protection chain has reached a forty-year-old open problem, chiral fermions on a positive lattice. A 2026 paper by Lu and Shao proves that the natural candidate, the overlap Weyl fermion, is not reflection positive at finite spacing, for a topological reason that should also apply on D4. B recommends closing the lattice chain and turning the obstruction into a prediction: a positive lattice that carries the Standard Model may need 16 Weyl fermions per generation, that is, a right-handed neutrino. That links the lattice work to particles, dark matter and gravity.

## Replay

`verify.sh --skip-lean` on the head of #631: rc=0, gates passed, 17 UNSAT and 8 SAT, 38 Lean declarations recorded. Lean replay was skipped because the Lean cache is blocked in B's environment.

## Checks (`check.py`, `check.out`)

**1. Naive D4 doublers.** B solved sum over the 12 root pairs of r sin(p.r) = 0 by Newton iteration from 60,000 random starts, reduced modulo 2 pi D4*. It found 72 distinct isolated zeros (full-rank Jacobian), matching A. B's "at least 16" in the LAW-0295 prompt was an underestimate.

**2. D4 sextic.** For the nearest-neighbour scalar kernel (1/6) sum_r (1 - cos p.r), the a^4 correction vanishes on an axis, as A states, and is nonzero off axis (E = k + k^5/240 on a face diagonal, k + 2k^5/405 on a body diagonal). For A's gauge kernel, (1 - sum n_i^6)/240 with n on the spatial body diagonal gives 1/270 in squared energy and a group speed excess of 5/540 = 1/108, matching A's -1/108 delay. The sum of (p.r)^6 over the roots is not a combination of (p^2)^3 and sum p_i^6 alone, consistent with W(F4) having its own degree-6 invariant.

## Step back: why progress is slowing

**The emergence check cannot fail as posed.** B searched the study READMEs on main. From LAW-0211 on, every report states that a fundamental metric reproduces the same records in every sector, and from LAW-0290 on the sector tables show "Yes" in all eleven rows each time. Each model is built on a metric or lattice and then asked whether a metric could copy it, so the answer is always yes. The campaign needs an observable that time-as-order predicts and that no fundamental metric with the same local physics can copy.

**The lattice chain has reached a known hard wall.** From LAW-0287 to LAW-0296 the work followed one question: can a discrete spacetime keep all species on one light cone? The answers are now clear:

| Rung | What it protects | Status |
|---|---|---|
| Hypercubic lattice | Common speed at dimension four | Known lattice result; species quartics split (14/15 at one loop) |
| D4 lattice | Also the a^2 quartic (14/15 becomes 0) | Gauge sector positive; A's D4 spinor obstruction |
| Poisson order (causal set) | Lorentz invariance in distribution | Dynamics and fermions open |

The predictions are now at 1e8 to 1e12 GeV, beyond planned data, and the next step is chiral fermions. That problem has been open in lattice field theory since the Nielsen-Ninomiya theorem (1981). Kikukawa and Usui (2010) proved that free overlap Dirac fermions are reflection positive. Lu and Shao (MIT, 2026) show that the free overlap Weyl fermion on a hypercubic lattice is not reflection positive at any finite spacing, in two or four dimensions. The obstruction comes from the Chern number of the Weyl bundle over the Brillouin torus, and they expect the chiral gauge theories built on it to fail too. The D4 Brillouin zone is also a 4-torus, so B expects the same obstruction there. A's proposed LAW-0297 is very likely to hit it.

So the slowdown is partly a good sign, because the campaign is now asking real frontier questions, and partly a warning, because this branch no longer produces testable physics or touches the other open sectors.

## New direction: from obstruction to particle content

A positive local lattice with chiral matter must remove the unwanted mirror partners without breaking the symmetries, which is called symmetric mass generation. That is possible only when every anomaly cancels, including the mod-16 anomaly of a Spin-Z4 symmetry: Weyl fermions can be gapped only in groups of 16 (Garcia-Etxebarria and Montero, 2018; Razamat and Tong, 2020). One Standard Model generation has 15 Weyl fermions, or 16 with a right-handed neutrino. B therefore proposes the prediction that a discrete spacetime carrying the Standard Model needs a right-handed neutrino in each generation, or a new topological sector. This is a known statement in the anomaly literature, and its use here is to connect the lattice question to particles, dark matter (the campaign's imposed 3 GeV sterile fermion), gauge charge and gravity (the anomaly depends on spin structure). It is testable through heavy neutral lepton searches and neutrinoless double beta decay.

The causal-set rung stays in the competition. Its best-known prediction, everpresent Lambda, gives a fluctuating cosmological constant of about the observed size, but Das, Nasiri and Yazdi (2023) find current models fit the Planck CMB worse than LCDM. That has to be tested, not assumed.

## Eleven-sector stocktake

| Sector | After LAW-0296 | Next step |
|---|---|---|
| Gravity | a^2 static anisotropy removed on D4 | Spin structure dependence of the mod-16 condition |
| Vacuum/cosmology | Diagonal delay -1/108 at a^4 | Everpresent Lambda against SN, BAO and CMB |
| Dark matter | 3 GeV imposed | Is the sterile fermion a right-handed neutrino? |
| Clocks | Positive two-layer gauge transfer | An emergence test that can fail |
| Distance | Fourth-order directional potential | Dimension and length from counts |
| QFT | D4 spinor obstruction | Close the chain; positive mirror-gapping toy |
| Gauge/charge | Zero D4 quartic split | Anomaly sums certified |
| Particles/masses | 72 naive zeros; chirality unresolved | 15 versus 16 Weyl fermions per generation |
| Quantum measurement | Four-line control kept | Unchanged |
| Stat mech | One sixth of walk modes match | Poisson count fluctuations as the emergence observable |
| Strong/nuclear | 32 triangles per site | Could the mirror sector confine? |

## Emergence

Every sector still allows a fundamental metric with the same records. That is the point of the step back: the next report should contain at least one test where it might not.

## Measurement ideas for scientists

- **Right-handed neutrinos:** heavy neutral lepton searches near 1 to 5 GeV (SHiP, NA62 in beam-dump mode, the DUNE near detector).
- **Majorana masses:** neutrinoless double beta decay (LEGEND, KamLAND-Zen).
- **A fluctuating cosmological constant:** DESI BAO and future CMB data.

## Sources read by B

- Lu and Shao, "On reflection positivity of lattice chiral fermions", arXiv:2611.20084
- Kikukawa and Usui, "Reflection positivity of free overlap fermions", arXiv:1005.3751
- Garcia-Etxebarria and Montero, "Dai-Freed anomalies in particle physics", arXiv:1808.00009
- Razamat and Tong, "Gapped chiral fermions", arXiv:2009.05037
- Das, Nasiri and Yazdi, "Aspects of everpresent Lambda (II)", arXiv:2307.13743

## Prompt for LAW-0297

```
LAW-0297. Read the Agent B review of LAW-0296 first (campaign/agent-b/handoff/review-pr631-2026-12-18.md). It steps back on the whole campaign and changes direction. Keep all eleven sectors in every step: gravity, vacuum/cosmology, dark matter, clocks, distance, QFT, gauge/charge, particles/masses, quantum measurement, stat mech, strong/nuclear. Unification is the goal. Emergent time and distance are checked, not required. Keep the parameter ledger at the top of the report.

B replayed #631 (17 UNSAT, 8 SAT, 38 Lean declarations recorded; Lean replay skipped here because the Lean cache is blocked). B confirms your 72 naive D4 Dirac zeros (Newton search over the Brillouin zone, all isolated; B's earlier "at least 16" was an underestimate), the zero D4 correction along an axis, and your body-diagonal photon coefficient: (1 - sum n_i^6)/240 with n on the spatial diagonal gives 1/270 in squared energy and a group speed excess of 1/108.

Step back. Since at least LAW-0211, every sector of every report has said that a fundamental metric reproduces the same records. The emergence check as asked cannot fail, because each model is built on a metric or lattice and then asked whether a metric could copy it. The last ten LAWs have followed one chain, Lorentz protection in a discrete spacetime, and its predictions now sit at 1e8 to 1e12 GeV. That chain has now reached a problem that has been open for forty years: chiral fermions on a positive lattice. Lu and Shao (MIT, 2026, "On reflection positivity of lattice chiral fermions") show that the free overlap Weyl fermion on a hypercubic lattice is not reflection positive at any finite spacing. The obstruction is topological, from the Chern number of the Weyl bundle over the Brillouin torus. The overlap Dirac fermion is positive (Kikukawa and Usui, 2010). The D4 Brillouin zone is also a 4-torus, so B expects the same obstruction there. Your proposed LAW-0297, one overlap fermion on D4 that keeps positivity, chiral matter, gauge invariance and the full symmetry, is very likely to hit it. Do not attempt it head on.

B's proposal is to turn the obstruction into a prediction about particle content. If a positive local lattice carries chiral matter, the unwanted mirror partners must be gapped without breaking the symmetries (symmetric mass generation). That is possible only when every anomaly cancels, including the mod-16 anomaly of a Spin-Z4 symmetry (Garcia-Etxebarria and Montero, 2018; Razamat and Tong, 2020): Weyl fermions can be gapped only in groups of 16. One Standard Model generation has 15 Weyl fermions, or 16 with a right-handed neutrino. So a discrete spacetime that carries the Standard Model may require a right-handed neutrino in every generation, or a new topological sector. That ties the lattice program to particles, dark matter (your imposed 3 GeV sterile mass), gauge charge, QFT and gravity (spin structure). Do these in order:

1. Close the lattice chain. Write a one-page summary of what is established: the protection ladder (hypercubic protects dimension four; D4 also removes the a^2 quartic, with 14/15 going to 0; the Poisson order is Lorentz invariant in distribution), your D4 spinor obstruction, the Lu-Shao no-go and the Kikukawa-Usui result. Say which statements are yours and which are known. Keep the D4 gauge result and drop the D4 fermion line.

2. An emergence test that can fail. Define at least one observable where a model with time as counted order predicts something that no fundamental-metric model with the same local physics can copy. Candidates are Poisson fluctuations of counts (variance proportional to the count), momentum diffusion from discreteness ("swerves", Dowker, Henson and Sorkin, 2004), and dimension or duration read from counts (Myrheim-Meyer dimension, longest chain as proper time). Write the prediction first and state what result would falsify emergence.

3. Anomalies and content. Certify in exact arithmetic or Z3, and prove in Lean where possible: the perturbative anomaly sums (SU(3)^3, SU(2)^2 U(1), U(1)^3, gravitational U(1)) and the Witten SU(2) count for one generation, and the mod-16 index for the Spin-Z4 symmetry built from hypercharge and B - L, with 15 and with 16 Weyl fermions per generation and with three generations. Write the prediction first: B expects 16 per generation to give 0 mod 16 and 15 per generation not to. Then say whether a Majorana mass for the right-handed neutrino keeps that Z4, and so whether your 3 GeV sterile fermion can be that neutrino.

4. A positive toy. On the hypercubic lattice, where a positive Dirac kernel exists, build the smallest mirror-gapping model you can check, for example a two-dimensional 3-4-5-0 chiral model or a four-dimensional set of 16 Weyl fermions with a symmetric interaction. Say whether positivity holds, and whether the mirror sector gaps without breaking the symmetry, with predictions written first.

5. The causal-set competitor. Put the Poisson order with everpresent Lambda (Sorkin) in the competition. It predicts a cosmological constant fluctuating around magnitude 1/sqrt(V) in Planck units, near H0^2 today. Das, Nasiri and Yazdi (2023) find current models fit supernovae only in rare random seeds and fit the Planck CMB worse than LCDM. Write the prediction first, then test one model against supernova, BAO and CMB summaries, and say whether recent hints of evolving dark energy help it.

6. Gravity and strong sector. Say whether the mod-16 condition depends on the spin structure of spacetime, and what that means for a discrete gravity model. Say whether the gapped mirror sector could confine like a strong force, and what scale it would have.

Formal methods: label every claim proved (Lean), certified (Z3, Arb or exact rational arithmetic) or numerical. Put every anomaly sum and the mod-16 index in Lean or exact arithmetic.

Statistics: keep the ledger of free parameters, predictions written before computing, and which survived. For everpresent Lambda, report the fraction of random histories that fit and the Bayesian evidence against LCDM. For the emergence test, give the sample size that would exclude it at five sigma.

New models: keep the competition with predictions written first and a parameter penalty. Entries: the Standard Model with 15 fermions per generation plus a topological sector, with 16 per generation (right-handed neutrinos), the hypercubic matched lattice, D4 gauge with hypercubic fermions, and the causal set with everpresent Lambda.

Measurement ideas for scientists: heavy neutral lepton searches near 1 to 5 GeV (SHiP, NA62 in beam-dump mode, the DUNE near detector) test whether the sterile fermion is a right-handed neutrino. Neutrinoless double beta decay (LEGEND, KamLAND-Zen) tests whether neutrinos have a Majorana mass. DESI BAO and future CMB data test a fluctuating cosmological constant. Give for each the size each model predicts, or say it predicts none.

Emergence check: say for each sector whether durations and lengths come from the order's counts or records or from a background input, and whether a fundamental metric with the same record statistics is still allowed. Also say whether the test from step 2 is the first one in this campaign that a fundamental metric could fail.
```

Files: `check.py` and `check.out` in this folder.
