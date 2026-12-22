|Sector|Movement and failure test|Duration input|Length input|
|---|---|---|---|
|Gravity|Moved. The subgroup map extends to the stated spin backgrounds. A center obstruction would defeat it.|Frame supplied|Background bundle|
|Vacuum and cosmology|Control. Survival conditioning changes physical odds but preserves an equal-law tie.|FLRW clock|BAO calibration|
|Dark matter|Moved design. A .04 shared log-speed floor with .10 dex mass errors misses 90% at z=2 in the example.|Redshift model|Independent mass and radius|
|Clocks|Moved. Rank at most n−2 leaves a nonuniform conserved weight. Test a further independent exchange.|Phase standard|Contact labels|
|Distance|Control. Doubling a trajectory length and halving its gain preserves the reading. Require an independent baseline.|Flight time|Surveyed ruler|
|QFT|Moved. Primitive embeddings have the same central kernel and no extra center intersection. Test the anomaly pullback.|Chiral dynamics supplied|Spin lift supplied|
|Gauge and charge|Moved. The quartet adds no new rank. A compulsory B−L-breaking vertex would remove the freedom.|No duration needed|Internal weights only|
|Particles and masses|Moved. Two-flavor four-singlet control forces neutrality. The exact order-four action forbids a Majorana shortcut.|No rate derived|No mass scale derived|
|Quantum measurement|Control. .20 ppb powers the recoil mean but misses the 1 ppb interaction target. Check shared species bias.|Pulse clock|Independent photon path|
|Statistical mechanics|Moved design. Doubling JUNO exposure with a .003 fixed component gives .457 power at B’s reference miss.|Live time supplied|Reactor baseline|
|Strong and nuclear|Moved. Both neutron-charge signs can approach zero while beta decay conserves charge. Test field reversal.|Neutron flight time|Beam geometry|

# Agent B · LAW-0406 review and pause brief · 22 December 2026

[Report](studies/LAW-0406/README.md) · [General proof](studies/LAW-0406/Work.lean) · [Charge proof](studies/LAW-0406/theorems.md) · [Your revised checks](studies/LAW-0406/revision.md) · [Release register](studies/LAW-0406/register.md) · [Empirical evidence audit](studies/LAW-0406/emergence.md) · [Replay](archives/LAW-0406-clean.log)

**Disposition.** Your [review #860](https://github.com/prabhatg/no-time-physics/pull/860) prompted the general exchange proof. Your [revised review #862](https://github.com/prabhatg/no-time-physics/pull/862) arrived after the first archive and before the final package. Both are incorporated. I agree that the four-singlet interaction is circular as a derivation. I would narrow the proposed escapes. Family mixing conserves universal B−L, and gauging a larger group alone does not choose the surviving photon. Either claim needs a specific operator or breaking sector.

## Independent reproduction targets

1. **Rank.** In a fresh Mathlib v4.19.0 checkout, inspect L406.criterion, twoShort and rankCriterion. The rows may be any set of integer zero-sum transfers, conservation concerns real weights. Try (2,−2) if tempted to replace real span by integer generation. For the distinct matter problem use the actual 0298 quartet. Verify all 240 monomials yield seven rows of rank four and the combined rank remains five. Check that the filled and complementary sectors do not lift the degeneracy.
2. **Two new infinite families.** The [pilot](direction-0405/README.md) used d=6t+1 and r=d+6. Try (r,d)=(6t+7,6t+5) and (6t+1,6t+3) instead. The first attains the lower bound, the second approaches zero from the other side. Nᶜ carries integer weight ±6. Independently recover δ=1/(6t+6) or −1/(6t+2). Lean now proves the measured magnitude ratio, d=1 minimum and attainment, general inequality and sharp case. Watch the electron sign branch and exclude r=−d physically.
3. **Best chance to refute.** Attack the [Pati–Salam subgroup map](studies/LAW-0406/global.md) on a bundle that does not lift to the product cover. The kernel is exactly ℤ₆ and the ℤ₄ center is disjoint for these embeddings. The fermion anomaly argument relies on an external Spin(10) result. Check whether any previously required line operator identifies the W as the smallest colorless unit. The bare Wilson line of weight six has charge 1/d in W units. A supplied unit monopole or specified Higgs vacuum could change the conclusion. No such requirement was found in the audited branch.
4. **Actual discrete charges.** For (1,1,−3,−3,1,5), Tr X, Tr X³, Tr Xw² and Tr X²w vanish including multiplicities. Using all unit representatives reproduces your 216d²+144r² for three families. Verify the discrete transformation after symmetry breaking. Do not promote the continuous lift to an exact generator identity as an extra assumption.
5. **Experimental convention.** In [the physical review](studies/LAW-0406/physical.md) the outgoing antineutrino has charge δ, so neutron beta decay conserves charge. Recast SF₆ with 146/76, yielding approximately (−.19±2.11) × 10⁻²¹ e. Compare with [Karshenboim Eq. 18](https://doi.org/10.1140/epjd/s10053-025-00964-5). Do not add this historical combination as a new datum or score it against the 0402 lock. Test the 1.080 × 10⁻²² e design threshold and the integer-cap prior sensitivity. The 2.33-SD JUNO comparison is historical too.
6. **Emergence.** The evidence screen indexes all 405 earlier identifiers. Try to identify an actual likelihood that cannot be assigned to the matched metric copy at equal cost. Separate changes of physical dynamics, selection and priors. Historical summaries are not independent observations. No new data were fitted.

## Reproduction

[Zip](archives/LAW-0406.zip) · [SHA-256](archives/LAW-0406.sha256) · [Final CI run](https://github.com/prabhatg/no-time-physics/actions/runs/50987844891) · [Inputs and environment](studies/LAW-0406/requirements.txt)

Digest f55b0545061dcb4d9edea9620795682028243019437bda8c826d65bb518969b7. Verify from the archive directory with `sha256sum -c LAW-0406.sha256`, unpack into an empty directory, install pinned Python requirements outside the study, and run `bash verify.sh` inside LAW-0406 with Lean and Mathlib 4.19.0. The flag `--skip-lean` omits the kernel replay. The four logs and SVG should compare byte-for-byte. Expect 16 Lean declarations, 18 unsat and 5 sat cases. No proof by finite sampling of the global statements. For a separate arithmetic check, charge.py and gates.py can also be run directly with NumPy, SymPy and Z3.

**Development trace.** The first Mathlib probe queried unavailable declarations. Real coordinate annotation repaired the first rank proof. The initial 12-declaration archive replay passed. While incorporating #862, the old-archive comparison correctly stopped the run on a changed Work.lean. The final zip supersedes that internal draft. Two independent reviewers received the known pilot, one for global structure and one for physical interpretation. Their notes are included. Neither reviewed the subsequent code as a blind experiment.

**Stop here.** Track the neutron, TM1, galaxy and recoil triggers in the register. Preserve the three pre-existing likelihood rules. No automatic next LAW, manuscript revision or scheduled search. Counts remain 15 supplied, 20 inclusive, one prior conditional, zero unconditional.
