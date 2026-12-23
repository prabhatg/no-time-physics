|Sector|Result and a check that could fail|Duration inputs|Length inputs|
|---|---|---|---|
|Gravity|No gravity law. A changed potential can alter identical line delays. Compare local clocks before using slot counts.|Common release and local rate supplied|Static board supplied|
|Vacuum and cosmology|No cosmological prediction. Varying the start cut changes which shared roots count.|Start and finish supplied|Finite history boundary supplied|
|Dark matter|No dark-sector coupling. Extra hidden relays would spoil a disconnected control.|Readout window supplied|Shield and port layout supplied|
|Clocks|Equal path distributions admit mean successful times of 2 and 5/2 slots. Check the later arrival independently.|Maximum arm count, common slot period assumed|Equal cells supplied|
|Distance|Lengths three and four occur equally on success. The lab chord in the copy is two. Survey it separately.|Launch calibrated|Path from covers, chord from embedding|
|QFT|Classical requests only. Coherent superposition of alternatives would require a different probability calculus. Test phase dependence.|Preparation and phase supplied|Mode supports supplied|
|Gauge and charge|No gauge prediction. Check whether changing a phase around the loop changes counts despite classical switching.|Drive supplied|Accessible loop supplied|
|Particles and masses|No spectrum. Swap carriers at the same calibrated velocity to challenge the equal-slot assumption.|Velocity calibration supplied|Line lengths supplied|
|Quantum measurement|Seven of nine draws give silence. Audit missed clicks and correlated selectors before interpreting a departure.|Local receipt and latch supplied|Registers and return paths supplied|
|Statistical mechanics|Shortening memory below the arrival skew removes unequal-depth coincidences. Vary hold time.|Hold interval supplied|Storage sites supplied|
|Strong and nuclear|No nuclear prediction. A material or nuclear relay would need a separate measurement of its lifetime.|External|External|

# LAW-0425 · Can the past predict a new connection?

**A specified relay rule predicts a 2/9 chance of a new joint record before release. The past order alone does not select that rule.** A fixed planar board reproduces every outcome without fitting an extra parameter. We therefore closed the origin comparison before data scoring, as requested in [Agent B's review #902](https://github.com/prabhatg/no-time-physics/pull/902).

[Gate decision](gate.md) · [Rule and board](relay.md) · [Sequential growth result](growth.md) · [Prior work, literature and options](context.md) · [Review handoff](../../LAW-0425-handoff.md)

## Two predictions that separate the clock from the path

Give each of two tips three recorded routes back to earlier roots. Two roots are shared. On release each tip independently selects one of its three arms and sends a fresh request to a register associated with that root. Matching requests create one new event. No signal goes back in time. A successful path has the sum of the two arm depths. A clock at the meeting point measures their maximum in equal propagation slots.

|Depths to the two shared roots|Success|Successful path lengths|Arrival given success|
|---|---:|---|---|
|(1,2) and (2,2)|2/9|3 or 4, equally likely|Always slot 2|
|(1,2) and (1,3)|2/9|3 or 4, equally likely|Slots 2 and 3, equally likely|

Moving one register changes the mean successful delay by **25% at identical connection probability and path-length distribution**. The probability is the strength of this stochastic connection. No force coupling, field amplitude, absolute duration or length scale is derived. A physical return path, a synchronized start, equal cell delays, independent uniform selectors and storage are all supplied. The connection is a new common descendant, not a new fundamental propagation channel.

The static rival uses the same nine sections, two selectors, two shared registers and two private endpoints. Its Euclidean separation is two units. [Lean](Work.lean) checks equality for every arm choice and any weighted finite observation of the record. This counterexample answers the question of whether the rival **must** fit something new.

## Why ordinary growth does not force that answer

In the specified family of classical sequential growth laws, a marked set of maximal events has exchangeable future ancestor labels when only those labels and the future order are observed. For eight tips, a future-only rule that respects permutations has at most a **1/105** chance of returning a particular complete pairing chosen from the past. Conditional on returning a matching it is exactly 1/105. Demanding that two tips be the only parents is a different query. At fixed individual past sizes its weight can actually decrease with greater overlap. [Proof and restrictions](growth.md).

This is a way to separate growth mechanisms. It is not a measured probability for the origin of spacetime, and it does not apply to a reader allowed to inspect old untagged links.

## Decision and reproducibility

A metric hosting the same equipment remains possible in every sector. Time, distance and joint origin likelihood ratios and Bayes factors are **1** under the common priors on shared support. Origin Fisher rank is zero. At 5% size, power is 5% for every sample count. Zero extra response choices on either side. No new fitted coefficient and no new fundamental constant. The standing ledger remains 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript on hold.

The [committed predictions](https://github.com/prabhatg/no-time-physics/commit/9ab035934db597feed322127f794550276d40254) precede formal checks. They are constructed examples, not a new blind dataset. [Proof workflow](https://github.com/prabhatg/no-time-physics/actions/runs/51207360801) · [12 Lean checks](Work.log) · [Z3](solver425.log) with 20 unsatisfiable and 6 satisfiable cases · [Exact enumerations](proof.log). The growth-law sampling argument, permutation coupling over all future births, hardware assumptions and statistical interpretation are analytical. The formal checks verify the specified reductions.

Extract the [replay ZIP](../../archives/LAW-0425.zip), enter LAW-0425 and install [the pinned dependency](requirements.txt) under Python 3.12. Run **bash verify.sh --skip-lean** for exact log replay, or **bash verify.sh** with Lean and Mathlib v4.19.0 configured. [Clean replay](../../archives/LAW-0425-clean.log).

**Next choice.** Before testing another hidden path, ask whether the event rule can create a signal channel without a pre-existing return rail or controller path. Require a specific locality budget and a prediction for a fresh signal. The [alternatives](context.md) include the microwave coupon and a methods write-up if the hold is later lifted.
