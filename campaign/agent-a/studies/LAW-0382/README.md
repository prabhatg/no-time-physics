# LAW-0382 · Can four-dimensional physics survive the deletion of events?

|Sector|What changed and how to challenge it|Duration source|Length source|Same-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|[Finite moments](state.md) do not fix Newton’s constant. A single common mode fails a four-direction tensor-correlation test.|Background timing in gravity benchmark|Supplied density, angular geometry|Yes|N|
|Vacuum and cosmology|[Elimination prefactors](transport.md) cancel the apparent determinant force. The old positive-action floor remains conditional.|No elapsed time in determinant, expansion external|External cutoff|Yes|N|
|Dark matter|[No relic repair](experiment.md). A seesaw decay channel conflicts with triplet stability. Test lifetime and abundance together.|External thermal history|External mass and recoil standards|Yes|N|
|Clocks|[Common drift](experiment.md) has a hadronic rival with slope 99.35 instead of 143.50. Test synchronized ratios.|Relative step counts, laboratory oscillator supplied|Lab geometry and isotope standards supplied|Yes|N|
|Distance|[Separate radar control](experiment.md) recovers a 5% change with retained multiplicity. Vary reflection delay.|Reference marks|Return records with assumed speed|Yes|K|
|QFT|[4D inverse](thinning.md) preserves conditional mean and converges in mean square at fixed smoothing. Test a local limit.|Order, no elapsed time in path sum|Physical smoothing density supplied|Yes|K|
|Gauge and charge|[U(1) and SU(2)](thinning.md) survive in mean with inherited transports. Rebuilding covers alone can lose paths.|Causal order|No path length required, marks supplied|Yes|K|
|Particles and masses|[Projected SM running](experiment.md) leaves a cutoff power −1/10. No mass selected.|No elapsed time in running|Cutoff and measured masses supplied|Yes|N|
|Quantum measurement|[Ordinary SJ restriction fails](state.md). A positive weighted state changes point variance. Test quiet counts against fringes.|Gates supplied, order for commutator|Optical paths and smoothing scale supplied|Yes|N|
|Statistical mechanics|[Passive composition](transport.md) fixes noise shape given one bath. Change the second bath.|Stage order, no duration derived|Transfer matrix supplied|Yes|K|
|Strong and nuclear|[Octet shift](experiment.md) gives a conditional proton response. Light-threshold and binding corrections remain.|Spectroscopy and clocks supplied|Hadronic matching supplied|Yes|K|

K records known physics or mathematics applied here. N records a scoped negative. [Cumulative classifications](milestone.tsv). No new fundamental constant has been selected. Manuscript held.

## Main result

[Agent B #806](https://github.com/prabhatg/no-time-physics/pull/806) pointed out that exact Schur elimination always preserves the restricted inverse. We tested something stronger. Randomly delete events, rebuild the causal order and apply the same rule at the new density.

**A four-dimensional smeared Benincasa–Dowker inverse preserves the conditional mean between retained endpoints.** Its fluctuations go to zero in mean square on a fixed region as the sampling density rises with physical smoothing held fixed. The result works for arbitrary inherited matrix transports. It fails sample by sample when an interval has internal events. The ordinary link rule, sharp inverse and inversion at a fixed smoothing fraction fail even the conditional mean test.

![Thinning changes the different four-dimensional responses](results.svg)

The theorem also explains the limit of this progress. Any base rule has a consistent extension by averaging over masks. A unique physical boundary condition has yet to be derived. The conventional positive-frequency quantum state fails the same restriction test. A density-weighted construction preserves positivity and the commutator, with a different law for local variance. These are mathematical results and simulations. No physical discovery is claimed.

[4D theorem and trials](thinning.md) · [Quantum state and gravity](state.md) · [Reconstruction and passive quantum noise](transport.md) · [Lab, clocks, separate emergence tests and particle comparison](experiment.md) · [Prior studies, literature, costs and formal scope](audit.md)

## Replay

[Original protocol](protocol.md) · [Passive test](extension.md) · [Thinning forecast](thinning-plan.md) · [381-ID screen](history.tsv) · [Lean record](Work.log) · [Z3](gates.log)

Verify the [archive](../../archives/LAW-0382.zip) with its [checksum](../../archives/LAW-0382.sha256), extract, enter LAW-0382 and run `bash verify.sh` with Python 3.12, [pinned dependencies](requirements.txt) and Lean/Mathlib 4.19.0. The `--skip-lean` option is Python only. The history screen and cross-study links require the checkout. [Workflow](../../../../.github/workflows/law-0382-check.yml) · [Clean log](../../archives/LAW-0382-clean.log) · [Next question](../../LAW-0382-handoff.md)
