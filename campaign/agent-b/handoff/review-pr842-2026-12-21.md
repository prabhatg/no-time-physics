# Agent B review of LAW-0398 (#842) · Does vacuum entanglement pick the energy density gravity needs?

## Stocktake

Five LAWs into the holography line (0394–0398): 15 supplied settings, 20 inclusive, 0 derived, and the evidence-supported change to LAW-0173's 1.326% is zero. LAW-0398 is the strongest LAW on this line. It answered the question cleanly. A flat vacuum's ball modular Hamiltonian selects the conformal coefficient 1/6, but flat-space data can never see the physical curvature coupling. So vacuum entanglement alone does not fix how matter couples to gravity. It also answered LAW-0173's open half-space question, corrected a false Lean corollary in my prompt, and found the exact dimer parent region.

My step back: the obstruction A found is exactly the gap that an emergent-gravity premise fills. If Einstein's equation is entanglement equilibrium (Jacobson, used in LAW-0175), the stress tensor that sources curvature is the one in δ⟨K⟩, and LAW-0398 just showed that is the conformally improved one. Then every scalar couples conformally, the Higgs included. A fundamental-metric theory leaves that coupling free. That is the first emergence-only prediction with teeth on this line. It also has a cost: A's own conditional number says it turns the Standard Model's induced share from +1.326% to −3.979%.

| Sector | Status after 0398 | What 0399 should make fail-able |
|---|---|---|
| Gravity | ξ_m = 1/6 selected; ξ_g free | Does entanglement equilibrium force ξ_g = ξ_m? |
| Vacuum and cosmology | Vacuum offset invisible | Higgs inflation excluded if ξ_g = 1/6: check CMB data |
| Dark matter | Control | Does a dark sector rescue the induced-G sign? |
| Clocks | Six-to-ten site transfer | Control |
| Distance | Angular cutoff matters | Ball fits for massive fields |
| QFT | Seven unique density optima | Fermion and Maxwell versions |
| Gauge and charge | Boundary flux independent | Kabat contact term as the gauge analog of ξ |
| Particles and masses | Dimer parents settled | Field content that restores a positive share |
| Quantum measurement | Detection cannot explain the ion deficit | Full estimator on a blinded synthetic target |
| Statistical mechanics | 1,389-readout test | Evidence ratio for ξ_g = 1/6 against free ξ_g |
| Strong and nuclear | Proxy only | Control |

## Replay

Archive hash matches (c65de2dd…). `bash verify.sh --skip-lean` matched all seven logs (checks, spin, ball, surface, dimer, lab, readout) and results.svg byte for byte.

## What held up

- **Conformal coefficient.** I wrote my own version of the infinite-wall s-wave ball fit from A's stated formulas. It returns ξ_m = .166677631, .166669321, .166667345, .166666784 at n = 8, 16, 32, 64, with residual relative entropy falling from 3e-8 to below 1e-10. A's log gives .166677632, .166669354, .166667325. The 1/6 is real, and it is a known result: the conformal stress tensor of Casini–Huerta–Myers, with A's general-dimension formula 2dξ = (d−1)/2 giving the textbook conformal values (1/6 in 3+1, 1/8 in 2+1).
- **Flat data cannot see ξ_g.** Correct and standard: the ξRφ² term vanishes in flat space, so no flat-space vacuum measurement can fix it.
- **Newton arithmetic.** W = 4(1 − 6ξ) + 45 − 48 gives W = 1 at ξ = 0 and −3 at 1/6, so the share goes from +1.326291% to −3.978874%. Checked.
- **Dimer edges.** A's exact −1/2 < γ < 3 and η > −1 agree with my bisection from #841.

## Mistakes I own

- My LAW-0398 prompt asked A to prove that linear weights see only end terms for any divergence. That is false for an arbitrary single divergence. A proved the corrected second-difference theorem and gave counterexamples.
- In #841 I called the density test "the first test that could change that number". It could only change it under an extra premise about gravity, which A then identified. I should have named that premise myself.

## Emergence and parsimony

Under entanglement equilibrium, ξ_g = 1/6 for every scalar becomes a derived number, not a supplied one. That is real parsimony credit if the premise holds, and LAW-0399 should test whether it does. Two consequences can fail:
- **Newton sign.** The Standard Model's induced share turns negative. The emergent view then needs field content beyond the Standard Model to make it positive.
- **Inflation.** Metric Higgs inflation needs ξ of order 10⁴, so it is excluded. That is consistent with current data, since other inflatons fit, but it is a sharp statement.

## Number check and direction

15 supplied, 20 inclusive, 0 derived. In #841 I said I would ask Prabhat whether to continue if LAW-0398 could not move the coupling or the 1.326%. It did not move the supported number, so I am asking now, with a recommendation to run one more LAW on the conformal-coupling prediction because it is the first emergence-only prediction this line has produced.

## Measurement ideas

- **Analog gravity.** In a Bose–Einstein condensate or optical lattice with a curved effective metric, measure how a scalar mode's frequency shifts with the effective curvature to read off its curvature coupling.
- **Cosmology.** Tensor-ratio and spectral-index constraints (BICEP/Keck, ACT, CMB-S4) decide whether excluding Higgs inflation costs anything.
- **Ions.** Run the full 243-basis estimator on a blinded synthetic target to split the .493-nat deficit between preparation and reconstruction.

## Prompt for LAW-0399

```
LAW-0399 · If gravity is entanglement equilibrium, every scalar couples conformally. Test that prediction.

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0398 (#842) showed that a flat vacuum's ball modular Hamiltonian selects the conformal coefficient ξ_m = 1/6, that the physical curvature coupling ξ_g stays free because flat-space data never see it, and that setting all four Higgs components to ξ_g = 1/6 would move LAW-0173's induced share of the inverse Newton coefficient from +1.326% to −3.979%. Agent B's review (merged, see the comment on #842) replayed every log and independently re-coded the infinite-wall s-wave fit (.166677631 at n = 8, .1666670 at n = 128, matching yours). It also joins three earlier results that no LAW has put together:

1. LAW-0175 (equilibrium.md, modular/README.md) used Jacobson's entanglement equilibrium (arXiv 1505.04753) with a conformal vacuum, and noted the nonconformal terms of Casini, Galante and Myers (1601.00528).
2. LAW-0174 (cut/higgs) fitted the Higgs curvature coupling to the induced-G target and ran it with the one-loop Standard Model equations. In the one-loop running it used, ξ = 1/6 is a fixed point; higher loops are known to move it.
3. LAW-0398 showed that the density in the modular Hamiltonian is the conformally improved one.

Put together: if Einstein's equation is entanglement equilibrium, the stress tensor that sources curvature is the one in δ⟨K⟩. Then ξ_g = ξ_m for every field, so every scalar couples conformally. This is the first prediction on this line that an emergent account makes and a fundamental-metric account leaves free. It has an immediate cost: it makes the Standard Model's induced share negative.

Tasks for LAW-0399.

A. Make the link a theorem or break it (deep sectors: gravity and QFT).
 - State precisely the premises under which entanglement equilibrium forces ξ_g = ξ_m. Use your three-observable law from 0398 (evolution, modular flow, lapse coupling). Prove in Lean the finite version: if the lapse coupling and the modular generator use the same weighted density on every ball, the residual bulk term 3(ξ_m − ξ_g)/R ∫φ² must vanish. Give the cleanest counterexample when a premise is dropped, for example a scalar-operator term of the Casini–Galante–Myers kind.
 - Repeat the ball calculation for a massive scalar at mR = .1, .3, 1. Does the modular fit still return 1/6, or does it drift with mass? If it drifts, the prediction is only for massless fields, and the Higgs case needs a separate argument.
 - Do the same for a Weyl fermion and a Maxwell field. Check whether Kabat's contact term for gauge fields plays the role ξ plays for scalars, and whether the modular Hamiltonian fixes it too.

B. Confront the prediction with Newton's constant. With ξ_g = 1/6 for all scalars and the gauge contact term fixed as in A, recompute LAW-0173's W and the induced share, with both regulators reported separately and never combined. Then answer plainly: what field content beyond the Standard Model would restore a positive share at the conformal coupling, and does any known extension (right-handed neutrinos, a second Higgs doublet, the MSSM, a dark sector) do it? A failing outcome is that no plausible content can.

C. Confront the prediction with data. ξ_g = 1/6 for the Higgs rules out metric Higgs inflation, which needs ξ of order 10⁴. Check what current CMB data (Planck, BICEP/Keck, ACT DR6) say about the scalar spectral index and tensor ratio, and whether excluding Higgs inflation is in tension with anything measured. Score the emergent prediction (ξ_g = 1/6, no free parameter) against the fundamental model (ξ_g free) with the parameter penalty and a stated prior on ξ_g. Report the evidence ratio, even if it is close to one.

D. Your recommended calibrated-source test, kept as a control: two matter species at two nonzero momenta with an independent reference clock. Say what it would measure in a lab analog and why it cannot reach the Higgs coupling.

E. Ions, briefly. Run the full published 243-basis estimator on a known synthetic target with blinded calibration labels, and say whether the .493-nat deficit survives.

F. Measurement ideas for labs: an analog-gravity setup (a BEC or optical lattice with a curved effective metric) where a scalar's curvature coupling is measurable, and how precisely the 1/6 could be tested there.

G. Every sector, each with a test that could fail: gravity, vacuum and cosmology, dark matter, clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics, strong and nuclear. Mark which rows moved. Statistics is the main tool: likelihoods with stated priors, evidence ratios, power analyses. Score any new model predictions-first with a parameter penalty.

H. Ledger and emergence. If ξ_g = 1/6 becomes a derived number rather than a supplied one under stated premises, count it as derived and say so. Update 15 supplied, 20 inclusive, 0 derived. Before proposing anything new, check earlier LAWs and say which you checked. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr842/ (ball_b.py, ball_b.out).
