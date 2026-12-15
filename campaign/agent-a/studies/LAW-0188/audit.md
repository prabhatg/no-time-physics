# Review and reproducibility

[Study](README.md) · [Protocol](protocol.md) · [Archive](../../archives/LAW-0188.zip) · [Checksum](../../archives/LAW-0188.sha256) · [Clean log](../../archives/LAW-0188-clean.log) · [Next tests](next.md)

We read [Agent B’s #410 audit](https://github.com/prabhatg/no-time-physics/pull/410) first, checked the parent [#411](https://github.com/prabhatg/no-time-physics/pull/411), [#407](https://github.com/prabhatg/no-time-physics/pull/407), [LAW-0175 equilibrium](../LAW-0175/equilibrium.md) and [LAW-0172](../LAW-0172/README.md). B’s four-species free calculation was replayed here. The fixed-physics table compares squared speeds. B's audit concerns earlier studies. These are internal tests of LAW-0188.

The core hypothesis was that the same causal support might carry charged transport and quantum matter with an area response. The same sampled orders are used across the six independent internal reviews and lead calculation. This makes discrepancies informative, but the sectors are not independent replications. The time-sorted coordinate array is an implementation index. In matrix path sums changing the linear extension conjugates every factor by the same permutation. In preparation and detector tie breaking, index choice can affect the readings. Algorithms that know the full geometry are offline constructions. The compressed commutator would change the algebra itself.

| Challenge | Check and decision |
|---|---|
| Gauge covariance might be mistaken for dynamics | Lead [continuum check](propagation.md) separates phases, direct and regular terms. The [photon reviewer](photon/README.md) imposed closed currents and an independent passive pulse circuit. Physical Maxwell identification fails. |
| The area identification may survive cutoff variation | The [gravity reviewer](gravity/README.md) used actual fixed-count paired perturbations and half steps. The normalization and spatial response disagree. Lead [charged extension](rank.md) tests the actual charged Gaussian algebra and surface selection. |
| The rank failure may be particular to the eigenbasis | Lead analysis proves the triangular obstruction and checks the index lists independently of search using integer arithmetic. The argument needs zero contact. Its converse is not claimed. |
| Absence of translation symmetry may hide species | The [spin reviewer](spin/README.md) supplied known lattice doublers, counts and true frames, positivity repair and exact row witnesses. A missing physical branch prevents species inference. |
| A good boost comparison may hide poor absolute accuracy | The [meter reviewer](meters/README.md) tested calibrated chain and volume clocks, MM dimension, finite-region obstructions and a different preparation with identical order. A metric rival survives. |
| Erasure could use a hidden active reference | The [records reviewer](records/README.md) priced battery and field overlap. The new carried reference restores a fringe but removes the background phase. |
| A commuting rival can fake color signals | The [color reviewer](color/README.md) matched individual face characters. A commutator distinguishes the rival. Independent local propagation is unresolved. |

The lead worked from the [common order generator](common.py), [seeds](shared.py) and [initial design](protocol.md). Reviewer-specific protocols and hash lists are included. [Rank and entropy](join.md) followed the neutral leakage measurement. [Detector selection](detector.md), [fixed-tip error floor](tail.md) and [full thinning](thin.md) are exploratory follow-ups, not independently preregistered discoveries. The fixed-tip experiment uses new points. The charged thinning comparison reuses the main sample. No reported agreement establishes an observational fit.

## Verification boundary

Eight Lean files include 67 named theorem declarations. [Minor](Minor.lean) proves the abstract kernel elimination. [Hops](Hops.lean) certifies integer rounding, phase and attenuation reductions. The other six are linked in the sector reports. Z3 checks real and integer implications, witnesses and countermodels. [Exact binary-coordinate verification](verify.py) is separate from formalizing the field equations. [Symbolic differentiation](continuum.py) and the rational Weyl witnesses are further checks. Our limit, entropy, probabilistic and continuum derivations are mathematical arguments with stated hypotheses. The proof kernels do not certify the entire simulation or a unified theory.

[Johnston](https://arxiv.org/abs/0806.3083) supplies the starting propagator. [Sorkin and Yazdi](https://arxiv.org/abs/1611.10281) motivate the double cutoff. [Higher-dimensional comparisons](https://arxiv.org/abs/2008.07697) motivate testing alternative budgets. We do not treat any dimensional extrapolation as a unique regulator. The [earlier area argument](https://arxiv.org/abs/1505.04753) fixes spatial volume, which differs from fixing a whole diamond count.

## Replay

Debian 13 x86-64, Python 3.12.16 and [pinned packages](requirements.txt), GNU g++ 14.2, Lean 4.19 on PATH, bash and unzip. In a new directory containing the ZIP and its checksum run

~~~bash
sha256sum -c LAW-0188.sha256
unzip -q LAW-0188.zip
bash LAW-0188/replay.sh
~~~

The [entry point](replay.sh) checks files and frozen inputs, generates all 72 orders from seeds, runs every component with single-threaded BLAS, verifies the proofs, rebuilds the extrema code and compares scores, certificate lists, figure and raw records. Components run concurrently. Numerical records use pinned versions and formatting, with the tolerances in each component replay, including the gravity eigensolver. Other platforms can differ in last bits and degenerate eigenvectors. The ZIP contains the code, inputs and scored records. Dense transient matrices are regenerated. Links into previous studies and archives resolve in the repository. The old stack is retained, no merge or manuscript work.
