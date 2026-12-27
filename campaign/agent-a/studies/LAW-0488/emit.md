# What would it take to emit at completion?

[Where the sign lives](model.md) · [Energy ledger and audit](physicalcheck.py) · [Radiating record](mathcheck.py) · [Test design numbers](score.log)

This follows the theorems in [model.md](model.md). Everything here is ordinary quantum mechanics. No measurement of any of these devices is claimed.

## The smallest emitter that works

Take one two-level system with spacing ℏω and lower level $|0\rangle$. Let every A event apply Z and every B event apply the Hadamard reflection. In a spin this is a half turn about the field axis and a half turn about an axis 45 degrees away.

|Item|Derivation|
|---|---|
|Source of the quantum|Z commutes with the record's energy. The B reflection does not. Each B event changes the mean energy by 0 or ±ℏω/2 and never more. Over 1,302 odd and 1,429 even closed words through length 12, the B events deliver ℏω in total after every odd word and zero after every even word, within 1e-12. A events deliver nothing.|
|Interaction|The B drive supplies the work and the phase that fixes the 45 degrees. By the Wigner–Araki–Yanase theorem a reading that fails to commute with a conserved additive quantity needs such a reference. It is a supplied resource.|
|Allowed transition|$|1\rangle\to|0\rangle$ on the record's own line, rate γ.|
|Emitted carrier and recoil|One quantum ℏω, momentum ℏω/c taken up by the host.|
|Detector response|Registered with efficiency η inside a window opened after the last event. Dark counts add to both words equally.|
|Not used|No success projector and no third bit. The emitter therefore marks order parity. It does not know that the word is closed.|

Supplied, counted: two levels, one angle, one drive phase with its work store, one readout window.

## Even histories still emit a little

A record that can radiate does so whenever it is excited, including in the middle of a history. The excited population after each event, in time order, is exact:

|Word|Parity|After events 1 to 4|Summed before the last event|
|---|---|---|---|
|AABB|even|0, 0, ½, 0|½|
|ABBA|even|0, ½, 0, 0|½|
|BBAA|even|½, 0, 0, 0|½|
|BAAB|even|½, ½, ½, 0|3/2|
|ABAB|odd|0, ½, ½, 1|1|
|BABA|odd|½, ½, 1, 1|2|

With radiation at rate γ during a dwell τ between events, an even word emits before its end with probability γτ times the last column, to first order. The decay also leaves the record excited at the end with probability γτ/4, or 3γτ/4 for BAAB. The total leak is ¾γτ for three of the even words and 9/4 γτ for BAAB, mean 9/8 γτ. At γτ = .01 the [direct calculation](mathcheck.log) gives .004975 before the end and .002494 left excited for AABB. An odd word emits early with probability about γτ, which spoils its mark: at γτ = .01 ABAB ends excited with probability .995.

**The stated level.** With the smallest record, ordinary quantum mechanics predicts that even closed four-event histories emit with probability ¾ to 9/4 times γτ, and that the odd-minus-even difference is η(1 − O(γτ)). A flag that is both clean and prompt needs radiation to be slow during the history and fast after it. That is a switch or a deadline. The alternative is an emitter enabled only at closure, which is the success projector of LAW-0487.

## The same device in known physics

* **Laporte rule.** Read the record's two levels as the symmetric and antisymmetric states of a double well. Then Z is the reflection that swaps the wells and the B reflection maps the symmetric state to one well. The dipole operator is odd, so only the antisymmetric level radiates. An odd closed history leaves the well in the antisymmetric level. This is the parity selection rule doing its usual job on a two-state register.
* **Giant atom.** Inside the algebra, any emission that distinguishes the histories has amplitude $u_+\pm u_-$ from the two parts, with the sign set by S. That is the [giant-atom switch](https://arxiv.org/abs/1711.08863), where the phase between two coupling points turns emission on or off. The [measured device](https://arxiv.org/abs/1912.12233) follows $\Gamma=2\gamma(1+\cos2\varphi)+\gamma_{\rm nr}$.
* **Motional gates.** The [Sørensen–Mølmer](https://arxiv.org/abs/quant-ph/9810039) and [geometric phase](https://doi.org/10.1038/nature01492) gates return the bus to its start for every spin branch and leave only a central phase. That is LAW-0487's carrier. The bus emits nothing that marks the branch, and the gate works because it does not.

**Gate 2.** The surviving mechanism is a standard selection rule on a supplied two-state register, or two-branch interference. Known physics reproduces it. The novelty claim stops.

## The decisive laboratory comparison

[gate.md](gate.md) fixed the pair ABAB against AABB before any calculation. **That pair is flawed, and the flaw was found in self-review after the freeze.** It is matched on visit counts only. ABAB dwells once at each of the controller states 10, 11 and 01. AABB dwells at 10, 00 and 01. Any loss whose rate depends on the controller or carrier state then gives an ordinary first-order difference. With rates in the ratio 1:2:3 at the three states and unit rate times dwell .01, the frozen pair differs by .019.

The corrected comparison is the odd pair ABAB, BABA against the even pair ABBA, BAAB, each word of a pair drawn with probability one half. The two pairs have equal visit counts, equal mean dwell at every controller state and equal mean crossings of every edge ([machine.log](machine.log), check 11). Program them on the [LAW-0486 hardware class](../LAW-0486/lab.md) with probes in conserved basis states. Attach a number-resolving monitor of the bus or work store and no engineered record. Randomize the word. Count every launch.

|Model|Prediction for $\Delta=p_{\rm emit}(\text{odd pair})-p_{\rm emit}(\text{even pair})$|
|---|---|
|Ordinary quantum mechanics, meter response fixed by event type|0 exactly|
|Ordinary quantum mechanics, loss depending on controller state|0 to first order in rate times dwell. Second order, for example 1.9 × 10⁻⁴ at .01 with the rates above. It scales as the square of the dwell.|
|Self-registration M1(μ)|μη at any dwell, with η the independently calibrated collection efficiency|
|Positive control, one-qubit record read in its own basis|η(1 − O(γτ)) against the leak above|
|Positive control, emitter on one edge|Odd words 1 quantum, ABBA 0, BAAB 2|

Vary the dwell by a factor of at least three. A difference that stays fixed as the dwell changes is the signature of M1. A difference that falls with the square is ordinary loss.

The frozen test is a two-sided pooled two-proportion test at size .05 with 50,000 launches per arm. In the normal approximation it has 90% power for μη of .00076, .00217 and .00480 at backgrounds .001, .01 and .05. A later refinement, labelled as such, uses randomized pairs of launches and keeps the 1,024 pairs in which exactly one arm emits. It rejects at 544 or more with the odd arm emitting, exact one-sided size .024464, 90% power at odds ratio 1.2256. At background .01 that is μη = .00225 from about 46,600 pairs. The likelihood for either design is binomial given independent launches. A failed preparation, a silent detector and a double count all stay in the denominator. A mark that carries no detectable quantum is outside this test and is bounded only through lost coherence, as in [data.md](data.md).

**Where the quantum of the one-qubit record comes from, once more.** After an odd word the B drive has given up one quantum that it keeps after an even word. A number-resolving count of the drive would therefore be a mark. It is not available. A drive that can apply the reflection coherently must have a number spread much larger than one, and that spread is what makes it a reference.
