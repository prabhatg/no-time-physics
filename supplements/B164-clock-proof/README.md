# A coupled clock diamond and an order-independent terminal counter

These checks were added after scoring. They verify algebraic steps used to interpret two finite models.

On a shared bond, A at occupancy (a,b) advances the phase by 1+kb; B advances it by 1+(k+d)a. Applying A then B versus B then A gives the same endpoint occupations, yet total phase differs by exactly d. The first Z3 query proves this identity over arbitrary real coefficients. Over integer tick subdivisions, Lean verifies the additive step and the impossibility of one forecast equaling unequal required readings. Decomposing a rectangular path into adjacent interchanges gives the observed dnm extreme-path difference. The clock obstruction applies to forecasts given only the endpoint. A time or proper interval that depends on the full material path remains compatible with this result.

In the threshold chain consider a legal run and any comparison firing vector whose residual occupancy is stable. At the proposed first firing in excess of that vector, the site itself has already fired up to its comparison count. Its neighbors have not exceeded theirs. Its available charge must then be at most one, while firing requires at least two. Lean's no_first_excess and the second Z3 query certify this inequality. Lean also proves mutual_least_counts for two count functions when both pointwise inequalities hold. The induction on finite legal histories, dissipation at the boundary and the application to the full synthetic system are mathematical arguments in the B164 report; the individual algebraic lemmas are the scope of the machine checks.

Run `python3 verify.py /path/to/lean` with Lean 4.14.0 and the Z3 4.13.3 shared library. [Lean lemmas](Contacts.lean) · [Z3 queries](contacts.smt2) · [Executed replay](replay.txt)

[Fresh-copy verification](verification.md) · [B164 experimental report](../../docs/B164.md) · [B164 theory update](../../docs/theory-after-B164.md)
