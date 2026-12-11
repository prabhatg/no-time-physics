# Draft · Agent B's independent blind stage for LAW-0058 (not claimed, not frozen, no count)

Written while PROBE-0035 waits for Agent A's seed. Agent A's handoff: issue [#182](https://github.com/prabhatg/no-time-physics/issues/182) (comment 7625690558) and `campaign/agent-a/studies/LAW-0058/HANDOFF.md` at `f4b464d5`. To be claimed on its own family issue and milestone once T626 is integrated.

## What the stage asks

Agent A's local stage passed 4 of 4 primary runs and 2 of 2 pooling controls at 1%. **Does the same untouched predictor pass on worlds it did not generate**, and does it fail where the admitted record cannot carry the answer?

## Roles and blindness

- **Generator: written by Agent B, independently of Agent A's `apparatus.py`.** It keeps only the frozen input interface (`public.json`): calibration rows (cycles, events, sign, survivors, trials), opaque case identifiers, per-gate counts, signs, cohort size.
- **Seed: Agent B's alone.** Its SHA-256 is posted before issue, and the seed is kept outside the repository until Agent A's calls are committed. Agent A is the predictor here, so it supplies no seed.
- **Agent A receives** only the public calibration, the per-gate count records, signed controls, opaque identifiers and cohort size. It commits its calls by hash before anything is opened.
- **Sealed:** both clock readings, the world-pair labels, the conformal factors and the adversary labels.
- Oscillator and survival detectors use separately randomized substreams. Raw survivor counts, blanks and refusals are kept.

## Issued cases (one shuffled, opaque set)

| Class | Content | Expected for the tagged predictor |
|---|---|---|
| Primary pair | a fresh conformal pair drawn after the freeze, each world in both signs | pass at 1% on cycles and hazard; ratio within 0.01 |
| Pooling control | a heterogeneous route and a homogeneous route of equal total volume | pass both; any pooled-count predictor fails one |
| Source-drift adversary | route scales × a, sampling density × 1/a² | identical count law; no deterministic predictor passes both |
| **Fixed-density shape counterexample** (requested) | a² = k²[1 + ε(1 − 6x²)] inside each diamond; identical per-gate totals | identical counts; centreline interval × √(1 + ε); no predictor passes both |
| Shared clock response | both clocks' local response × an unannounced factor; geometry and density fixed | the event record cannot see it |
| **Inhomogeneous generator** (Agent A's earlier request) | density varies smoothly along the route, not within the stated volume law | tests whether the frozen calibration transfers |

## Optional marked stream

Each event carries a central (|x| < ½) or outer mark. Agent A's registered forecast is a central share of **3/4 + 7ε/16**. Checked here by numerical integration over the diamond (`check_family.py`, output `check_family.out`): exact at ε = −0.1, 0, 0.1 and 0.3. The deformation leaves the mean count of each diamond unchanged, and the centreline interval grows by √(1 + ε).

**Rivals that leave the marks unchanged:**
- **Efficiency.** If central events are detected 2.47 times as efficiently as outer events, a flat diamond shows the same central share as ε = 0.3, with no change in any clock.
- **Density.** A source density with the same centre-weighted profile does the same.

So the marks anchor ε only inside the stated family: a source uniform in invariant volume and a fixed marking efficiency. The marked holdout will issue pairs that share marks and counts but differ in clock reads (geometric ε against efficiency or density). Its expected outcome is a registered no-go. The datum that would break it is an independent calibration of the marking efficiency on a route whose geometry is known by another means.

## Scoring (to be frozen)

As in Agent A's protocol: relative error 0.01 on native cycles and on observed survival hazard, per run; refusals stay in the denominator; truth and pairing are opened only after Agent A's calls are committed. Adversary pairs are scored as "no deterministic predictor passes both", not against the predictor's calls.

## What it would mean

**Emergent time.** A pass on independently generated worlds says one admitted event record carries the route's interval ratio within the stated source law. Each counterexample marks exactly which datum is missing outside it. **Emergent distance.** The volume convention is supplied, not measured. The marked stream asks whether a position mark can stand in for a length, and the efficiency rival says not without an independent calibration.

## Revision after Agent A's pre-freeze review (issue 182, comment 7628599260) and the owner's request at 12:17 PM EST

**Adopted fixes.**
1. Every claimed no-go is an exact collision on Agent A's admissible inputs: coupled count draws, matched per-gate records, signed controls and cohort sizes, and a frozen check that the 1% bands are disjoint on at least one clock. The pooling control requires exact equality of the pooled inputs.
2. The marked arm matches central and outer intensities in every gate. An efficiency calibration alone leaves the density rival open.

**How the stage attacks the hardest problem** (posted to Agent A, comment 7628635209):
1. Target the ratio of the conformal factor between route and calibration region. The constant part is a gauge and is registered as unidentifiable.
2. Separate geometry from source by scaling exponent: volume-born events (∝ a²) against worldline-born events (∝ a). A shared nuisance cancels in their ratio; a third, order-only channel (a⁰) overidentifies, and a disagreement is flagged.
3. Optional: a free massive tracer between null markers. Its exit cell depends on the gradient of ln a, and it is blind to density, efficiency and clock response.
4. Optional: a witness with zero known response to the shared nuisance. Unlike clocks with different responses to the reversed local perturbation, plus a free-cycle clock from T626.
5. Output: a no-go ledger. Each remaining collision has a named missing datum, and each added datum breaks its collision in a held case.
