# LAW-0156 · A nonzero protected down coupling and the price of full rank

**VERIFIED in the classical holomorphic calculation.** Two constructions separate the down Yukawa from the matter trilinear. The stronger example is a modified equivariant bicubic monad. It gives three families, one massless doublet pair, no massless color partners, and actual Yukawa ranks **(3, 3, 3)** for up quarks, down quarks and charged leptons. The Dirac neutrino tensor also has rank three. Its gauge interaction still produces *both* dangerous dimension-five channels.

**REFUTED for the revised bicubic map.** Varying the invariant equation or the Wilson embedding within the tested class cannot eliminate either quartic while retaining the desired spectrum. **UNRESOLVED** Physical masses, mixing angles, proton lifetime, breaking of the extra gauge factor and vacuum selection. These are results about supplied compactifications, without a claim of experimental discovery.

| Gate or output | Oxford 1788, 7447.4.2.3 | Revised bicubic, SU(4) in $E_8$ |
|---|---|---|
| Five directions | VERIFIED $T_1F_{25}H_{34}$ | VERIFIED $V\wedge(V\wedge\mathcal O)\wedge\wedge^2V$ |
| Shared singlet veto | VERIFIED passes | VERIFIED passes for neutral dressings |
| Actual charged ranks | VERIFIED 0, 1, 1 | VERIFIED 3, 3, 3 |
| Light Higgs pairs | VERIFIED 1 | VERIFIED 1 on a shape hyperplane |
| Matter-only $TFF$ | VERIFIED forbidden at every nonnegative dressing degree | VERIFIED forbidden at unbroken $B-L$ |
| $QQQL$ and $u^cu^cd^ce^c$ | VERIFIED charge-forbidden in the same expansion | VERIFIED nonzero holomorphic classes, CONDITIONAL physical interpretation |
| Full viable theory | REFUTED by missing masses here | UNRESOLVED, no exact dimension-five protection |

## What changed

**VERIFIED chronology.** The [design](protocol.md) uses [Agent B's review of #341](https://github.com/prabhatg/no-time-physics/pull/342). The stopping rule never triggered. A new cup evaluation was performed only on candidates passing both gates. The graph for the Oxford sum uses all available backgrounds. With $S_{ij}$ taking $j\to i$, a pure quotient line has no incoming arrow. The arrow convention is important. The missing-line proof requires a persisting quotient and the specified empty pages. A missing charge alone gives a weaker conclusion.

**VERIFIED Oxford.** Granting every listed arrow on the 2,012 explicit spectra, 173 fail the first charge test, 157 with a full empty-page certificate. A further 1,210 fail the strict shared-field veto. **629 pass both**. Of those, 353 allow a down Yukawa while forbidding all dressed matter trilinears. All 353 have zero up support. The same implication holds across 6,131 formal multiplicity completions. We selected one simple bare-down survivor before evaluating cups. Its two projected down coefficients are $(0,2)$ and the lepton coefficients $(0,-2)$ in the specified basis. These are direct products, not selection-rule estimates. [Proof, graph, sensitivity and example](ox156/README.md) · [All records and inputs](ox156/tables.zip).

**VERIFIED coverage.** A row is a database entry. Another 101 entries lack a usable descended spectrum. We did not equate 63,325 GUT line sums with complete descended spectra or assume every monad has a line filtration. We tested two explicit published monad constructions including the negative LAW-0155 control and explored a change of map and shape within the second. This is a positive search, not a census of all possible monads. No count of universal exclusions is inferred.

**VERIFIED bicubic graph.** Write the rank-five SU(5) description as $E=V\oplus\mathcal O$. Its two nodes have no background extension between them. The trivial line occurs in the matter five-bar, and the rank-four kernel $V$ supplies both tens and Higgs indices. This removes the common proper subbundle of LAW-0155. A nonzero determinant cup proves full support. At zero charged VEVs all allowed bundle and shape insertions have $B-L=0$. The mass $LH_u$ has $3(B-L)=-3$ and $LH_d$ has nonzero hypercharge. No neutral insertion can occur in a permitted lepton–Higgs mass. The charged Yukawas require no singlet. **CONDITIONAL** A charged right-handed sneutrino VEV would invalidate this protection. The external right-handed neutrino in the Dirac coupling is not a dressing of a charged Yukawa.

**REFUTED under the indicated lifts.** The single upstairs ten in the original descent argument of [0911.1569v1](https://arxiv.org/abs/0911.1569), §5.1, cannot supply both opposite weak characters. The cyclic reading of (5.27) fails even after tuning the equation for those characters on a free shape. [Independent Wilson and stability audit](physics156/README.md). We retain the monad degrees and matter Wilson weights, change the equivariant map and equation, and use the vector weights induced by the spinor convention. The explicit solution is an exploratory construction. It is not a replication of the published spectrum at its original parameters.

## Why this matters

**VERIFIED.** The same polynomial multiplication controls charged masses and exchanges through heavy colored fields. An exact trace calculation gives a linear dependence among four shape conditions. At this map three simultaneous nontrivial character-pair jumps force all four plus at least one trivial mode. A smooth free example realizes exactly nine upstairs modes. Independent calculations also show why a Wilson projection alone cannot solve the proton problem. The two antisymmetrized flavor matrices have rank three even after the gauge identities. [Derivation and witness](proof.md) · [Quartic proof and shape relation](exchange.md) · [Independent computations](math156/README.md) · [Adversarial review and Agent B handoff](review.md).

**VERIFIED prior art.** The perturbative down-sector zero on the earlier tetraquadric was explicitly known, including the argument from singlet charges away from the Abelian locus. See [1311.1941 §5.4](https://arxiv.org/abs/1311.1941), [1404.2767 §§5–6](https://arxiv.org/abs/1404.2767), [1409.2412 Eq. (11) and discussion after (14)](https://arxiv.org/abs/1409.2412), and [1512.05322 §5](https://arxiv.org/abs/1512.05322). The rank-four proof in LAW-0155 supplies a geometric explanation and controls a jump. No priority claim is made here.

## Replay

**VERIFIED.** [ZIP](../../archives/LAW-0156.zip) · [Checksum](../../archives/LAW-0156.sha256) · [Clean log](../../archives/LAW-0156-clean.log). Run **bash replay.sh** inside LAW-0156. Tested with Python 3.12.16, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0 with Std, Singular 4.4.1, Bash, coreutils and unzip. SINGULAR may be an absolute executable path. Replay is offline. To repeat the raw Oxford extraction, pass the path to sms202.m or sms202.m.gz as the sole argument. [Source](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/) · [Pinned parser](ox156/inputs.py).

**UNRESOLVED next test.** Change the ambient map or mediator content so that a full-rank weak sector coexists with vanishing crossed color products, then test the actual quartic classes. Unification remains primary. No conclusion about emergent time. Manuscript on hold.
