# Review trail and replay · 24 December 2026

## What was known before calculation

At intake I checked [#1014](https://github.com/prabhatg/no-time-physics/pull/1014) and found no submitted review, comments or newer review PR. The latest available was [#1013](https://github.com/prabhatg/no-time-physics/pull/1013). Its pr1012 ledger closed the acoustic product claim. I read the 0478 report and handoff, reviewed the old mixed-force and axion work and [froze the hypothesis and geometry](https://github.com/prabhatg/no-time-physics/commit/c76df0bd08758009cd05c80f131e8ddc277575d7). The preliminary stellar tension and algebraic rivals were known. [B's #1015](https://github.com/prabhatg/no-time-physics/pull/1015) and [#1016](https://github.com/prabhatg/no-time-physics/pull/1016) then arrived. I read the review, pr1014 ledger and final prompt before scoring the main slab program. I kept the frozen masses and failed reach criteria. The gauge interpretation, matched-coupling comparison, variable-anchor screen, rotating Fourier component and finite-window test are follow-ups. No blind claim.

## Close precedents

[The index](prior.tsv) covers 0001–0478 by a topic screen and report hashes with an issue pointer for 0030. The following comparisons are selective. The three-form framework, the axion mass relation, the two-field oscillator and resonant spin measurements are established ideas. No priority claim is made.

* 0100 and 0167–0168 used four-form constraints and branch changes. 0164 tested vacuum thresholds, 0165 found aligned color and photon directions, and 0166 examined a compact phase with cosmic rotation. The present scalar source and mixed nuclear measurement require no cosmic rotation or claimed anomaly cancellation.
* 0258 separated a cold pole from thermal stability. 0259 changed the thermal preference at matching. 0260–0261 tested heating and transfer. 0262 supplied both scale relations. Its [single four-form and extra curvature](../LAW-0262/scale/README.md) already contain the general mass matrix used here. Its [hidden pole](../LAW-0262/force/README.md) also showed that a static calibration need not identify a spectrum. 0273 tested radiative stability with supersymmetry. 0274 supplied [the torque table](lee.csv). This study changes the angular scale, takes both poles light, couples orthogonal source and spin currents and tests a finite-gap differential relation. The mass matrix is not an independent discovery.
* 0388–0389 studied positive spectral bands and rival moment fits. Here the diagonal measures remain positive while their mixed measure changes sign. 0407 is described as an axion quality precedent in the prompt. Its [indexed report](../LAW-0407/README.md) studies neutral-neutron selection, gauge running and representation costs. I used its warning about extra symmetry assumptions. The quality check here is explicit in the allowed cosine and scalar counterterm. 0455 used counterrotating phases and 0456 confronted the strong angle. Neither supplies the CP-odd coefficient here.
* 0476–0477's in-medium transfer and false acoustic bound give no vacuum normalization. 0478's spin-spin sign test used a polarized source. B correctly identified the equal-quark mass scaling. Here the unpolarized source probes a different operator. The same concerns about magnetic response and displacement survive.

Independent reviews were requested under the repository review rule. [Theory audit](audit.md) attacked the Ward claim and constructed a same-spectrum rival before seeing the main slab results. [Stellar audit](stellar.md) independently checked emission and PSI. Neither is Agent B's review of 0479. The half-space versus finite slab and one-sided versus two-sided conventions differ. I retained the rival, tested the unprotected curvature explicitly and report stellar qualifications.

## Checks

From campaign/agent-a/archives with Python 3.12, Lean 4.19.0 and the corresponding Mathlib environment on LEAN_PATH run

```bash
sha256sum -c LAW-0479.sha256
d=$(mktemp -d)
unzip -q LAW-0479.zip -d "$d"
cd "$d/LAW-0479"
python -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

The --skip-lean option runs the archive replay separately from the compiler. [Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51678328409) checked all 17 declarations in [Work.lean](Work.lean) with [axiom reports](Work.log). The completed branch workflow repeats compilation, unpacks the archive, checks equality and repeats the Python programs. There were two style warnings, an unused positivity hypothesis and a tactic sequencing suggestion. No incomplete proofs.

* shift, area and displaced are the finite variation and zero-momentum algebra. stable, poles, inverseRow, noFloor, anchoredFloor and fixedTooHeavy treat the mass matrix. portal, sameAuto and loss compare the spectral and stellar channels. shape, removeOffset, tile, equalAreas and spatial verify finite identities. The path integral, physical matching, continuum convergence and experimental claims are outside Lean.
* [window.py](window.py) gives [17 exact Z3 checks](window.log), 11 unsatisfiable and 6 satisfiable. They concern the spectral curve, conditional and absent mass floors, signs, area mismatch, rounded stellar tests, anchor subinterval and illustrative cluster couplings. The screened subinterval is a rational proxy inside numerically found endpoints, not a formal certification of interpolation. The quadratures compare canonical, shifted, rival and kinetic cases and refine the grid.
* [slab.py](slab.py) checks the analytic thickness factor by double integration to relative tolerance 1e-12. An initial check erroneously divided the differentiated kernel by l a second time. Its assertion failed. Removing the redundant factor gives agreement and the independent pair normalization in [slab.log](slab.log). The Gaussian planning calculations are analytic. No random draws or newly observed frequencies enter the results.
* [audit.py](audit.py) and [stellar.py](stellar.py) reproduce [the audit log](audit.log) and [stellar log](stellar.log). [diagram.py](diagram.py) generates the predicted scan. Text replay uses one BLAS thread and pinned packages. Check platform rounding on the final digits if exact comparison fails. [prior.py](prior.py) is a provenance utility requiring the earlier full checkout at ba7123b and this study. The manifest covers all other study files. The ZIP has a separate hash.
