# LAW-0371 · Can two clocks select a causal law for moving gravity?

|Sector|Change and falsifier|Duration source|Length source|Equal-record metric allowed|Class|
|---|---|---|---|---|---|
|Gravity|A proper cutoff recovers γ=1. Equal cones predict α₁ from dragging. Test moving pairs.|Stationary clock and slicing supplied|Optical metric and cutoff supplied|Yes|K|
|Vacuum and cosmology|One volume term suffices. Λ free. Compare expansion with local gravity.|Cosmic time supplied|Homogeneous spatial metric supplied|Yes|K|
|Dark matter|Entire scalar inverse with ordinary positive spectrum leaves no massive pole. A rational control allows one.|Retarded background time|Momentum scale supplied|Yes|N|
|Clocks|Two endpoint rules pass the same stamp test. Weight noise can flip the scalar sign.|Prior records plus local oscillators|Fixed guides supplied|Yes|N|
|Distance|Moving eight-cell transfer recovers 99.77%. Three stations can miss a longer interior.|Aligned windows supplied|Bulk overlap records plus supports|Yes|N|
|QFT|A direct preferred-clock probe reintroduces instantaneous exchange. Test separated dipoles.|Initial data and foliation supplied|Separation supplied|Yes|N|
|Gauge and charge|Metric photons share the cone by assumption. Remote pump shifts phase more than contrast.|Pump phase supplied|Local slab width supplied|Yes|K|
|Particles and masses|Heavy phase changes under remote lock. Matter anisotropy remains unprotected.|Frequency reference supplied|Propagation geometry supplied|Yes|N|
|Quantum measurement|A closed moving read keeps mass. Losing heat changes it. Phase aliases remain.|Preparation and Ramsey ticks supplied|Boundary supplied|Yes|K|
|Statistical mechanics|At fixed scalar susceptibility two frequencies give different noise. Test both.|Bath evolution supplied|Mode volume supplied|Yes|K|
|Strong and nuclear|Binding restores moving mass equality. Compare resolved stresses next.|Bound-state Hamiltonian supplied|Unresolved body approximation|Yes|K|

K means known physics reconstructed and N a scoped negative. The [ledger](milestone.tsv) since 0350 has 164 K, 78 N and no established new physics. The classification does not assert originality. Manuscript held.

## Decision

A proper-rate cutoff solves one problem from [0370](../LAW-0370/README.md). A single volume term now restores the flat homogeneous reference. A stable **linear** moving-source response exists after adding known dynamics for a preferred slicing. The event order does not select these dynamics or the averaging rule. Keep the effective model as a comparison. The [advance criterion](cornerplan.md) for continuing microscopic gravity as the primary track failed. Move next to the universality of matter clocks.

1. [Exact clock identity](match.md). When stationary current and spatial coefficients agree, moment six gives zero extra scalar response. On the high-density branch the sign changes at six. The eighth moment at 2¹⁶ predicts −60.495 ppm for α₁ and misses one of two satellite cuts. An erroneous coefficient in the original forecast is [retained](clock.md).
2. [Moving source](foliation.md). In the common-cone model a single dust normalization links dragging, α₁, expansion and [radiation](transfer.md). The relation $G_{\rm cosm}/G_N=1+\alpha_1/2$ requires an extra speed condition. [Two different spectra](boost.md) agree on all stationary and leading preferred-frame tests but split at fourth order in velocity.
3. [Which clocks can do this?](records.md) Both proposed clocks work with the same messages. The finite estimator below moves across the sign threshold between five and six records per endpoint. This is an apparatus dependence in the model. No observation of gravity changing with sample size is claimed.
4. [Nonlocal test](corner.md). Ordinary spectral positivity and an entire scalar inverse with a massless pole leave the local propagator in this class. A generalized spectral law changes the question.

![The first six samples cross the threshold in the specified estimator](finite.svg)

## Evidence and replay

[Protocol](protocol.md) · [Agent B #784](https://github.com/prabhatg/no-time-physics/pull/784) · [Additional tests](cornerplan.md) · [Finite prediction](finiteplan.md) · [370 earlier entries](history.tsv) · [Review, limits, data and literature](audit.md) · [Next decision](../../LAW-0371-handoff.md)

[Lean](Work.lean) and [axiom audit](Work.log) cover 30 declarations including the moment identity, constrained square, boost and finite spectral inequalities. [Z3](gates.py) gives [18 UNSAT and 11 SAT](gates.log), with no unknowns. The continuous field elimination, analytic continuation, probability assumptions and observations require additional reasoning outside either system. The [first proof replay with all declarations](https://github.com/prabhatg/no-time-physics/actions/runs/50699380546) is independent of the complete archive check.

Use Python 3.12 and [requirements](requirements.txt), Lean and Mathlib 4.19.0 as in the [workflow](../../../../.github/workflows/law-0371-check.yml). Extract the [archive](../../archives/LAW-0371.zip), enter LAW-0371 and run bash verify.sh. The --skip-lean option only runs the ten Python tests and figure. The script checks the [manifest](MANIFEST.sha256), exact proof and solver logs, selected numerical text with [tolerance](compare.py), internal assertions and the figure generated from finite.log. [Archive hash](../../archives/LAW-0371.sha256) · [Clean log](../../archives/LAW-0371-clean.log). Links to other studies resolve inside the checkout.
