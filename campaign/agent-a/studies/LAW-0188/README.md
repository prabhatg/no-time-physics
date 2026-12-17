# LAW-0188 · Can one Lorentzian causal order carry charge, gravity and a fermion?

**Partly. A common order supports gauge-covariant propagation, quantum records and calibrated clocks. The tested theory fails as a unified dynamics.** Two requirements that looked compatible separately become inconsistent when imposed on the same field. At the tested mode budget a scalar commutator cannot keep all its causal links and spacelike zeros. The fermion attempt cannot satisfy both exact affine propagation and the chosen quantum positivity condition.

[Rank proof](rank.md) · [Charged propagation](propagation.md) · [Error floor and averaging](thinning.md) · [Gravity](gravity/README.md) · [Fermions](spin/README.md) · [Audit and replay](audit.md) · [Next](next.md)

We followed [Agent B’s 50-law audit](https://github.com/prabhatg/no-time-physics/pull/410). The three-family compactification, the conditional gravity argument and the positive lattice transfer previously used different substrates. Here the reference input is **72 common Lorentzian orders** in 1+1 and 3+1 dimensions, with 12 independent histories at each of 128, 256 and 512 points per fixed diamond. The shared files supply the same point sets, order, connection convention and seed mapping. The [free Euclidean comparison](control.md) closes the speed question at the level of a numerical control. Its squared-speed spread times L² reaches 52.57 as B reported.

## What the common substrate reveals

For each link supply a U(1) phase. The charged scalar propagates along causal chains. Use its retarded matrix to construct a charged Sorkin–Johnston state and its commutator. This joins the charge and entropy calculations on one field. The field does not determine the geometry or source the applied electromagnetic field. The [Weyl test](spin/README.md) uses the same orders and connection, while its spin representation and normalization are additional assumptions.

Consider r mutually incomparable events with distinct partners connected by covers. Order the pairs so every later event in the first list is incomparable to all earlier partners. Then exact spacelike zeros and zero contact leave a triangular cross matrix with nonzero diagonal. The commutator must have rank at least **2r**, whatever the link phases or longer-path dynamics. The [proof and certificates](rank.md) apply even to a different compression scheme.

![Causal rank lower bounds on the shared orders](bound.svg)

In 3+1 at 512 events the tested cutoff keeps 106 modes per charged block. Every sample requires **at least 280**, some 306. At that budget, keeping the zeros would require extinguishing at least 87 to 100 selected link responses. The actual cut gives a spacelike norm fraction .333. The larger two-dimensional Sorkin–Yazdi threshold is not excluded by this rank argument. Its measured spacelike norm fraction is .059. This concerns replacing a microscopic field by its projection. An entropy regulator need not itself govern propagation.

A [second construction](rank.md) retains the original commutator and reads a nondegenerate subset of event pairs. It obtains finite entropies with exact spacelike zeros. Its spatial deformation slope has the **opposite sign** from the flat-area prediction, −9.79±1.02 versus +14.89 for the first selection. The measured algebra changes with the shape. This rules against that particular detector rule as a universal area source.

## Does the gauge field give one cone?

All **1,258,719 comparable pairs** enter the propagation matrices. The two continuum comparison bands use subsets of those pairs. All 72 gauge tests and 72 Aharonov–Bohm tests pass. In two frames, charge and a massless Lorenz-component proxy reach the same measured support boundary in all 144 comparisons. This agreement is largely enforced by link incidence.

The [independent photon](photon/README.md) uses conserved loop currents. A passive delayed response is possible with an added contact term. The order-only version is silent in vacuum. The vacuum-capable alternatives respond in the strictly timelike region where the free 3+1 flat Maxwell control requires a null. Thus **a physical photon and a shared limiting speed remain unestablished**. In 1+1 there is no transverse vacuum photon.

A second problem concerns amplitudes. For fixed timelike tips in 3+1, the first mass-squared derivative of the flat propagator is proportional to an integer number of two-link paths. Its continuum target in count units is $3\pi$. The [mean tends to that target](thinning.md), but relative RMS cannot fall below 5.2448% asymptotically for the raw coefficient. Averaging over subsets restores mean-square convergence for this coefficient under independent uniform sampling. At 2,048 points the estimated RMS drops from 34.32% to 12.69%. The same approach worsens the finite-density full charged result. Neither result is a continuum proof for an interacting photon.

## Ten sectors, with time and length tested separately

Numbers below refer to the largest population in 3+1 unless indicated. Uncertainty is across histories. A pass applies only to its named observable.

| Sector | Decision | Duration input or reading | Distance input or reading |
|---|---|---|---|
| [Gravity](gravity/README.md) | **Fails area response.** Neutral entropy slope .300±.248 versus 1.612 at fixed counts. Conditional $G/\ell^2=4.4335$ per real scalar, ranging 2.066–13.268 with cutoff. Independent copies divide G by their number. | Directed order plus global state and imposed shape | Embedding fixes the waist, density and normalization |
| [Vacuum and cosmology](scores.log) | **Count control passes.** Poisson variance/mean target 1, measured variance/input mean 1.003. No Λ prediction. | Count changes need a specified region | Four-volume scale supplied |
| [Clocks](meters/README.md) | **Longest chain fails 10%.** RMS 30.98% at rest and at rapidity log 2 for duration .45 of the outer span. Volume clock passes at 3.43/4.30% on held-out records, fails at shorter span. | Interior chains or counts give relative duration after calibration. No intrinsic arrow. | Calibration uses fixed tips and homogeneous density |
| [Distance](meters/README.md) | **Fails 10%.** Myrheim–Meyer gives dimension 3.9943. Minimum enclosing ruler RMS 23.14/105.57% at rest/boost. A finite-region counterexample retains 25% excess at infinite density. | Oriented neighborhoods, no moving external tick required by the count reader | Relative length from enclosing counts with reference and shape prior |
| [Quantum fields](propagation.md) | **1+1 passes and 3+1 fails.** Low/high rapidity mean pair RMS 4.21/.83% and 63.20/98.58% respectively after separating the singular front. | Retarded orientation, embedding for scoring | Interval density, field and momentum units supplied |
| [Gauge and charge](photon/README.md) | **Covariance passes, Maxwell fails.** Gauge error below $7\times10^{-16}$. Order-flux model has 0/12 vacuum hits, supplied transverse rival 12/12 forbidden timelike hits. | Response follows ordered links, circuit wiring fixed | Link incidence plus applied phases, external magnetic probes |
| [Particles and masses](spin/README.md) | **Fails.** 36/36 exact 3+1 counterexamples. In two gauged examples 8 and 4 singular values below .1, zero after positivity repair. Neither the low branch nor doubler absence established. | Past-directed stencil, global frame reconstruction | Supplied spin frame or calibrated count embedding |
| [Measurement](records/README.md) | **Conditional erasure passes.** Tagged signal zero, q=1,2 recovered visibility .188/.075 with carried supply and .107/.043 per launch. Detection .571. | Receiver waits for both chains, battery and buffers supplied | Path counts set cost, no calibrated rod inferred |
| [Statistical mechanics](rank.md) | **Endpoint ceiling holds in scope.** Largest uncut neutral link-pair entropy 2.368 < 3.425 nats. Charged projected diamond entropy 10.839±.211 nats belongs to another algebra. | Global state selection, no self-triggered thermal time | Marked region and projector supplied |
| [Strong and nuclear](color/README.md) | **Noncommutativity passes, propagation unresolved.** SU(2) deficit .5681±.0044 versus zero commuting rival. Four nonzero mean responses among 46,564 wholly delayed pairs, all on one history. | Retarded link order and external preparation | Contour incidence, no independent confinement length |

**Time.** The count clock uses only comparable events between two marks once calibrated. It can give an interval in two frames without serial updates. Orientation is already part of the order, and in a reversal-symmetric preparation identifying a hidden fair arrow cannot beat 1/2. A calibrated clock, an orientation and a thermodynamic arrow are distinct.

**Distance.** Estimating the dimension does not overcome a missing common past or future. A 3+1 pair of true separation 4/3 in the specified diamond can force every enclosing duration to be at least 5/3. Other estimators remain open. In **every sector** a fundamental metric with the same record statistics is still allowed.

## What remains unfixed

[LAW-0175](../LAW-0175/README.md) recovers a trace-free equation conditionally from differences between orientations. Absolute fixed-four-volume stationarity has an extra scalar-curvature term. The temporal deformation here is inconclusive. A common vacuum shift cancels at fixed count, and conservation with the trace-free premise leaves Λ as one integration constant on a connected region. No fluctuation-based prediction is revived.

The [twenty heterotic studies](targets.md) remain target data. Three chiral families, a Spin(10)-type representation, masses and operator selection have not been derived on this order. The retarded fermion determinant is constant for the chosen unit contact, so it cannot supply a dynamical charged sea. α, density, scalar mass and applied curvature of the connection are inputs. The Euclidean transfer proof does not transfer to this model. None of these failures establishes that time must be fundamental. The manuscript remains on hold.
