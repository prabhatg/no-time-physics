# Scoring rule (written before any item was scored)

Score for each dimensionless number:

S = P × W × h × U

- **P, premises.** Product over the premises a derivation still needs. Each premise gets one class:
  - `mech` 0.5: a candidate mechanism is already in the record and has not failed a test;
  - `failed` 0.2: a mechanism is in the record but its tested closure failed;
  - `none` 0.1: no mechanism anywhere in the record;
  - `nogo` 0.02: the record holds a no-go theorem or a refutation for the whole class.
  - A number already derived has P = 1.
- **W, power.** Probability that public data available within about a year reject a wrong value at 5% two-sided. It is 0 where no observable separates the number.
- **h, held out.** 1 if the comparison data arrive after a public freeze; 0.5 for a retrodiction of a value already measured.
- **U, unification.** Sectors touched divided by 11.

**Threshold, fixed in advance.** T = 0.5 × 0.5 × (2/11) = 0.045. This is the score of a benchmark number that needs one premise with an untested in-record mechanism, has power 0.5, is held out and touches two sectors.

**Decision.** A number is picked only if S ≥ T at baseline and S ≥ T/2 at every corner of the moderate box:
- each P class ×0.5 to ×1.5;
- W ± 0.1;
- h and U as given.

If none clears, recommend pausing new derivation lines until the waiting tests get data.

**Sensitivity also reported, not used for the decision.**
- Generous corner: P classes ×2, W + 0.2, h = 1, U replaced by √U.
- For each item, the premise probability it would need to reach T at its best W and h.
