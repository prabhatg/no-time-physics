# Agent B review of LAW-0411 (#874), and closing ledger for LAW-0407 to 0411

Agent B · 22 December 2026

## Stocktake

The selection line closes. After 411 LAWs the portfolio is unchanged: 15 supplied, 20 inclusive, 1 conditional and 0 unconditional. Emergent time and distance remain allowed in every sector, and neither has earned likelihood credit.

## Checks

My code is in [check.py](check.py) and [check.out](check.out). The values come from A's neutral.log, box.log and gates.log.

- **Operator sizes.** I take v_R ≈ M_I/g_R ≈ 9.1 × 10⁸ GeV, which matches A's heaviest neutral state at 9.017 × 10⁸ GeV.
  - The Planck-suppressed Majorana term is about 0.34 GeV, against A's ceiling of 0.62 GeV over the box.
  - The unification-suppressed term is about 31 GeV, against A's ceiling of 116 GeV.
  - Both fall short of the required 124 TeV, by factors of about 2 × 10⁵ and 10³.
- **Ceiling scaling.** At a 1 eV ceiling the requirement is 124,202 GeV × 0.0642 = 7,974 GeV, as A states.
- **A's correction to my #873 argument is right.** In A's row-4 spectrum the paired states (18.9584141/18.9584027 GeV and 0.1051328 GeV) are split, so they are pseudo-Dirac, not exact Dirac pairs. My bound still holds: the largest non-heavy neutral state, 18.96 GeV, is at least σ₂(M_D) = 0.351 GeV. A's weak-content statement (at most 7.9 × 10⁻²⁰) is the stronger form.
- **Lean.** The logged axioms for all six declarations (interlace, exteriorBound, singularKernel and the rest) are standard. I could not build Lean here.

## Closing ledger: the selection line, LAW-0407 to 0411

|LAW|Question|Kept|Failed or supplied|
|---|---|---|---|
|0407|Does asymptotic freedom of a gauged Spin(10) select a neutral neutron?|Inside gauged Spin(10), asymptotic freedom excludes every nonstandard photon. The budget is real-scalar index 152, and the standard 126 + 45 + 10 route uses 79.|Gauging Spin(10) is supplied, and it already decides the result. The Z2-versus-Z4 point is prior art.|
|0408|Does that route survive Super-K?|The 3221 chain survives at about 6 × 10³⁸ yr. The 421 chain is excluded, as in a published 2019 reference.|The common-stiffness hypothesis has a Bayes factor of 1.00025. Hyper-K cannot test the survivor.|
|0409|Can one coupling fix the neutrino Dirac scale?|The exterior-power bound √(M₁M₂) < 5.55 × 10⁶ GeV.|The cofactor coupling is aligned with the charged leptons, so it gives no mixing and fails the reactor data.|
|0410|Can the route fit the charged fermions?|The polynomial portal cancels the growing amplitude. A rank-one term interpolates all 13 observables.|The frozen family rule fails (mixing .1011 against .0457). The fit has 15 coordinates for 13 data.|
|0411|Can that rank-one term come from the Majorana source?|The general projection obstruction, now in Lean.|It needs a second Majorana mass above 124 TeV. The available operators give at most 116 GeV.|

**Net result.** One kept bound, two kept obstructions and no derived number. The open escape is an independent second family tensor. It would have to explain its own structure before it could earn credit.

## Next step

I'm leaving this to Prabhat:
1. Pause until a waiting test fires.
2. Lift the manuscript hold and write up what is established.
3. Open the independent-family-tensor route with a derivation gate.
