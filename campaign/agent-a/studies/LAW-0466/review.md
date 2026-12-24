# Decisions, prior work and challenges

At intake the latest review was [#986](https://github.com/prabhatg/no-time-physics/pull/986). [Agent B #988](https://github.com/prabhatg/no-time-physics/pull/988) arrived during the prior-work check and was read before the [gate commit](https://github.com/prabhatg/no-time-physics/commit/f66ea96705ff25b071948e71c35fa6c42c9ae39e) and quantitative tests. B independently reproduced the 0465 phase optimum, slow wavelength ratio and the six calculations. I accept B's identification of known Q-ball and swept-instability mechanisms and the unresolved scale and capture gates. B's 5.36 challenge was known throughout. This is a prospective mechanism test on a known target, with the reversal fit, rate study and laboratory design exploratory. No claim of blind confirmation. B has not reviewed the present report at publication.

## Earlier work

[prior.tsv](prior.tsv) covers LAW-0001 through 0465 with 464 primary file hashes and the issue-only 0030. The [keyword screen](prior.py) finds 16 asymmetry and related hits, 10 formation hits and 199 broad dark-sector hits. Screening titles and primary reports cannot establish absence. Focused comparisons also follow B's review trail.

|Prior result|What is retained or tested here|
|---|---|
|0259–0261 and [B's review #562](https://github.com/prabhatg/no-time-physics/pull/562)|A duplicate hadron with the opposite asymmetry gives a mass ratio but needed a CP source that the benchmark missed. Here a single complex coefficient still gives no independent phase. A prepared rotor explicitly pays the energy and sign cost.|
|0262, 0266–0268, 0270–0272|A thermal mass, hot plasma or instability does not imply a surviving asymmetric population. Keep charge and entropy ledgers separate. No identification of transient lattice peaks with remnants.|
|[0298](../LAW-0298/README.md)|Equal numbers required 5.029 GeV, and 3 GeV required about 1.676 dark units per baryon. Here a continuous diagonal charge fixes a signed ratio to B minus L and the crossed reaction bounds the mass. A conserved total alone still permits extra symmetric pairs.|
|0345, 0409 and 0410|Do not use 5.4 to set a mass and later count it as a prediction. Initial perturbations and production history remain independent.|
|[0456](../LAW-0456/README.md), [0457](../LAW-0457/README.md), [0465](../LAW-0465/README.md)|Reuse the cold sextic, the finite-wall warning, the actual energy per charge at the integrated wavelength and the failed capture claim. A populated fermion wall could alter emission and needs a separate model.|
|0461–0464|The recoil obstruction stands. A prescribed metric and a scalar plasma do not produce a spin-two interaction.|

## Literature comparison

- [Affleck–Dine](https://doi.org/10.1016/0550-3213(85)90021-5) uses rotating scalar charge. [Cheung and Zurek](https://arxiv.org/abs/1105.4612) already couple visible and dark asymmetries through a diagonal symmetry with a single operator. [Lepton-mediated cogenesis](https://arxiv.org/abs/2212.04516) and [2026 axion-driven cogenesis](https://arxiv.org/abs/2601.09224) give other preparations. Rotation as an initial condition has precedent.
- [Enqvist and McDonald](https://arxiv.org/abs/hep-ph/9711514) and [their abundance analysis](https://arxiv.org/abs/hep-ph/9803380) connect B-balls and baryogenesis. [Kusenko and Shaposhnikov](https://arxiv.org/abs/hep-ph/9709492) study Q-ball dark matter. The sextic energy coefficient here belongs to the 0456 model.
- [Kaplan, Luty and Zurek](https://arxiv.org/abs/0901.4117) transfer an asymmetry. [Hylogenesis](https://arxiv.org/abs/1008.2399) connects baryonic sectors and induced nucleon destruction. [Neutron portal searches](https://arxiv.org/abs/2511.18722) already constrain specific models. A different operator, a free neutron cross section or a different local relic flux cannot be inserted directly here.
- The comparison here combines a cancellation of the event multiplicity against its cold emission threshold, a bound for arbitrary signed histories within a specified plasma model and the corresponding deuteron continuum. No priority claim is made for the ingredients.

## Adversarial checks

Two independent reviewers in this session received the committed mechanism and earlier project context. Neither saw the numerical scripts before their initial attacks. They are distinct from GitHub Agent B. Their findings changed the scope and test design.

|Attack|Outcome|
|---|---|
|Mathematical reviewer, reverse transfer|The pulse response proof requires a nonnegative source. The 500 and 103 counterexample defeats an unrestricted exclusion. Reproduced exactly with the neutron/proton mass correction.|
|Mathematical reviewer, changed charge normalization or reservoir|The integer cancels under the same crossed threshold. A starting offset and symmetric pairs both defeat the one-population inference. Retained as Z3 witnesses.|
|Physics reviewer, contact and isolation|No joint absolute stability in contact. Separate free-neutron and ball thresholds leave a window. Keeping the remnant momentum avoids an impossible one-body final state.|
|Physics reviewer, sterile helicity and active portal|A strictly massless spectator can carry a separate asymmetry. Both free-energy closures tested. The existence of the same late vertex remains an assumption.|
|Physics reviewer, laboratory access|Use tagged deuteron recoil instead of assuming a halo flux. Extend the single-window test to ten windows and include higher backgrounds. Unknown nuclear response and rate remain open.|
|Self-review, susceptibility history|Finite relaxation and inverse reactions with the same microscopic scaling move the ratio. The favorable cancellation is sensitive to the timing parameter. The effect is conditional on relativistic gas thermodynamics.|
|Self-review, numerical safeguards|Explicitly truncate the negligible logistic tail above 50 widths to avoid underflow in an adaptive error estimator. Integrate with two tolerances and compare comoving charges, free-energy monotonicity and the sharp limit.|

## Parameter and evidence ledger

At the counting stage at least **six dimensionless specifications** enter the concrete comparison. They are the sextic coefficient 1/2, multiplicity 2, free mass in proton units, field scale in proton units, capture fraction and the assumed neutron to proton mass ratio from spectroscopy. The latter is measured externally. Unit dark charge conventions, the negligible spectator mass limit, no initial offset, no unmatched symmetric relic, cold energy, prescribed expansion and the functional form of the portal are additional assumptions. The mass and capture are not determined. A finite population also needs its charge distribution. The driven example adds an inertia in threshold units, initial spin and a source density. Thermal survival requires a coupling scale, species content, initial temperature and freeze-out law. The sharp reverse fit uses one adjustable optical depth after fixing the other inputs. Zero independent observed abundance numbers are derived unconditionally.

Three conditional outputs worth separating are the exact signed charge factor selected by the vertex, the upper bound 3.7815 and the 11.888% lower bound on reversal at the low target. They share assumptions. The two normalized thresholds are consequences of the same mass inequality. Formal implications use the checkable real or rational domains in [solver.py](solver.py). The six satisfiable cases are an interior mass window, removal of cold stability, extra symmetric energy, a primordial offset, the explicit signed-history witness and partial late relaxation. Only the last two describe alternative histories of the transfer model with zero starting charges. No timeouts. The Lean declarations include the constitutive identities, one-step inequalities and transfer consequences. No kernel proof of thermal field theory, of the numerical integrator or of an observation is implied.

**Breadth.** Mechanics and nuclear recoil give a four-momentum threshold. Quantum fields supply the vertex. Hot plasma thermodynamics gives the transfer response. Condensed matter and optical preparations address the earlier wave-selection analogy. Atomic clocks, weak rates, electromagnetic response, QCD matrix elements and gravitational dynamics are supplied independently. No shared action calibration across these instruments follows. The rotor advances by integer jumps, but changing inertia changes duration at fixed count. Identical charge counts and free masses allow different physical radii when v changes. A fundamental space and clock still fit every record. No entropy arrow follows from the vertex alone.

**Next falsifier.** Derive the cold matrix element and the late integrated optical depth from a single finite-temperature spectrum. If either depends on an adjustable switch or if the source is erased before freeze-out, there is still no abundance prediction. Keep the manuscript on hold.
