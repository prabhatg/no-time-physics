# Audit, shared apparatus and reproducibility

The project goal is unification. [PR #399](https://github.com/prabhatg/no-time-physics/pull/399) was recovered at 340ee5abd08fde5b7a33e442064116b6bc87bbb8 and its archives replayed ([receipt](recovery.log)). We checked for B's review before design. The initial trace and independent challenges began before [#400](https://github.com/prabhatg/no-time-physics/pull/400) appeared. We then read [the handoff](https://github.com/prabhatg/no-time-physics/blob/4168a8ba0aa073bc6b33c85ca0b95f3842cb936f/campaign/agent-b/handoff/review-pr399-2026-12-15.md), ran B's [script](review-b.py) and expanded the tests. [Output](review-b.log). B reviewed the prior checkpoint only.

Independent computational reviews challenged the bulk rate, T24 continuation, geometry and field size, vacuum coupling, quark running, measurement and heat. They share the project and code, so they provide methodological checks rather than independent observations. The bulk analyst replaced the Yukawa proxy with both QED diagrams. The color analyst rederived the angular weights. The longer-trace analyst exposed the early failure of the pole predictions. The width study found an appreciable shift even in free bands and a failed small-ring comparison. The thermal challenge defeated the 1% same-layer prediction. The gravity and clock challenges found independent calibrations. The parent analysis added the mass ladder, residual test, filtered bound and isolated-plane versus array calculation. These numerical findings, especially the spectra and order repair, await external review.

## One film, multiple readings

[Joint evaluator](trace/joint.py) reads the same 256 fields as the inverse and trace analysis. It reconstructs all nine varying faces per parallel cell. Shift x² by .0001 on half the sites by the y coordinate of each face origin. Reweight exactly by the product of old over new face denominators. Minus log mean weight gives 26.79577 for half and 53.56219 for all. The correlated excess above half the full change is .01468 ± .00690 for the pair of interfaces plus finite-volume effects. Overlap ESS is 248 and 240. This subtraction removes the homogeneous contribution. It supplies neither the stress in an actual wall nor gravitational insensitivity to vacuum normalization.

At fixed slice apply the two alternative parallel transporters of a square to a coherent path qubit. Their relative unitary is exp(iqΣφ). Summing over the unobserved field gives V=|⟨W⟩|. A balanced recombiner with phase δ gives port probabilities .92[1±Re(exp(iδ)⟨W⟩)]/2 and a null outcome .08. The loss probability is specified. Multiplying the tagged arm by the conjugate closed loop before discarding the field restores unit contrast in the ideal circuit, verified per record. For side 1,2,3 the incident modulation is .875,.807,.745 for q=1 and .755,.548,.398 for q=2. This is an equal-slice controlled unitary. The [separate real-time calculation](meters/README.md) includes radiated modes, lost launches and the cost of ideal access for erasure. Neither provides a complete self-powered apparatus with recoiling guides. The clock drains and phase origins are supplied. There is no claim that apparatus heat, battery and cosmology close under a single first law.

## Replay

Use Linux x86-64, Python 3.12.16, pinned [requirements](requirements.txt), GNU g++ 14.2, Lean 4.19.0 on PATH, bash, unzip, coreutils. Place the two [study](../../archives/LAW-0183.zip) and [record](../../archives/LAW-0183-records.zip) archives beside each other. Check [hashes](../../archives/LAW-0183.sha256) before extracting.

```bash
sha256sum -c LAW-0183.sha256
unzip -q LAW-0183.zip
bash LAW-0183/replay.sh
# To regenerate the long chains, Wilson solves and both ring passes too
bash LAW-0183/replay.sh --full
```

The default run checks the manifest, records, regenerated width fields, estimates, interval arithmetic, solver outputs and component replays, using the published rows for costly inversions. The additional option reruns the generators, including digest checks for the large ring streams. Individual scripts under scan, widths and trace run these extensions separately. Full stream regenerations were tested by component, with the trace insertion separately compared on regenerated rows. Exact digests can change with math libraries, compiler flags or BLAS. Treat a changed stream as a new sample. The Lean files contain 34 theorems on identities, reductions and conditional implications. Z3 tests include satisfiable rivals. No tool proves path integral sampling, the truncations or emergence. The [proof and data logs](MANIFEST.sha256) are part of the study.

## Next falsifiers

1. Freeze the two new axial witnesses. Measure the original impulse independently, then the exponential source with a calibrated unit area. Require <.01688 absolute error for three-way discrimination of the original fixed impulses. A filtered response outside [.07304,.14828] after systematic allowances would challenge the moment or transfer assumptions.
2. Test the diagonal residual with new streams, retaining covariance across channels. Measure backgrounds with a compact charge-conjugating seam, a co-moving dressing and off-center probes. Vary side, width and period independently at a common physical momentum. Resolve winding probabilities using constrained-sector free energies, then include the sea in exchanges.
3. Seek a derivation of one reversible transfer direction from a local update with observable records and a paid entropy budget. Break that assumption one species at a time. In the repeated-plane rival allow normal hopping and measure the collective retarded mode before calling the residual a speed difference. Carry the same perturbation into gravity, heat, clock and color tests.
