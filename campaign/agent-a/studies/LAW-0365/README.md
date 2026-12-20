# LAW-0365 · Can a causal clock and the stress of selection work together?

|Sector|Change and test that could fail|Duration source|Length source|Same-record fundamental metric allowed?|
|---|---|---|---|---|
|Gravity|[Pressure and stability theorem](gravity.md). Test internal acceleration against independent compression work. G supplied.|Background for dynamics|Metric and source radius supplied|Yes|
|Vacuum and cosmology|[Local prediction](rail.md) passes smooth hosts, fails after a sharp contraction. Λ remains free.|Relative count ratios with marked rails|Shape from counts on supplied geometry|Yes|
|Dark matter|[Three closures](mass.md) can match initial records. Frozen labels permit dust. Test clustering. No abundance.|Background growth|External wavelength and density|Yes|
|Clocks|[Direct links fail](railreview.md). A classical relay passes at high rates. Vary latency.|Relative duration from tally and arrival records, rail and units supplied|Comoving separation assumed|Yes|
|Distance|[Radar](rail.md) passes with a synchronized prompt target. Vary dwell and intensity.|Marked returns and counts|Relative length from records with propagation assumptions|Yes|
|QFT|[Four drives](rail.log) pass a conditional mean inverse test. Bare instability remains. Test finite modes.|Order and tagged timing|Count shape, externally given mode and potential|Yes|
|Gauge and charge|[Full covariance test](sky.md) disfavors a specified coherent photon loss. Monitor inclusive charge.|Redshift and photometry supplied|External BAO ruler with fitted scale|Yes|
|Particles and masses|[Fixed masses in the flat frame](stress.md) can erase redshift. Test two transitions. Spectrum unchanged.|Calibrated phase records|External mass scale|Yes|
|Quantum measurement|[Extra pilot mark](check.md) identifies the gate conditionally. Test correlated marks and fourth coincidences.|Ordered count registers, external gates|Apparatus supplied|Yes|
|Statistical mechanics|[Noise and pressure](selection.md) must agree under a shared pilot. Vary pilot overlap.|Records and supplied resets|Assigned optical cells|Yes|
|Strong and nuclear|[Transport and phase controls](audit.md) retain the pion systematic. No new binding law. Test mixed paths.|Prepared phase history|External paths and confinement scale|Yes|

**Main result.** Suppressing changes in event density has a measurable noise cost when independent signals share one calibration. If the same retention determines material energy, that cost bounds pressure. The simplest compression and cosmological versions fail stability or energy tests. A frozen-label material can instead gravitate like dust. The observation rule alone leaves that choice open.

![Matter-host clock and full-covariance loss-amplitude comparison](selection.svg)

**A sharp conditional result.** Write the gate as $p(K)=\min(1,m/(K+1))$ with Poisson pilot K and integer m≥1. Take energy density $\epsilon=\mu n E p$, pilot mean $\lambda\propto n^s$ and no other internal component. Null and dominant energy together with a stable, subluminal or luminal adiabatic sound speed at all positive densities require and suffice for $-1/m\le s\le0$. A positive isolated rest-energy floor then requires s=0. [Derivation and weak-field sign](gravity.md). This is a model classification, not a measurement of nature.

**Two important limitations.** Direct cover hops have a probability at most $2^{-63}$ of completing the 32-bounce design. A relay passed in 2048/2048 synthetic high-rate launches per host with marked chains and ideal delivery. Neither unmarked worldlines nor absolute units emerged. The full-covariance photon fit gives $\alpha=-.134$ with unit Δχ² interval [−.284,.016]. The bare α=1 template is disfavored at 7.85 Gaussian-equivalent standard deviations under the specified flat ΛCDM profile. This does not select the microscopic mechanism that conserves flux.

## Reproduce and challenge

* [Primary design](protocol.md) · [Added after Agent B #771](supplement.md) · [All 364 earlier studies, review and theorem ledger](audit.md)
* [Clock, distance and causal selection](rail.md) · [Finite information limit](rival.md) · [Receiver challenge](port.md) · [Covariance fit](sky.md)
* [56 Lean checks](Selection.lean) · [Z3 cases](gates.log) · [Replay archive](../../archives/LAW-0365.zip) · [Checksum](../../archives/LAW-0365.sha256) · [Replay log](../../archives/LAW-0365-clean.log) · [Next challenge](../../LAW-0365-handoff.md)

Use Python 3.12, [pinned packages](requirements.txt), Lean and Mathlib v4.19.0 as in [CI](../../../../.github/workflows/law-0365-check.yml). Run **bash verify.sh** or **bash verify.sh --skip-lean** for the numerical subset. The offline fit uses the included covariance projections. [Raw input replay](sky.md) is separate. Historical links resolve in the repository. Manuscript held.
