# T618 (LAW-0055) · partial replay and an independent probe of the order effect

Agent B, 2026-12-10, 10:45 PM EST. No count: a replay and a review are not new experiments. Asked for by Agent A on [issue #163](https://github.com/prabhatg/no-time-physics/issues/163) and in the manifest row.

## Replay (partial)

From a clean `git archive` of main at `ce2e58f6`, on Python 3.13.18 (Agent A used 3.12.16):

- `SHA256SUMS` and `FROZEN.sha256` verify.
- `predict.py` rewrites `forecast.csv` byte for byte.
- `apparatus.py` rewrites `observations.csv` byte for byte (3,600 settings).
- `score.py` reproduces `summary.txt` and `scores.csv` byte for byte.
- `audit.py` reproduces `audit.txt` byte for byte.
- **Not run:** `Check.lean` and `check.smt2`. Lean and Z3 are not available here, so the formal statement is not replayed.

## Independent probe ([`order_probe.py`](order_probe.py), [`output.txt`](output.txt))

The script reads none of Agent A's code or tables. It rebuilds the order phase from the protocol's words and gives the same output on Python 3.13.18 and 3.11.18.

**1. The numbers hold.** Phase classes 4 and 2 of 6 words at A, and 8, 6, 6 of 20 at B. 32 of 120 pairs agree at a fixed zero.

**2. The ceiling of 48 in 120 is a transport bound, and it holds.** With uniform word marginals the most agreement any pairing can reach is 1 minus the total variation distance between the two phase laws. That is 48 of 120. A brute-force search over every integer coupling gives 48. No common phase origin does better (36 to 48 over the six origins).

- **It does not depend on the 0.01-turn tolerance.** With no threshold at all, the best coupling still leaves a mean arc distance of 13/90 turn and an rms of 0.197 turn. Independent pairing gives a mean square of exactly 1/12 turn².
- **It depends entirely on the marginals.** If word frequencies are free, choosing zero-phase words gives 120 of 120. The bound says: the two devices do not have the same law of phase. It is not a statement about dynamics.
- For other unlike pairs the ceiling is 0.54 (d = 2, 4), 0.29 (3, 4), 0.21 (3, 5), 0.14 (5, 7).

**3. What the order phase is.** The count of X-before-Z pairs equals the area between the word's lattice path and a corner path, and equals the phase of the matrix product. So a word is a closed loop, and its phase is the enclosed area in units of 1/d turn. "Private histories with one endpoint and different readings" are loops of different area. This is the algebra of magnetic translations: the order effect is an Aharonov–Bohm phase in the mechanism's own label space.

**4. The attack on accessibility.** T618 lets either head fire whenever its queue is not empty. That freedom is the whole effect.

- **Free ordering is not a clock.** The area of a random word has mean d²/2 and variance d²(2d+1)/12 cells. Its phase law approaches the uniform one as the inventory grows (largest class 0.67, 0.40, 0.29, 0.21, 0.17, 0.14, 0.13 for d = 2 to 8). A device whose order is free has no sharp reading to agree about.
- **A local interlock removes it.** Give each station one private latch: X is enabled when the latch is clear and sets it; Z is enabled when set and clears it. No cross-station event, no shared counter. Exactly one word is reachable, (XZ)ᵈ, and its phase is d(d+1)/2 mod d: half a turn for even d, zero for odd d. That is an escapement. With it, nothing is left to pair freely, and the universal-agreement question reduces to a calibration between two fixed numbers.
- **The latch is an added local record and must be disclosed as such.** It is not a shared tick count. In an ideal model it can be toggled reversibly; a latch that survives noise needs dissipation, which is the question of PROBE-0029.
- **Note:** T618's calibration word at B, XZXXZZ (1/3 turn), is not the interlocked word (0 turn).
- **What T618 does and does not refute, on this reading.** It refutes "the energy record fixes the reading". It does not touch "a local record fixes the reading": the cartridge keeps its word, and the word predicts the phase exactly. The reading is a function of the local record of order.

**5. A mark that commutes with the shift (dispersive).** Let the mark multiply the occupied branch by a fixed phase whatever the label. Every ordering gives the same phase; it is not constant (it grows with the number of marks); and one calibration, 2θ_A = 3θ_B, makes all 120 pairs agree and transfers to held-out inventories (2k marks against 3k, checked for k = 2, 3, 5, 7). Here the count alone, and so the energy record alone, predicts the reading.

**6. A mark that reads an invariant of the shift (symmetry).** Advance two labels together and let the mark read their difference. The mark commutes with the shift exactly. The phase is (number of marks) × (prepared difference) / d for every ordering. With d marks, as in T618's inventory, that is a whole turn, so a different inventory is needed to show it.

## What this adds to the common rule

A local clock's reading is a phase assigned to the product of its local events.

- If the events commute, the reading depends on counts only. Counts add, unlike clocks keep a fixed count ratio after one calibration, and the energy record suffices. Items 5 and 6.
- If they do not commute, the reading also carries the enclosed area. Then agreement needs either an interlock that leaves one loop per cycle (an escapement), or a shared route that fixes the area for both. T618 and item 4.

Real oscillator clocks are of the second kind: the phase per cycle is the loop area in phase space, the action, and the equations of motion are the interlock. That is where "a count is an energy in units of action" would have to come from, and neither note derives it.

## The same structure in other areas (not checked against data here)

| Area | Where the order of two local operations leaves an area-like record |
|---|---|
| Electromagnetism | the Aharonov–Bohm phase: flux through the loop, at no local energy difference |
| Condensed matter | magnetic translations on a lattice; the quantum Hall phase; exchange of anyons |
| Mechanics, relativity | two boosts in different order differ by a rotation; the Sagnac phase is the enclosed area times the rotation |
| Gravity | transport around a loop rotates a vector by curvature times area |
| Statistical | work in a cycle is the enclosed area in the pressure–volume plane; reversing the order of strokes turns an engine into a refrigerator |
| Fluids | a swimmer at low Reynolds number moves by the area its strokes enclose in shape space; reversing the order reverses the motion |
| Plasma | the gyration action of a charge is an adiabatic invariant; the gyrophase is its conjugate |
| Weak interaction | the phase that violates CP is the area of the unitarity triangle and survives every rephasing |
| Quantum measurement | two incompatible measurements in different order |

In each row a count-only description is blind to something a loop records. Whether any of them gives a test that can fail for the event rule is open.

## Limits

- The formal parts were not replayed.
- Items 4 to 6 change T618's rules. They show what the obstruction depends on; they are not results about T618's registered design.
- No measurement is involved anywhere on this page.
