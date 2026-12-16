# LAW-0205 · Can one spectrum support gravity, charge and clock rates?

[Ten sectors and emergence](joint.md) · [Adversarial audit](audit.md) · [Next test](next.md) · [Forecast](plan.md) · [Agent B review of LAW-0204](https://github.com/prabhatg/no-time-physics/pull/445)

**Decision.** Keep one common light cone as a hypothesis. Reject the proposed induction of both kinetic coefficients from the same limited supply of charged states. At fixed gravitational normalization even the optimal allocation supplies at most **6.60245%** of the required inverse electromagnetic coefficient. Independently, the rate assigned to spacetime records is poorly constrained by the two measured wave numbers. A common high-momentum speed also leaves moving binding undetermined.

![Three quantitative tests of the common spectrum. The independent electrical allocation reaches 6.60 percent. The transferred coupling misses the one percent shallow binding test at momentum five. The spatial test requires 348 preparations versus 95 for time.](figure.svg)

### What ties the tests together?

Use the [five-mass spectrum](../LAW-0204/spectral.md) in four dimensions, ℏ=c=1. Postulate one metric cone. For timelike mass squared t let T and J denote the stress and current cuts. Keep a fraction f of each row in both responses. The proposed [transverse action](action.md) gives three very different weights to the same excitations.

* Gravity costs ∫fT dt out of B=8 log(2)/3. Nonnegative bare kinetic energy sets the budget. The measured quantity here is a synthetic linear shear response.
* Charge costs ∫fJ dt/t out of z₀=316.01815 from a supplied soft calibration. The angular factors favor states close to threshold. Optimizing there gives at most 20.86493, independently enclosed by [rational bounds](rival/allocation.md). The unit of charge is held fixed. Applying this percentage to a physical force would be incorrect.
* A **hypothesized** event rate is ρ=κ∫t fT dt. When the gravity budget is saturated the high-frequency limit of BQX(Q) equals ρ/κ. The [counterexample](identity.md) preserves the budget, induced electric coefficient and both responses at Q=.25 and 1 exactly. The rates differ by a factor 2022.40. The two minimal stress insertions agree as well. Measuring an independently normalized contact or ruling out a high-energy tail would change this inference.

The action describes linear transverse response on a supplied background. It gives no dynamics of metric formation, efficiency κ or conversion to detector events. We separately test a covariant massive-vector binding model, a photon strip and a local color Hamiltonian. Only the specified normalizations, symmetries and records are transferred. These are candidate parts of a theory. There is no derivation of all sectors from one microscopic action.

### Predictions and failed controls

1. **Certified under the stated reduction.** For Q=k², keeping the lowest masses first maximizes X(4Q)−4X(Q)+3. At k=.5 the maximum is .02898536 against the inherited .44392331. The earlier 1% paired crossover **.526011501 unreduced Planck masses** stands for the unattenuated tower. In the common sharp cutoff model the paired limit is 1.08002941 with a free linear slope. The actual fixed inverse coefficient drops 1% at .39390118. The distinction matters for [positive rivals](rival/README.md). In the minimal action a [finite stress insertion](action.md) at Q=.25, R=1 is 1.26629% below constant Maxwell. A transverse curvature term could change it.
2. **Proved gap algebra, certified comparisons.** [Agent B's threshold challenge](cone/README.md) misses the 10% tolerance in 24/24 comparisons. At fixed spatial cutoff the charged asymptotic speed still approaches the photon speed through the order tested. [All 30 shell discrepancies](pair/review.md) arise from charged recoil in ordinary two-particle states. Covariant mass subtraction and production-vertex matching pass all 16 gap and residue gates at the old coupling. At the tower's soft charge, the [additional transfer test](transfer.log) misses 1% for shallow binding at P=5 on three grids. This error belongs to the finite iteration. A complete fourth-order amplitude is missing. The [boost trace](boost/README.md) independently rejects a restricted family of two-photon repairs.
3. **Proved scale algebra, certified probabilities, numerical histories.** On the same Poisson panel [volume time and spatial separation](order/README.md) reach 86 and 39 hits in 256. The exponential rate profile costs 43.43 times the allowed stress. At unit efficiency the common sharp cutoff instead needs [95 independent preparations for duration, 348 for distance, 351 for both](identity.md) for 90% success within 10%. The latter excludes thermal and longest-chain requirements. A rescaled fundamental metric can reproduce the records in each sector.
4. **Certified conditional tests.** A [shifted determinant](vacuum/README.md) escapes the cap and keeps free vacuum cancellation but loses positive gravitational response. A [local color model](color/README.md) leaves observable low energy weight at all seven unwanted corners at strong coupling. A [flux test on the old orders](color/tension.md) misses the individual precision gate. No astronomical, particle or detector data were fitted.

### Reproduction

[Archive](../../archives/LAW-0205.zip) · [Checksum](../../archives/LAW-0205.sha256) · [Clean replay](../../archives/LAW-0205-clean.log) · [Manifest](MANIFEST.sha256) · [Lean](Measure.lean) · [Z3](algebra.py) · [Replay script](replay.sh)

Tested on x86-64 Linux with Python 3.12.16, Lean 4.19.0, g++ 14.2 with C++17, Bash and GNU tools. In a clean environment with the ZIP and SHA file run

```sh
sha256sum -c LAW-0205.sha256
unzip -q LAW-0205.zip
python -m pip install -r LAW-0205/requirements.txt
bash LAW-0205/replay.sh
```

**Proved** denotes the named Lean algebra. **Certified** denotes exact arithmetic, Z3 or interval bounds conditional on the displayed models and reductions. **Numerical** denotes synthetic samples or floating cross-checks. Model postulates, field-theory reductions and analytical limiting arguments are outside Lean. This checkpoint makes no claim of empirical discovery. The manuscript remains on hold.
