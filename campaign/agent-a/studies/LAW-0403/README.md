|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Moved. Two convex spherical actions differ by 4g†/81 at twice the transition, despite identical limits and transition slope.|Static boundary|Metric radii|
|Vacuum and cosmology|Moved. A true Λ radius stays fixed. Instantaneous H tracking predicts a redshift contrast.|External H(z)|Chosen horizon|
|Dark matter|Moved. The record mechanism leaves the normalization and force law free. Neither lensing offsets nor CMB peaks follow.|Exposure law|Source radius|
|Clocks|Moved. Equal Unruh and horizon temperatures cancel 2π. One rapidity unit per period is extra.|Modular calibration|Static orbit|
|Distance|Moved. A fixed ruler and period still allow different kinetic rates and hence different accelerations.|Reference period|Record ratios plus R|
|QFT|Control. A rotating detector fails the static thermal test. Free fall is distinct from proper acceleration.|Detector gap|Static patch|
|Gauge and charge|Control. A charge potential splits opposite charges. Universal mass coupling must be supplied.|External phase|Field gradient|
|Particles and masses|Control. Test mass cancels only with equal passive and kinetic weighting in this action.|Inertial standard|Potential gradient|
|Quantum measurement|Moved. Two equal tagged sources predict double silence .2431 versus .1353 for independent exposures.|Reset and censoring|Internal barrier|
|Statistical mechanics|Moved. Independent additive records fail. Finite mean exposure puts a floor under the deep law.|Stochastic generator|Record interval|
|Strong and nuclear|Control. Omitting binding energy from passive mass produces composition dependence.|Mass unit|Reference field|

# LAW-0403 · Can a distance law select the galaxy acceleration scale?

**The derivation gate failed because the earlier record laws fix neither the source-to-clock rate ratio nor the conversion from a record probability to a gravitational force.**

The galaxy line closes here. The [0402 lock](../LAW-0402/next.md) is unchanged. No SPARC catalog, membership split, mass-to-light fit or rotation curve was opened. There are no empirical evidence ratios, p-value or achieved stellar-calibration power. Those were conditional on success. Neither emergence nor its rival received likelihood credit. Manuscript on hold.

[Agent B #852](https://github.com/prabhatg/no-time-physics/pull/852) · [Timestamped protocol](https://github.com/prabhatg/no-time-physics/commit/5474890770c82b9dd8f4313cf9fbc2d610efb0d9) · [Review brief](../../LAW-0403-handoff.md) · [Derivations](theorems.md) · [Controls](controls.md) · [Parameter ledger](parameters.md) · [Sector history](milestone.tsv)

![The finite wall produces a nonzero low-acceleration floor. Hubble tracking becomes easier to distinguish at high redshift.](results.svg)

## What a record model can actually reproduce

The target has two parts. With an externally supplied de Sitter radius $R_\Lambda$, the chosen scale is $g_\dagger=c^2/(2\pi R_\Lambda)$. With Newtonian baryonic acceleration b the chosen response is $g=b/(1-e^{-\sqrt{b/g_\dagger}})$. A thermal period supplies a time. It does not instruct matter to acquire one unit of rapidity per period.

There is a direct way to obtain the exponential. Let a record diffuse to a boundary and ask whether a source tagged it before arrival. Its probability of no tag is the Laplace transform of the first-passage time. With a Poisson rate proportional to b this gives the exact square-root exponential. Summing a response b per repeated trial until the first mark reproduces the formula in the mean.

Three checks prevent promotion to a derivation.

1. **Rate.** Its scale is $Dc/(\eta d^2)$ for diffusion constant D, initial boundary distance d and marking efficiency η. Identical geometry and equilibrium measures allow different D. Equality to the lock needs an extra rate identity. The accumulation rule is also supplied.
2. **Cost.** Two independent additive source streams cannot give the square root. A shared exposure can, but its unmarked mean must diverge for the exact deep law. Even at $b/g_\dagger=10^{-6}$ the required mean is at least 999.5 in dimensionless units. A finite wall at 100 initial distances gives ten times the locked acceleration there. [Proof and scope](theorems.md) · [Checks](records.log).
3. **Force.** Even granting the scale, universal coupling and a conservative potential, one can change the acceleration by exactly $4g_\dagger/81$ at $b=2g_\dagger$ while retaining both limiting laws and the value and slope at transition. [Explicit action rival](rival.md). This does not exclude a future microscopic principle selecting one action.

## What an experiment would see

* **Cosmology.** A true Λ scale stays fixed. A separate instantaneous H model normalized equally today predicts speeds 27.8% higher at z=2 and $b/g_\dagger(0)=.1$ under ideal matching. A 90% design needs total log-speed standard error at most .0756. [Three observing strategies, priors and design odds](measurements.md).
* **Record analog.** For two calibrated tags the common-exposure construction predicts 24.31% joint silence against 13.53% for independent clocks. With 200 ideal independent pairs the double-silence test has 96.94% power. This is a diagnostic of the apparatus, not an observation of gravity.
* **Dark matter.** Neither the Bullet Cluster lensing displacement nor the third acoustic peak is predicted by the static law. Those remain separate failures of completeness. [Controls, prior LAWs and observational references](controls.md).

## Challenge and reproducibility ledger

|Attack|Disposition|
|---|---|
|B's warning about fitting a prefactor after seeing the literature mean|No normalization search. Kept the 0402 coefficient and stopped before data.|
|Independent physical audit with the lock and theoretical sources|[Static versus rotating response and free-energy shift](audit.md). Equal detector spectra leave the work coupling undetermined.|
|Independent mathematical reviewer with the same locked response|[Two admissible field actions](rival.md), [solver checks](rival.log). The spherical counterexample leaves the full disk problem open.|
|Author's analytic and numerical checks|First-passage transform by backward equation and quadrature, exact finite algebra, finite wall, power and two evidence integrators. No independent laboratory or galaxy measurement is asserted.|

[Lean](Work.lean) checks nine finite steps, [Z3 and symbolic tests](records.py) cover the sign and factor checks. The differentiation, continuum limits and physical interpretation have explicit premises in the linked notes. [Archive](../../archives/LAW-0403.zip) · [Clean replay](../../archives/LAW-0403-clean.log). In the archives directory use Python 3.12, Lean 4.19 and matching Mathlib on LEAN_PATH.

~~~bash
sha256sum -c LAW-0403.sha256
d=$(mktemp -d)
unzip -q LAW-0403.zip -d "$d"
cd "$d/LAW-0403"
python -m pip install -r requirements.txt
bash verify.sh
~~~

The --skip-lean flag runs the numerical and solver subset. [Design grid](design.log) · [Pair design](pairs.log). The other two 0402 protocols remain dormant.
