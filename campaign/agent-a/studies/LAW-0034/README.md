# LAW-0034 · Can local exchange select a common phase scale?

Two active conversions restricted three clock responses to the proportions **1, 2 and 3 modulo 17** when a collision preserved the full interaction energy for every input and shifted a local record additively. Only one rule survived after fixing the response of A. On separate routes, the three clocks still needed matching accumulated inputs. A nonlinear collision passed the same calibration and energy tests yet violated the ratio. This is a quantum model and a counterexample, with no laboratory measurement or canonical allocation.

[Primary registration](https://github.com/prabhatg/no-time-physics/issues/103) · [Nonlinear challenge before the primary run](https://github.com/prabhatg/no-time-physics/issues/103#issuecomment-7585463568) · [Follow-up registered after the primary run](https://github.com/prabhatg/no-time-physics/issues/103#issuecomment-7585533701)

![Search and reunion results](phase.svg)

## What changes at a local event?

A has a vacuum and one excitation. B has a vacuum and two ladder levels. C carries a single excitation shared coherently between sites L and R. For the interference readout each also has a vacuum reference. A contact shifts a 17-state cyclic register by a, b, l or r per excitation. A vacuum contributes zero. Shifts add on compound states in the primary model. They represent dimensionless phase increments only when the incoming register has a definite Fourier label k. A shift by g then multiplies that branch by exp(2πikg/17). The executor uses a position-basis permutation and evaluates the complex amplitudes after the collision.

A register in a definite pointer position instead distinguishes vacuum from excitation perfectly for a nonzero shift. Tracing it out gave zero local interference visibility. The choice of record state matters. The number 17 makes exhaustive search and full-turn aliases easy to inspect. It is an assumed alphabet, with no implication of a fundamental time quantum. There is no supplied step duration, shared elapsed-time signal or update number in a clock's rule. State preparation, allowed causal order, the record labels and the collision unitary are supplied.

## What the energy test forces

The resonance cells have bases (AB,L,R) and (AL,AR,BB). Their bare energies are 3 and 4 respectively, in model units. On C's two sites the internal mixing energy is (I−X)/4. The symmetric C state couples to AB with matrix element 1/2, and AC to BB with 1/3. Choosing these two resonances supplies the relative excitation structure. This study tests whether a record interaction must respect that structure. It does not explain why nature supplies those resonances.

For a degenerate register the work-free condition for **every** joint state is U†(H⊗I)U = H⊗I. This is stronger than a zero mean work measurement on one preparation. If a matrix element between configurations i and j is nonzero, conjugating it by a controlled register shift leaves a relative shift equal to the difference of their responses. Thus the responses at its two ends must agree. This gives, modulo 17,

- C hopping requires l = r.
- AB ↔ C requires a + b = l.
- AC ↔ BB requires a + r = 2b.

Substitution gives b = 2a and l = r = 3a. Removing one reaction restores one free response. The exact search uses the support of the energy operator, and a separate dense-matrix check uses its actual coefficients on five examples. [Full table](enumeration.csv) · [Survivors](solutions.csv)

| Preserved terms | All settings | With a = 1 |
|---|---:|---:|
| Bare energies | 83,521 | 4,913 |
| Plus C hopping | 4,913 | 289 |
| Plus either one conversion | 289 | 17 |
| Plus both conversions | 17 | 1 |

For the rival (1,3,4,4), the lower AC ↔ BB eigenstate exposed a work cost of **+0.302577** and dark probability **0.453866** at k=4. A bare-energy check gave zero within roundoff. For (1,2,3,3) both values vanish within 10⁻¹¹. A physical apparatus would have to resolve the exchange energy and account for preparation, switching, recoil and work supplied by the device. In the model a chosen unitary is tested for symmetry. A microscopic mechanism that produces that unitary is still needed.

## What survives separation?

A fresh local register is used for each contact. The experiment prepares the three clocks separately, propagates them with the calibrated rule, and computes both conversion fringes at reunion using the vacuum-referenced amplitudes. The schedule only selects which local event to process next. All 60 allowed orders of the matched route produce the same readings. [Paths](paths.csv) · [Detailed results](result.json)

| Incoming k lists for A, B, C | Residues in seventeenths of a turn | Dark probability at each conversion |
|---|---|---:|
| [1], [1], [1] | 1, 2, 3 | 0 |
| [2,2], [1,1,2], [4] | 4, 8, 12 | 0 |
| [2,2], [1,1,2], [3] | 4, 8, 9 | 0.277131 |
| Matched lists plus 17 unit contacts on A | 4, 8, 12 | 0 |

The matched lists have equal signed totals by design, even though the numbers of encounters differ. No law in this experiment forces that equality. The final row also shows that endpoint phases alone cannot count total turns. Earlier event records would be needed to recover them.

**Observer control.** A disconnected two-state memory stayed in its initial state both under an idle history and a k=4 interaction on A. A later interference test had dark probability zero for the idle history and 0.453866 after the contact. An unchanged observer record is compatible with physical changes elsewhere. The model makes no claim about subjective awareness.

## Where the argument fails, and an operational test

The second collision applies a phase with residue F(k,Q) = kQ + k(k−1)Q(Q−1) modulo 17 to each configuration of total bare charge Q. At fixed Q the phase is common, so it preserves the complete energy operator. At k=1 its readings are 1,2,3. For separate single contacts at k=4 the additive rule gives 4,8,12 while this rule gives **4,15,16**. Joint and separate contacts can differ despite exact energy conservation. The dense operator residual was below 2×10⁻¹⁵.

The follow-up allows the compound phases x, y and z of AB, AC and BB to vary independently of the single-clock phases. At one fixed label, setting a=1 leaves 17⁵ settings. The two energy conditions x=c and y=z leave 4,913 choices. Prepare each pair as a product of equal vacuum/excitation superpositions. In this diagonal, coherent model the concurrence of a pair with phases u,v and joint phase w in residue units is |sin(π(w−u−v)/17)|. It vanishes precisely when the joint phase adds. For BB we assume the symmetric ladder can be implemented with two separately testable two-level slots. The test also requires a phase reference and control of other sources of entanglement.

| Product preparations required to stay separable | Surviving settings |
|---|---:|
| None | 4,913 |
| Any one | 289 |
| Any two | 17 |
| AB, AC and BB | 1 |

The nonlinear rival predicts AB concurrence 0.526432 at k=4. The additive law predicts zero. [Enumeration of the product tests](separability.json)

This criterion assumes the collision is diagonal and the outgoing state is pure at fixed label. Absence of entanglement is an extra testable condition. Interactions can create entanglement. Even agreement at every fixed label leaves the dependence on k open if the cyclic-shift law is relaxed. For example a phase proportional to k²Q is additive in Q while its accumulation depends on how a stream is divided into contacts. The next independent challenge is to hold the local total fixed, vary its partition, and determine whether the same measured transfer law predicts the unwrapped readings.

## Verification and scope

Use Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, Lean 4.14.0 and libz3 4.13.3. Run in a fresh copy with Lean on PATH.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python experiment.py
python separability.py
lean Exchange.lean
python formal.py
python figure.py
sha256sum -c SHA256SUMS
```

Each enumeration.csv row fixes a,b,L. The final 17 columns select R. The five low-to-high bits of each integer mark survival for both, first only with hopping, second only with hopping, hopping only and bare energies. result.json gives totals and then counts at a=1. The formal files verify the algebra given the response equations. Lean checks exactRates, select17, admissible17, oneReactionFreedom, invisibleTurn and separatedRates17. Z3 finds the selected model satisfiable, excludes another solution at a=1 with both reactions, and exhibits the one-reaction rival. The matrix physics, observer controls and amplitudes are computational checks. The simulation predicts no independent distance, gravitational redshift or universal proper time.
