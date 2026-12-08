# T20 · Two directed contact words in a coherent interferometer

## Question and apparatus

Extend the directed S–A and S–B contact words to two spatial paths of an ideal interferometer. Launch in one input port with excitation S and the marker clear. A balanced real Hadamard sends the carrier equally down two paths. On each path read its word from left to right. Each letter j applies a positive-generator contact exp(−i θ_j X_Sj), identity on the spectator. The evaluator's one-contact cosine/sine are (4/5,3/5) for A and (12/13,5/13) for B. There are no reverse hops or repeated contacts except as written in the words. The lower path traverses k copies of the same phase plate; a single copy multiplies its amplitude by (3+4i)/5. An identical real Hadamard recombines the two paths into ports + and −. Detector outcome, material analyzer and (if recorded) marker are the only reader inputs. Distinct preparations measure incompatible analyzers.

With the marker off, both paths leave its state 0. With it on, a reversible controlled flip changes marker 0 to 1 on the lower path before recombination. Either discard the record (on, unread) or condition on its path-basis outcome (on, upper or lower). The accepted material matrix for a given port and any selected marker class is unnormalized per original launch. Its trace is probability P. Report the signed B reading Q_B=−2 Im D[B,S]/P and per-launch numerator s_B=−2 Im D[B,S]. Zero-probability outcomes have undefined conditional Q_B. Also retain all complex entries of D and the other material quadratures and populations.

## Calibration and prediction lock

No route in the holdout bank is used for calibration. Independently prepare each isolated one-contact specimen in S; measure transfer population and signed Q_j. Infer sin θ_j and cos θ_j on the specified 0<θ_j<π/2 branch and check the generator orientation with Q_j. The calibration of the phase plate uses only equal empty paths with one plate. With the real Hadamard, 2P(+)-1 gives Re z. Inserting an independently supplied −π/2 reference shift on the lower arm before recombination makes 2P(+)-1 give Im z. Record the four calibration settings. Treat the reference phase, beam splitters, and identical repeatable plate and contacts as supplied hardware.

From the calibration, fold the two words separately to give material vectors u and v. Predict a port with sign σ=±1 by D=(u+σ z^k v)(u+σ z^k v)†/4. For a written and discarded marker the candidate predicts D=(uu†+vv†)/4 at each port. For a read marker keep only its term with the same denominator. The competing classical route mixture uses these same ordered, calibrated word evolutions, assigns each path probability 1/2 and each output port probability 1/2, and lacks the interference term even with the marker off. This is a stronger control than a predictor based only on the numbers of A/B contacts.

Readout words and plate settings are fixed before scoring. Complete all candidate and mixture probability, signed-numerator and conditional-B forecasts with exact rational arithmetic, then hash the prediction table and calibration before running the independent controlled, full path × material × marker circuit. Keep integer fractions to permit verification at exactly dark outcomes. The held-out evaluator constructs local rotation matrices via explicit matrix exponentials and scores both outputs without passing the folded candidate vectors into it.

## Held-out bank and scoring

| Name | Upper word | Lower word |
|---|---|---|
| order | AB | BA |
| repeat | AAB | BBA |
| unequal | ABB | AA |
| identical | ABA | ABA |

Take k in {0,1,2,3,4} for each word pair, both ports and each of the four marker selections. All readings and probabilities are dimensionless. Evaluate in the fixed order above; no random inputs, search or fit. Require the absolute difference between the coherent candidate and the independent evaluator for every probability and signed numerator to be below 10⁻¹¹ and for every defined conditional reading to be below 10⁻¹⁰. For exact zero-probability rows require P<10⁻²⁴ and leave the conditional reading empty. Confirm conservation across ports and across marker labels to 10⁻¹¹, nonnegative spectra to 10⁻¹¹ and the full-matrix sum of read marker branches equals the unread matrix to 10⁻¹¹.

Require on the **unequal** word pair with the marker off and the + port that (a) the k=0 and k=2 probabilities both exceed 0.05, (b) their signed B readings differ by more than 0.05 in magnitude, and (c) their port probabilities differ by more than 0.10. Every phase-blind prediction for those fixed words and port incurs a worst absolute error at least half a witnessed split. On the same pair require max discrepancy of classical-mixture versus actual coherent P across the declared settings and ports above 0.05 and max defined Q_B discrepancy above 0.05 among P>0.05. With the marker written and unread, require the mixture to predict every probability, numerator and defined reading within the same tolerances. Positive/null controls: for identical words and k=0, the − port is exactly dark with the marker off and P=1/2 with an unread marker. Retain missed thresholds, all settings and any failed numerical checks.

This directed, phase-controlled circuit tests local ordered words and their coherent recombination. It supplies the geometry, splitter phases, contact order, source, phase convention and unitary dynamics. It has no reversible chain or irreversible first-click collection as in T16, and assigns no emergent elapsed time to the paths. Physical action angles, including any time/action conversion used to realize them, are inputs. Neither laboratory data nor finite-shot statistical resolution are assumed.
