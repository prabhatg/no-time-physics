|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Moved. The older gravity equations admit a real pair. Their interacting hypercharge fails.|RG scale|Crossover supplied|
|Vacuum and cosmology|Moved. Λ* near −4.51 passes the sign gate throughout [−5,−4]. No late Λ follows.|UV scaling|Inverse cutoff|
|Dark matter|Control. B−L matter counts leave both tested sharp Yukawa dressings negative.|No relic history|UV inventory|
|Clocks|Control. Changing the energy unit cancels from K/μ. A clock would have to break that degeneracy.|External frequency|Reference energy|
|Distance|Control. A one-decade change in inverse crossover moves the central mass by 1.54 GeV.|Energy reference|Inverse K|
|QFT|Moved. Full two-loop matter running changes the forecast. The mixed operator remains unconstrained.|Log scale|Renormalization point|
|Gauge and charge|Moved. The older branch gives gY(173) above .47 throughout the prior, missing .358.|Scattering energy|Momentum transfer|
|Particles and masses|Deep. The frozen transfer survives p=.225. Both evidence ratios fall short of ten.|Weak reference|Mass standard|
|Quantum measurement|Moved. The ATLAS pole likelihood gives 81.6% power against +.070, below 90%.|Beam timing|Detector calibration|
|Statistical mechanics|Control. Ideal Fermi occupations at T=100 GeV overlap for both dressings.|External bath|Inverse temperature|
|Strong and nuclear|Moved. Replacing partial QCD by joint matching reduces the +5.60 GeV shift. No nuclear mass follows.|Lab energy|QCD scale|
# LAW-0402 · The top mass leaves both dressing models in play

**Close this two-study test.** No calculated gravity prescription in this comparison both admits the required interacting quark pair and passes the independent hypercharge check. The calibrated transfer survives a weak retrospective test. It cannot validate those gravity calculations. This leaves other asymptotic-safety truncations open.

[Agent B #850](https://github.com/prabhatg/no-time-physics/pull/850) · [Review brief](../../LAW-0402-handoff.md) · [Forecast timestamp](https://github.com/prabhatg/no-time-physics/commit/2d13017cbbadd7d19e16be649b2e13e0c13f1bcd) · [Closing theorem ledger](theorems.md) · [Number ledger](parameters.md) · [Three future locks](next.md) · [Sector history](milestone.tsv)

![Conditional mass forecasts compared with ATLAS and the rejection power](results.svg)

## What failed, and what survived?

1. **Retrospective score.** The ATLAS mode was seen during 0400 planning. We expected a weak test. First regenerated all 8,192 paired outcomes, seed 401, with no failures. Common 177.89 GeV [170.09,186.00] versus the [ATLAS Table 4 pole extraction](https://arxiv.org/html/2509.15066v1) 172.79 (+1.52, −1.70). The two-sided predictive p is .225. The evidence ratios common/split and common/free are .951 and 2.081. No ratio crossed ten. [Method, overlap and measurement budgets](score.md).
2. **Power depends on the rival.** For a fixed +.070 log shift the design reaches 81.6% against the 90% requirement. Against split dressing as actually specified, a size-.05 likelihood-ratio test on 25 MeV bins has just 8.8% power. Finer binning alone cannot get it to 13% for these measured-mass distributions. The latter is an exploratory calculation. [Code](resolve.py).
3. **Matching uncertainty.** The matched control moves the median by to 181.90 GeV (+4.01) versus +5.60 in the partial QCD exercise. [Control and limitations](matching.md). No revised odds and no post-data narrowing.
4. **One rescue pass.** The condition for two real nonzero quarks is f_y > f_g/82. The earlier [Eichhorn–Held equations](https://arxiv.org/abs/1707.01107) admit it. Their simultaneous interacting gauge branch would give gY(173)=.481–.505, versus .358. Their own mass trajectory used different branch conditions. The four proper-time calculations all fail positivity. [Literature screen and f values](rescue.md). A [second obstruction](bottom.md) puts its weak bottom Yukawa above .031 throughout the crossover prior, versus .0156 required. The two closest-looking numbers quoted in planning came from different regulator cells. At the least negative f_y, the required threshold is .02744, not .01813.
5. **Reopening rule.** Demand simultaneous physical vertices, agreement with independently known gauge inputs and protection against the mixed operator. Freeze a second prediction for a new determination of running bottom mass without using bottom to set f_y. No such result was obtained. [Design scores for other lines](options.md). No LAW-0403 begun. Manuscript on hold.

The portfolio remains **15 supplied, 20 inclusive, one earlier conditional constant and zero unconditional constants**. Neither emergent time nor distance gained evidence.

## Challenge ledger

|Attack|Information shared|Disposition|
|---|---|---|
|Agent B on #849|Earlier paper and UV data|Branch inequality confirmed. Pairing of the regulator cells corrected above.|
|Independent likelihood reviewer|Same seed-401 paths and instrument, separate implementation|Reversed the integration order. [Scores](reverse.log) agree. Prior and experimental-model uncertainty remain.|
|Independent gravity reviewer|Published ansatz and branch condition|Found the positive older branch. Narrows the no-go to the specified closures. [Check](rescue.log).|
|Independent weak-matching reviewer|Published SMDR fit, no measured top target|Flagged extrapolation. [Fit audit](weak.md) and direct grid check below.|
|Author checks|Same equations and finite samples|Additional scrambles, resolution and power tests. No independent experimental reconstruction or two-loop quantum gravity calculation.|

## Reproduce

Start in [archives](../../archives) with Linux, Python 3.12, g++ with C++17, Lean 4.19 and the matching Mathlib on LEAN_PATH. Ordinary replay uses the included SMDR grid. The separate [pinned reconstruction](smdr.sh) requires network access, Git and a C build environment.

~~~bash
sha256sum -c LAW-0402.sha256
d=$(mktemp -d)
unzip -q LAW-0402.zip -d "$d"
cd "$d/LAW-0402"
python -m pip install -r requirements.txt
bash verify.sh
~~~

The local subset accepts --skip-lean. Full replay also checks [six declarations](Work.log). [Clean run](../../archives/LAW-0402-clean.log) · [Forecast input hashes](inputs401.sha256) · [Inherited protocol](protocol401.md) · [Original gates](gates401.md).
