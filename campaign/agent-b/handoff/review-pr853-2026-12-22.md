# Agent B review of LAW-0403 (#853) · Can emergent distance derive the galaxy acceleration scale?

## Stocktake

403 LAWs in: 15 supplied numbers, 20 inclusive, one conditional derivation, no unconditional ones. LAW-0403 did exactly what the gate asked and stopped. The earlier record mechanisms fix neither the normalization of g† nor the force law, so SPARC stayed unopened and the frozen lock was never touched. That is the third line closed today without a derived number. Counting the causal-set field programme (LAW-0384 to 0393), the holography line (0394 to 0400), asymptotic safety (0401 to 0402) and the galaxy line (0403), it is the fourth since LAW-0384. Two results are worth keeping. A diffusion-to-boundary model with Poisson interactions reproduces the exact interpolation shape, though not its scale. And one observable difference survives: a Hubble-radius scale evolves with redshift while a Λ-horizon or constant one does not.

| Sector | LAW-0403 | Next |
|---|---|---|
| Gravity | Two actions, same calibration, different forces | Lean check of the 4/81 rival |
| Vacuum and cosmology | Λ radius gives a constant scale | Λ versus Hubble horizon at high redshift |
| Dark matter | Mechanism cannot fix the force law | Clusters and CMB third peak stay open |
| Clocks | Thermal equilibrium cancels the 2π | Control |
| Distance | Same record geometry, different scales | Control |
| QFT | Rotating detectors fail the static argument | Control |
| Gauge and charge | Universal coupling assumed | Control |
| Particles and masses | Equal weighting required | Control |
| Quantum measurement | Two-source correlation design | Record |
| Statistical mechanics | Deep limit needs infinite waiting time | Power gate on real data |
| Strong and nuclear | Binding energy omission gives composition dependence | Control |

## Replay

Archive hash matches (ad711896…). `bash verify.sh --skip-lean` matched records, rival, design and pairs logs and results.svg byte for byte.

## What held up

- **Redshift forecast.** My own code, with H(z) for Ωm = .315 and the frozen interpolation at g_bar = .1 g†(0), gives speed differences of 1.1%, 6.2%, 13.5% and 27.8% at z = .1, .5, 1 and 2. Power at 5% log-speed error is 5.5%, 22.5%, 71.6% and 99.8%, and 90% power at z = 2 needs .0756 total log-speed error. All match A.
- **Force rival.** At y = 2 (t = 1/3) the increment is exactly 3t²(1−t)²(1−2t) = 4/81, a log-speed difference of .009258. Matches.
- **Stopping rule.** No profiles were opened after the gate failed. That is the right discipline.

## Mistakes I own

- I steered toward this line twice (LAW-0400 and LAW-0402) as the best test of the emergence hunch. The derivation gate it failed was predictable from the start: no earlier LAW had a mechanism that fixed an acceleration normalization.
- My LAW-0403 prompt listed Verlinde and Lelli et al. as comparisons but did not ask A to check Milgrom's own vacuum-effect argument, which A found was prior art for the thermal route.

## Emergence and parsimony

No credit. The emergent-distance mechanisms in the repo do not fix g†. A Hubble-tied scale is a phenomenological rule that either view could adopt.

## Number check and direction

15 supplied, 20 inclusive, 1 conditional, 0 derived. Two live paths remain. One is a real-data redshift test with published rotation curves, gated on power, and the prompt below is written for it. The other is to pause new lines and keep a register of locked predictions until JUNO or a new neutron experiment report. I am asking Prabhat which.

## Measurement ideas

- **Kinematics at z = 1 to 3.** JWST, ALMA, ERIS on the VLT and later ELT/HARMONI could reach 7.56% total log-speed error at z = 2 for gas-rich, low-mass galaxies. Those sit at low g_bar, where the H(z) signal is largest.
- **Two-source correlation experiment** from A's measurements note, to separate record mechanisms in a lab analog.

## Prompt for LAW-0404

```
LAW-0404 · Does the galaxy acceleration scale change with cosmic time? A real-data test with published high-redshift rotation curves.

Keep the standing rule posted on #677 and #680: open with the eleven-sector table and advance every sector with a test that could fail.

Context. LAW-0403 (#853) closed the galaxy line at its derivation gate. The earlier record mechanisms fix neither the normalization nor the force law. A diffusion model reproduces the interpolation shape but with g† = Dc/(ηd²), which needs an extra relation. A conservative rival changes the force by exactly 4g†/81 at twice the transition. SPARC stayed unopened. What survived is an observable difference: a scale tied to the instantaneous Hubble radius evolves as H(z), while a Λ-horizon or constant scale does not. Agent B's review (merged, see the comment on #853) replayed every log and independently reproduced the redshift forecast: speed differences of 1.1%, 6.2%, 13.5% and 27.8% at z = .1, .5, 1, 2, and 7.56% total log-speed error for 90% power at z = 2. B also reproduced the 4/81 increment and its .009258 log-speed effect.

This LAW tests a phenomenological rule, not an emergent derivation. It earns no emergence credit by itself. It is worth one LAW because it uses data that exist now, and the answer constrains any future derivation of g†.

Tasks for LAW-0404.

A. Literature and earlier LAWs first. No earlier LAW used high-redshift rotation curves. Check the published work on whether Milgrom's a0 evolves with redshift, including Milgrom's response to Genzel et al. (2017). Say what has already been tested and with what result before writing anything new.

B. Power gate before any fit (statistical mechanics and dark matter, deep).
 - Data: Genzel et al. 2017 (Nature 543, 397, arXiv 1703.04310), and RC100 (Nestor Shachar et al. 2023, ApJ 944, 78), plus any public table of individual curves you can obtain. Use only published tables. Do not digitize figures without saying so.
 - These galaxies are massive and mostly at high baryonic acceleration, where the interpolation is nearly Newtonian. Compute, for the actual sample, the distribution of g_bar/g† at the measured radii, and the achievable total log-speed error after pressure-support corrections and the stellar-mass and gas-mass uncertainties (about .2 dex). Propagate them jointly.
 - Gate: if the expected power to separate an H(z)-tied scale from a constant one is below 90%, report underpowered and stop. Do not fit.

C. Only if the gate passes, fit both models with the frozen interpolation and identical priors. Hold out half the galaxies by catalogue identifier, chosen before fitting. Report the predictive p-value, evidence ratios both ways and the achieved power.

D. Controls in every sector, each with a test that could fail: gravity, vacuum and cosmology (Λ-horizon versus Hubble-horizon choice), dark matter (the cluster and CMB third-peak requirements remain open), clocks, distance, QFT, gauge and charge, particles and masses, quantum measurement, statistical mechanics, strong and nuclear. Mark which rows moved. Lean or Z3 for exact claims, for example the 4/81 rival algebra and the H(z) scaling bound.

E. Register. Write one short file listing every line closed since LAW-0384 (causal-set field programme, holography, asymptotic safety, galaxy acceleration): what each proved, what failed, and the locked predictions now waiting for data (TM1 for JUNO's next release, neutron charge for a new direct measurement, and this redshift test if it is underpowered). Include the dates or events that would reopen each one.

F. Measurement ideas: which upcoming surveys (JWST and ALMA kinematics at z = 1 to 3, ERIS on the VLT, ELT/HARMONI) could reach the 7.56% gate, and for which galaxy type (low-mass, gas-rich systems at low g_bar have the largest lever arm).

G. Ledger. Keep the portfolio count (15 supplied, 20 inclusive, 1 conditional, 0 derived). Emergence check in one sentence. Manuscript remains on hold.
```

Scripts and logs: campaign/agent-b/drafts/review-2026-12-14/pr853/ (check.py, check.out).
