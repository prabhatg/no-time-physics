# Review, provenance and LAW-0180

**Recovery.** [LAW-0178 #391](https://github.com/prabhatg/no-time-physics/pull/391) at 0f73f26efd72603f3c63f54faddfdf986bc296e3. Confirmed ZIP SHA-256 9c09996884606fa3a29f4888a79eab63d50099cb1284dbfcb06b5b254c5afc7d, fresh extraction and identical [replay](recovery.log). No review was present on the initial check. The [primary freeze](https://github.com/prabhatg/no-time-physics/commit/6373a5426a8599593832e11db3a6faff593e63fa) preceded the first spectral scores. [Agent B #392](https://github.com/prabhatg/no-time-physics/pull/392) then arrived and accepted the previous checkpoint. All ten additions were considered. B's reviewed study is LAW-0178, not this one. External review of LAW-0179 is pending.

## Challenge ledger

Each listed reviewer is an independent internal implementation or analysis in this research session. The study design was available to each. The additional protocols were hashed locally without external timestamps. Reusing scores is disclosed below and in the linked reports.

| Challenge | Information shared and decision |
|---|---|
| [Exact ring](ring/README.md) | Reviewer received the proposed Hamiltonian and coefficients without numerical scores. Full finite current calculation validates linear response and finds the fixed-occupation projection obstruction. The parent uses minus orbital phase as canonical coordinate. The reviewer uses orbital phase and the opposite hopping sign. |
| [Charged source](ward/README.md) | Independent static and actuator derivation. The later paired-path check saw the modal implementation. Open paths shift the torus harmonic. Adopt paired paths with cancelling total current. Distinct endpoint dressings defeat uniqueness. |
| [Compact exchange](compact.log) | Parent response to projection objection. [Initial extension](extra.md) and [corner test](junction.md) preserve charge and permit neutral exchange, but remove common link sensitivity. |
| [Boundary](heat/README.md) and [vacuum](vacuum/README.md) | Reviewer knew the previous heat scores. The initial projected commutator had the wrong smearing restriction, corrected with a retained witness. The 128³ update reuses the parent modes and the independent boundary implementation. No gravity identification from contact alone. |
| [Clock and work ruler](clocks/README.md) | No new parent scores supplied before design. A count monitor loses events while retaining phase. A second tag test uses B's known target. A shear survives all work records. |
| [Profile](profile/README.md) | Prior reader and previous tests supplied. All 48 new connected rivals pass the previous gates. A strengthened pair of gates fails on eight newly generated adaptive examples. The early implementation errors and failed first hybrid are documented. |
| [Color response](color/README.md) | Same ring reviewer after B, with parent reduction available. Full face matrices reproduce the spectrum. Tangent colors share a speed only at linear order. Noncommuting holonomy fails. |
| [Receiver](readings.md) | Parent tests use independent sparse evolution and exact integer propagation. A positive early pulse survives the rounding challenge. The [fixed-N aperture](fixed.md) is a new mean criterion selected after two-loop scores. A width-5 pass does not establish exact locality. |
| [Work and recoil](recoil.md) | Parent follow-up after pulse scores. A mobile source changes the ledger. The measured quantity proposed is a transition moment. Direct independent laboratory measurement is pending. |

The original exact-time and locality aspirations fail. Numerical values of the old and new field energies cannot be compared without a unit convention. The pressure on a physical support, the local gravitational stress and its response to energy confinement are unmeasured. No claim of an exact non-Abelian dynamics or a proof that matter cannot propagate in another theory.

## Formal boundary

| Suite | Lean theorems | Z3 unsat | Z3 sat |
|---|---:|---:|---:|
| [Parent](Waves.lean) and [guards](guards.py) |29|24|6|
| Ring |9|9|3|
| Ward |9|10|2|
| Color |0|5|2|
| Clocks |0|8|4|
| Heat |0|9|1|
| Profile |0|6|1|
| Total |47|71|19|

Lean identities are over integers, including polynomial coefficients after clearing factors. Logs print dependencies. A missing library lemma for nonnegative squares was replaced by a sign split. Z3 checks the stated algebra, including conditional bounds and explicit witnesses. No proof holes or solver unknowns in the replay. The oscillator construction, analytic continuation, moment and gravity arguments are mathematical derivations, not fully formalized quantum field theory. The real-space early response uses rational arithmetic. Spectral sums, work tails, entropy, sampling and detector envelopes use finite precision. The historical recovery log is provenance only. The new archive regenerates the current study, not its predecessor.

## Proposed LAW-0180 • mobile matter in a physical charge sector

Retain the same ring response as a calibration. Permit **mobile charged defects** with an oriented flux register carrying the Gauss mismatch. Derive the actual electric Hamiltonian in the constrained Hilbert space through a controlled elimination or a noncommuting link algebra. An unconstrained oscillator can store a field but a frozen phase cannot. Paired transfers on a link erase the very phase needed for charge response. A candidate must evade both obstructions with the same mechanism.

Ask for a charged branch and two transverse branches with the same limiting characteristic speed without tuning a second hopping. Compare the moving-defect dispersion, Coulomb coefficient, nonlinear π flux, adjoint commutator and the held-out paired transport work (6 versus 5.36631). Keep N fixed. Derive an energy current and a gravitational redshift test including battery, interaction and recoil. Require the early-window and delayed detector checks at a second footprint and realistic noise. Apply the same state to all ten sectors. Test a charged clock separately from a static material span. Hold the manuscript.

**Requests for B.** Independently attack the sign and normalization of the induced inertia, the harmonic and endpoint constraints, the exact short-time tail, the translated source moment and the absence of a mobile branch. Try a smaller fixed-cost detector, a different charge dressing and an independent six-chain discriminator. Check the step from the isolated orbital to the projected many-body system before further particle fits.
