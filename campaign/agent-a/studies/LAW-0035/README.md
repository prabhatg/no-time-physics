# LAW-0035 · What makes a clock insensitive to packet grouping?

A clock can receive one packet of four units, two of two, or four of one. **One rule survived two sets of local energy checks.** Its phase depended on the total content alone, modulo a full turn. It passed all 65,535 ordered divisions of totals from one to sixteen. A competing response passed every test at total sixteen alone and failed 58,880 groupings. A second total revealed the difference.

This is an unallocated mathematical and simulation pilot. [Advance prediction](https://github.com/prabhatg/no-time-physics/issues/105) · [First-run error and correction](https://github.com/prabhatg/no-time-physics/issues/105#issuecomment-7585894026)

## The physical condition

The earlier [three-clock study](../LAW-0034/README.md) selected the relative phase responses 1, 2 and 3 at a fixed incoming label, subject to assumptions on how excitations combine. Here an integer n represents actual packet occupation. Mapping that occupation to a clock input is an additional assumption. A single packet gives clock A a phase f(n), B twice that and C three times that. An empty packet contributes zero. A memoryless diagonal encounter makes separate packets contribute sequential phases. The form of f is left free after calibrating a single unit.

Let a local exchange couple two ways to distribute a total N among two modes. One excitation can move from the second mode into the first. The bare energies agree. The two configurations are coupled by a real interaction matrix element J = 1/4 in model energy units. The tested clock contact preserves the complete exchange energy for every state if and only if it gives those two configurations identical phases modulo a turn. This follows by conjugating the off-diagonal energy matrix element by the diagonal phase gate. Checking bare packet energies alone accepts every rule in this family.

Define dᵢ as the additional phase for increasing a packet from i−1 units to i. Exchanging one unit from a packet of N−x into a packet of x then changes the phase by

    Δ = d_(x+1) − d_(N−x).

If the incident coherent pair is the lower exchange eigenstate, the probability of finding it in the upper port is sin²(Δ/2). Its energy increase is 2J times that probability. A signed quadrature gives sin(Δ). A physical test would need to account for work from switching, preparation, recoil, uncontrolled records and the phase reader. The simulation supplies their idealized interaction matrix and readout. [Numerical link checks](links.csv)

## Why the neighboring total matters

At N = 16, the checks equate opposite entries of the increment list. For example, d₁ = d₁₆ and d₂ = d₁₅. At N = 15 they also require d₁ = d₁₅, d₂ = d₁₄, and so on. Combining these reflections equates each increment to its neighbor. Thus f(n) = n f(1) modulo one turn. The reflection argument applies to arbitrary phase increments, including continuous unit complex phases. The discrete 17-value grid is used to count alternatives.

| Checks after fixing vacuum and one unit | Responses on the grid |
|---|---:|
| Eight links at total 16 alone | 410,338,673 |
| Add seven links at total 15 | 1 |
| Drop any one of those 15 links | 17 |
| Instead, test the first mode empty at each total from 2 to 16 | 1 |

These are exact rank counts over the field with 17 elements. The last design compares each increment directly to the first. All 15 constraints are needed within each stated design.

## Three clocks and the remaining ambiguity

| Response in seventeenths of a turn | A takes [4] | B takes [2,2] | C takes [1,1,1,1] | Groupings that miss |
|---|---:|---:|---:|---:|
| Linear | 4 | 8 | 12 | 0 |
| Squared packet size | 16 | 16 | 12 | 62,542 |
| Linear except f(2) = 6 and f(14) = 10 | 4 | 7 | 12 | 58,880 |
| Linear plus floor(n/2) full turns per packet | 4 | 8 | 12 | 0 |

A miss means that the accumulated phase differs from a single packet of the same total. The three clocks agree on which groupings miss because 1, 2 and 3 are invertible modulo 17. The third response gives an upper-port probability of **0.991487** at N = 15, x = 1 and an energy increase of **0.495743**. The last response is invisible to every terminal phase and work test here. For example a single two-unit packet adds one extra turn relative to two single units. Unwrapped histories require a separate turn record or an independent bound on increments.

## Forecast error and experimental precision

I predicted that the two-total design could amplify a per-link error ε into 120ε at label 16. **That sharpness prediction failed.** I treated the calibrated increment as an endpoint of the comparison chain. It is one link inward. Summing distances to the calibrated increment gives 106. The error at each vertex is bounded by distance times ε, and assigning precisely those errors simultaneously attains the bound. Z3 verifies both signs and excludes larger errors on a consistent unwrapped branch.

| Design | Worst error for ε = 0.001 rad | Sufficient ε for 0.01 rad at label 16 |
|---|---:|---:|
| Two totals | 0.106 rad | 0.00009434 rad |
| Empty first mode | 0.015 rad | 0.00066667 rad |

The empty-mode design tolerates about 7.07 times as much error in each comparison at equal count of links. These are adversarial bounds on calibrated **phase differences** for A with exact unit calibration. A threshold for B or C in its own phase units must account for its multiplier. Photon counts and detector noise are outside this bound. Neither design meets 0.01 rad with ε fixed at 0.001.

![Two schedules compared by distance from calibration](error.svg)

## Implication for the time program

If two clocks already receive equal total input, coherent energy preservation across the tested local exchanges can explain why grouping that input differently leaves the relative reading unchanged. The model leaves open why two independent clocks on the same path should acquire equal totals. It also assumes a scalar, memoryless phase response and no unobserved record distinguishing alternatives. There is no elapsed-time variable in the contact rule and no independent spatial measurement. The next challenge is to let a local memory retain information between exchanges and ask which observations constrain its effect.

## Replay

Use Python 3.12.16, NumPy 2.3.5, Matplotlib 3.10.8, Lean 4.14.0 and libz3 4.13.3. Run in a fresh copy.

```sh
sha256sum -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python packet.py
python audit.py
lean Partitions.lean
python bounds.py
python figure.py
sha256sum -c SHA256SUMS
```

[Totals 1–15](totals-1-15.csv) and [total 16](total-16.csv) store one row per ordered partition. Bit i of cut_mask cuts after unit i+1. Columns give accumulated A residues. [Results](result.json) retain the failed registered multiplier. The independent audit reconstructs each row and counts failures with a recurrence over final packet size. Lean's adjacentTotals checks the two-reflection implication for any type of increment. linearLift and regroup check exact integer accumulation. The Z3 queries in bounds.smt2 concern real increment errors with unit link tolerance. Each triple tests positive attainment, negative attainment and violation. These checks do not establish the physical hypotheses. Figure bytes may depend on rendering versions.
