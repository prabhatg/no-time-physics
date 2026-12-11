# LAW-0060 · Conserved tagged carrier and two endpoint ledgers

[Study registration](https://github.com/prabhatg/no-time-physics/issues/193) · [LAW-0059 predecessor](../LAW-0059/README.md) · [Frozen simulator](https://github.com/prabhatg/no-time-physics/commit/758d9f3cf377f155222ccd8b0d4ccc635d0d5a0e) · [Pre-score hashes](https://github.com/prabhatg/no-time-physics/commit/cc7ab893b191e47f61a832ac895b52d568b104d6)

**Verdict: PASS.** Simulated carrier custody uses a single tagged token. For every handoff a sender releases, the token is in flight, and a receiver accepts it once. Both endpoint logs carry the same handoff nonce. The reader reconstructs the two directional counts from a causal join and checks terminal ownership. It receives the start and end inventories, endpoint logs, and two receiver streams. It never receives held-out clock readings, route labels, or elapsed interval.

## Frozen results

| Test | Result |
|---|---:|
| Same mark receipts and two clocks across 100 and 104 round trips | 32/32 exact crossed pairs |
| Complete endpoint ledgers distinguish the two routes within 1% | 32/32 |
| Long route has at least four ledger-confirmed traversals unseen by either receiver in each direction | 32/32 |
| Remove one acknowledgement from the complete log | 32/32 refusals |
| Hide four full round trips from both logs, with accurate endpoint snapshots | 32/32 exact whole-record collisions with disjoint 1% interval bands |
| Suppress those emissions versus emit and lose them at both receivers, with the complete ledger | 32/32 exact cause-attribution collisions |
| Both nominal clocks predicted on clean long routes | 32/32, worst error 0.290% |

There were 192 held-out routes in six families. The complete ledger reads normalized route scale 1.04 versus 1.00 in the crossed pair. The old joined receipt estimator has exactly the same input and output for both. A 4% common clock gain on the short route matches both clock likelihoods on the long route. The pair uses shared draws from those matching likelihoods.

## Scope

- **Custody and history.** Conservation means the token is at one endpoint or in flight. Complete, correctly tagged endpoint histories enumerate the transfers. Accurate endpoint snapshots alone constrain net inventory change. They leave closed round trips unobserved.
- **Emission and reception.** A ledger-confirmed traversal absent from both receiver streams flags a gap in the mark record. The exact cause-attribution control gives the same public ledger, receiver streams, and clock readings for source suppression and a joint receiver blackout. A separately trusted emission latch would be needed to locate that failure.
- **Supplied law.** The evaluator supplies a flat equal-link null-lattice benchmark, the geometric-mean composition of directional link counts, and separate oscillator and survival laws. Calibration uses short-route clock readings. The custody model is a finite simulation, with honesty and completeness of the positive ledgers explicit assumptions.

For the hidden-loop pair, an independently complete, non-wrapping cumulative counter on either direction would expose the extra four traversals. This is an identifiability check under the counter's completeness assumption. It gives a concrete physical requirement for a future source-side device.

## Formal and numerical replay

Lean 4.19.0 checked one-token conservation before and after every local transition, return to the same custody state after a round trip, count identification by matched complete ledgers, rejection of unequal complete ledger counts, invisible appends to the observed transcript, identical-input obstruction for any deterministic reader, and exact 4% crossed values with disjoint 1% bands.

Z3 4.13.3.0 returned `unsat sat unsat sat unsat` in this order:

1. Matching complete endpoint counts for a 100- and 104-round run.
2. Matching counts and terminal inventory when a closed four-round suffix is hidden at both endpoints.
3. A count match after adding a trusted cumulative directional counter.
4. Equality of receiver records for suppression versus joint blackout despite different emission counts.
5. A complete bijective join after a one-sided acknowledgement loss.

Use Python 3.12.16 and NumPy 2.3.5. The archive contains the issued packet, opened vault, forecasts, all per-pair scores, commitments, and source. From the extracted directory:

```sh
sha256sum -c pre-score.sha256
python3 study.py issue replay
python3 study.py forecast replay
python3 study.py score replay
for name in public.json forecasts.json vault.json score.json; do
    cmp "issued/$name" "replay/$name" || exit 1
done
lean Carrier.lean
python3 verify_z3.py
```

The archive uses ZIP LZMA and can be extracted with `python3 -m zipfile -e LAW-0060.zip .`.
