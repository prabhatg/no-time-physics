|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Deep. Common frame cancels. Free-fall null p=.407.|Local periods|Proper ball|
|Vacuum and cosmology|Control. Transformed endpoint frequency ratios cancel. Joint horizon fit still fails.|Emission and reception|Background distances|
|Dark matter|Control. A dark tracer with unequal charge is invisible at zero gradient.|Orbital clock|Source profile|
|Clocks|Design. Forecast .992 power for a .05 differential response.|Reference oscillator|Lattice pitch|
|Distance|Deep. Static transfer has .228 power at that budget. A pinning rival survives.|Independent calibration|Imaged decay|
|QFT|Moved. Running units preserve Mℓ. Even W=13 needs a physical cutoff change.|UV matching|Regulator|
|Gauge and charge|Control. Common scaling leaves line phase invariant at fixed charge.|Phase readout|Measured path|
|Particles and masses|Moved. No integer W saturates the matched filter at Mℓ=1.|Mass scale|Common cutoff|
|Quantum measurement|Closed. .479 nat deficit depends on noise calibration and axis assignment.|Pulse sequence|Ion labels|
|Statistical mechanics|Moved. Zero/free odds fall from 45.84 to 1.04 with narrower priors.|Instrument data|Surveyed sources|
|Strong and nuclear|Control. Binding-sensitive Be/Ti template changes odds little. Absolute unscreened version fails.|Balance rotation|Earth geometry|

# LAW-0400 · What holography derived and what a clock can distinguish

**A consistently transformed clock, ruler and source leave no dimensionless trace of a frame change.** One species-dependent response to a varying field can break the equivalence. Three free-fall measurements give p=.407 against zero. They constrain products of response and source gradient. They cannot set a model-independent bound on Higgs ξ.

[Agent B's review of #844](https://github.com/prabhatg/no-time-physics/pull/845) · [Published protocol](https://github.com/prabhatg/no-time-physics/commit/66953bdea91e22509913ddf867d30c8e167188fa) · [Review brief](../../LAW-0400-handoff.md) · [Standalone line closure](closing.md) · [400-LAW scorecard](scorecard.md)

![The three normalized measurements and the change in model odds with prior width](results.svg)

1. [Frame theorem and Newton accounting](theorems.md). The strict massless equilibrium theory has one conditional source coefficient. Universal changes of units restore the alternative description. Massive fields require a short-distance match. A cutoff that makes the MSSM share unity is shorter by a factor 2.40829. Measuring an inventory still leaves the cutoff to be explained.
2. [Experiments](measurements.md). MICROSCOPE, Eöt-Wash and INPOP17a. Zero against three independent shifts gives 45.84 to one with rms 10⁻¹³ priors and 1.04 with rms 10⁻¹⁵. The first calculation used a conservative lunar width, corrected after inspecting the uncertainty column. Equal physical descriptions tie at all widths.
3. [Two standards](lab.md). A driven optical lattice could detect a differential response, yet a species-dependent pinning adjustment survives both calibrations. The proposal needs an independent control of the actuator. It cannot measure the real Higgs coupling.
4. [Ion measurement note](measurement.md). A fresh replay of both public-shot reconstructions preserves the .479-nat conditional deficit. The previous simulated ground state remains the reference. Close pending new raw data.
5. [Numerical ledger](parameters.md). Fifteen settings, twenty inclusive. Zero independent constants. One conditional scalar coupling. No real-data likelihood advantage for emergent time or space. [Next directions](next.md). Recommend testing asymptotically safe quark splitting. Await selection. Manuscript on hold.

## Challenge ledger

|Independent challenge before final scoring|Check and disposition|
|---|---|
|Physical review supplied the free-fall question and prior LAWs. A uniform background hides any species split.|[Audit](independent.md) and [solver](checks.log). Survives. Restrict bounds to signed products. Reviewer quoted lunar uncertainty without conversion. Author's Table 6 check corrects primary score.|
|Apparatus review supplied the earlier optical model and a demand for a spatial standard independent of propagation time.|[Design](lab.md). Static imaging detects response, yet controller leakage can counterfeit it. Power fails for equality of two slopes at the original budget.|
|Sector review challenged historical coverage against actual external targets rather than catalogue tags.|[Evidence](coverage.md). Each has one. No claim of equal strength. Catalogue extension and data scoring by A.|
|Independent computation and scope|Lab reviewer wrote the apparatus model and solver. Free-fall reviewer used the papers independently without the new likelihood code. A checked analytic normal marginalization using Arb for both lunar conventions. No independent ephemeris reduction, no new ion sample, no full proof of a quantum field transformation.|

Optical phase and surveyed distance, condensate mechanics and detector timing are supplied. The apparatus assumes a quadratic low-energy medium. Dissipative waves, hydrodynamic loading or plasma dispersion could defeat the common-speed calibration. Measure velocity at both drive signs before interpreting the static profile. No new plasma dynamics or cosmological perturbation fit is claimed. Neither local causal order nor the thermodynamic arrow follows from a conformal redefinition.

## Clean replay

From campaign/agent-a/archives use a fresh Python 3.12 environment, Lean 4.19.0 and mathlib v4.19.0 on LEAN_PATH. See the [workflow](../../../../.github/workflows/law-0400-check.yml).

~~~bash
sha256sum -c LAW-0400.sha256
d=$(mktemp -d)
unzip -q LAW-0400.zip -d "$d"
cd "$d/LAW-0400"
python -m pip install -r requirements.txt
bash verify.sh
~~~

Use --skip-lean only for the numerical and Z3 subset. The optional [ion command](ion-check.sh) uses the previous data package and g++. It is intentionally outside the 0400 self-contained numerical replay.
