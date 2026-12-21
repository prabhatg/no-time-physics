# LAW-0372 · Does a shared gravity cone survive interacting matter?

|Sector|Change and falsifier|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|Preferred orbital coefficient fixes a conditional spin difference. Test α₁ and dragging together.|Supplied foliation and proper time|Supplied metric and momentum shell|Yes|K|
|Vacuum and cosmology|Expansion enters the same relation. One volume subtraction retained. Λ free.|Supplied cosmic time|Supplied homogeneous metric|Yes|K|
|Dark matter|Free massless frame quanta cannot be a cold dilute gas. Abundance open.|Supplied bath clock|Supplied wavelengths|Yes|N|
|Clocks|Retire sample-size dependent gravity. Two gross transitions eliminate one common nuclear term.|Relative rate from stamps, oscillators supplied|External recoil calibration|Yes|N|
|Distance|Two agreeing rulers and a held-out flight miss a 1% longer path.|Rate records with stationarity input|Recoil and arrival records plus assumed dispersion and delay|Yes|N|
|QFT|Positive copies of the minimal common pole cannot cancel the spin difference.|Supplied vacuum and frame|Supplied momentum scale|Yes|N|
|Gauge and charge|Both photon polarizations agree. Compare against Dirac dispersion. Charge unchanged.|Supplied photon protocol|Metric and units supplied|Yes|K|
|Particles and masses|Two completions reverse the electron speed shift. No mass prediction.|Supplied Hamiltonian|Supplied apparatus and matching scale|Yes|N|
|Quantum measurement|Two closed recoils constrain relative action units. Hidden stores evade the inference.|Phases and pulses with translation law supplied|Supplied momentum calibration|Yes|N|
|Statistical mechanics|Changing bath motion changes mode noise at fixed susceptibility.|Supplied equilibrium evolution|Supplied mode volume|Yes|K|
|Strong and nuclear|Mix quark and gluon stresses before binding. A nuclear proxy changes the screen.|Supplied bound evolution|Supplied scale and matrix elements|Yes|K|

K is known physics rebuilt, N a scoped negative. The [ledger](milestone.tsv) since 0350 records 169 K and 84 N with no established discovery. Manuscript on hold.

## Decision

**Equal propagation speeds in the free theory do not protect the interacting dispersion through fourth order in momentum.** In the [preferred foliation model of 0371](../LAW-0371/foliation.md) a weak moving pair, homogeneous expansion, prescribed quadrupole and one-loop spin difference give four conditional readings of one coupling,
$$
 -\frac{\alpha_1}{4}
 =\frac{1-G_{\rm cosm}/G_N}{2}
 =\frac{12}{5}\left(1-\frac{P_{\rm quad}}{P_{\rm GR}}\right)
 =\frac{24\pi\Delta_4}{G_N}=a.
$$
Here $\Delta_4$ is the coefficient of the ultraviolet logarithm in the Dirac minus photon inverse squared-energy dispersion per $E^4$. It is a subtraction coefficient. It cannot by itself be read as a time of flight. [Derivation, assumptions and finite cut](bridge.md) · [Spin calculation](spin.md) · [Independent loop check](loop.md).

![Matter momentum fraction and integrated difference for three timelike virtualities](cut.svg)

* [Two-derivative question](frame.md). The invariant ensemble mean has zero relative kinetic shift by imposed symmetry. At $a=10^{-5}$ and illustrative shell width $10^{-4}$ in Planck units two matter completions give −3.316 and +4.642 in units of $10^{-15}$. Both miss conditional PeV comparisons. Neither value is forced by the order. [Experimental screens, model scores and prior art](audit.md).
* [Which clocks?](bound.md) The sixth-moment threshold in 0371 made the predicted sign track how many calibration records an observer kept. Retire that estimator as a physical law unless there is independent dynamics for its memory. Retain the known foliation model as a benchmark. [Gauge transport](rg.md) preserves much of a supplied matter difference. [Combined clock test](frame.md) removes a shared nuclear contribution in a specified model.
* [One action quantum?](phase.md) In 0333–0334 local counting did not fix all field normalizations. A single action unit multiplying every count is shared by stipulation. Independent weights are still possible. Translation covariance and separately calibrated conserved energy and momentum on two closed recoil channels force equal participating phase slopes. Two compensating stores and discrete cycle aliases limit the inference. One $G_N$ similarly follows here from coupling to total stress and one dust calibration. The order alone supplies neither universal constant. No Born rule derived.
* [Duration versus distance](range.md). The stationary protocol succeeds in 54/54 nominal cases. Late rate drift ruins future time prediction while leaving both earlier length estimates intact. A changed dispersion and marker latency conceal a longer route even on the held-out flight. The clocks and lengths in the field equations remain background inputs. A metric model can match the records.

## Evidence and replay

[Agent B #786](https://github.com/prabhatg/no-time-physics/pull/786) · [Original forecast](protocol.md) · [Additional tests](supplement.md) · [Composite transfer plan](transferplan.md) · [371 prior IDs](history.tsv) · [Review and corrections](audit.md) · [Handoff](../../LAW-0372-handoff.md)

[Lean](Work.lean) checked [28 declarations](Work.log) including boost rigidity, moment and stress identities, positivity, matching and recoil algebra. [Z3](gates.py) returned [23 UNSAT and 21 SAT](gates.log). The continuous loop calculation, field quantization, physical matching, statistics and observations are outside these proofs. [Initial Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/50701839512).

Extract [LAW-0372.zip](../../archives/LAW-0372.zip), enter LAW-0372 and run bash verify.sh with Python 3.12, [dependencies](requirements.txt) and Lean and Mathlib 4.19.0 in the [workflow environment](../../../../.github/workflows/law-0372-check.yml). With --skip-lean it runs the twelve Python studies and figure only. The [manifest](MANIFEST.sha256) covers protocols, source and outputs. Replay requires identical Lean and solver logs, internal checks and [tolerance](compare.py) for selected numerical text. The index-generation script requires the checkout. [Checksum](../../archives/LAW-0372.sha256) · [Clean log](../../archives/LAW-0372-clean.log).
