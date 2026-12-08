# Predicting the reunion ratio from an irregular event network

The geometry-only prediction was **0.722884 traveler ticks per home tick** on a new out-and-back route. The held-out matter clocks gave **0.721398**, and the independently traced light pulses gave **0.722196**. All 24 high-density graphs met the 1% tolerance against both readings. The prediction assumes that equal physical volumes contain equal numbers of background events on average. A deliberately nonuniform sample of the same trip produced 0.900291.

## What was held out

The geometric predictor received a list of directed covers (immediate causal dependencies), an opaque vertex count and two ordered lists of marked vertices identifying the home and traveler routes. The lists share departure and reunion. The same number of marks was placed on each route. The program received no positions, frontier labels, velocity samples, density values, physical ticks, reflector histories or calibration factors. The graph with seed 73000 was selected in advance as the single-realization test. It contains 224,177 vertices and 1,686,542 directed covers.

The new physical route used a 157-unit coasting gap, a 144-unit far station radius, and the preexisting medium-entry launch station. No prior experiment used that route. Two copies of the prepared 1:16 two-level clock began in the same state. Their eighth tick was the common departure event. The moving carrier coasted at +0.800083c and −0.800253c, and its detector crossed the unforced detector's position on the way back. Reunion uses that intersection, including the home detector's small displacement. The two field runs were independent copies on a common background. Their carriers did not collide. The pulse reflectors followed the actual φ = 0.5 and 0.7 material contours.

The field solver wrote the clock records separately from the marker trajectories. The analysis protocol, graph generator, scorer, predictions for every seed, representative unlabeled graph, and geometry-only trajectory fixture are bound by SHA-256 in the prediction receipt. The numerical prediction was also reported in the conversation before the clock records were opened. The hash of prediction.json is 7c69550420629e139f62e59b5759d2761bc704c1c16e0447db9b56dcbd31d81b. This documents workflow separation within one experiment, without independent third-party blinding.

## Counting from dependencies

For two consecutive waypoints on one arm, count each background event reachable from the first waypoint that can also reach the second. Call that count N. Both sets of deliberately inserted route markers are excluded from N. Sum √N over that arm, then divide the traveler's sum by the home sum. No adjustable constant enters the ratio.

The geometric reason for trying this law is specific to one spatial dimension. An interval between timelike separated events has two independent null extents, Δu and Δv. Its area in the hidden flat simulation background is Δu Δv / 2. Under uniform Poisson sampling its mean event count is proportional to that area. A straight interval doubled in extent has four times the area. The square root makes the proposed path contribution scale linearly. For an accelerated route the sum over waypoints approximates the curved path by shorter straight intervals. Finite sampling and waypoint spacing both matter. Taking the square root of a noisy count also introduces finite-density bias.

The hidden fixture factory used the null order of the two-dimensional background and Poisson sprinkled the union of all queried causal intervals. Overlapping intervals were sampled once so both arms shared the same background points wherever they overlapped. No vertices outside that union can belong to a queried interval. The factory built the transitive reduction, shuffled the vertex names and edges, and removed the coordinates. The scorer used the last reachable past waypoint and the first reachable future waypoint to identify each interval's interior. These operations depend only on reachability. Node renaming and changes to a legal evaluation order preserve the result. Eighteen small tests also checked interval membership by enumeration, cover minimality, and the independently computed constrained longest-chain counts.

This use of event number as a proxy for volume follows causal-set kinematics. The held-out clock comparisons and numerical results here belong to this experiment. Background reading: Sumati Surya, *The causal set approach to quantum gravity* (2019). https://doi.org/10.1007/s41114-019-0023-1

## Reunion counts

| Mechanism | Traveler, complete | Home, complete | Traveler with endpoint fractions | Home with endpoint fractions | Traveler/home | Prediction error |
|---|---:|---:|---:|---:|---:|---:|
| Two bound matter levels | 128 | 178 | 128.9419 | 178.7390 | 0.721398 | +0.206% |
| Pulse between material reflectors | 1,468 | 2,032 | 1,467.8697 | 2,032.5100 | 0.722196 | +0.095% |
| Pulse using only mirror-event dependencies | 1,461 | 2,020 | — | — | 0.723267 | −0.053% |

The first two rows interpolate phase between the recorded events bracketing each endpoint. Counting only complete ticks gives 0.719101 for the matter pair and 0.722441 for the pulse pair. Both integer ratios also meet the 1% tolerance. The third row uses whole returns of a fresh pulse emitted at departure. Error means 100 × (predicted ratio / observed ratio − 1).

For the third row the fixture independently sampled each moving reflector's worldline at irregular events. Its induced order identifies the first reachable vertex on the opposite reflector chain. These first-arrival edges compress the dependencies relevant to pulse propagation. Starting at the common departure, the pulse follows one such edge per reflection, earning one tick per pair. Randomly renaming these vertices leaves the count unchanged. With 128, 256 and 512 mean sampling events per unit of generator frontier per mirror, the ratios were 0.725945, 0.724241 and 0.723267. Reachability yields the reading; the shapes of the two physical mirrors are still inputs to the fixture. The mirror events are additional measurement events and are excluded from the geometric bulk count. The pulse reader sees the mirror-chain projection, while the predictor sees the bulk-and-waypoint projection of a compatible hidden causal order.

## Counterexamples and uncertainty

| Sampling | Realizations | Mean prediction | Graph-to-graph standard deviation |
|---|---:|---:|---:|
| Uniform, density 0.5 | 24 | 0.721016 | 0.005953 |
| Uniform, density 2 | 24 | 0.722659 | 0.004030 |
| Uniform, density 8, primary | 24 | 0.722884 | 0.001734 |
| Density 2 at home, 3.6 beyond 64 units from home | 8 | 0.900291 | 0.002644 |

The finest-density mean has a Monte Carlo standard error of 0.000354. That quantity covers graph sampling alone. The 0.001486 difference from the matter reading exceeds four such standard errors. The data support approximate agreement at 1%, with a residual that cannot be assigned to ensemble noise alone. The preselected single graph gave 0.722677, within 0.178% of matter and 0.067% of light. Using 24, 48 and 96 path intervals at density 2 gave mean predictions of 0.724765, 0.722659 and 0.719919. Those means use different random seeds.

The spatial density control increased the predicted ratio by adding background events while leaving the physical trajectories and both reference clocks alone. Its prediction missed the matter ratio by 24.8%. The rule has no independent information about which part of an increased count came from increased physical volume or from increased sampling density.

A separate two-state relay provided a second test of generality on the bulk graph. Its internal relative phase advances by 2π/8 per link along a longest causal chain constrained to visit the arm's waypoints. A directed dynamic program computes the number of relays, which is sufficient to evaluate the phase exactly. The seed-73000 graph gave 3,675 relay advances versus 5,150, corresponding to 459 and 643 whole cycles. Across the 24 high-density graphs its mean phase ratio was 0.714684, **1.147% away** under the same error convention. It missed the 1% criterion. This is a simple internal-state model, distinct from the bound matter fields of the primary test. An arbitrary local clock rule need not realize the proposed duration.

## What the experiment establishes

A coordinate-free reader of a finite stochastic dependency graph predicted the accumulated ratio of two established clock mechanisms on a new simulated route. The native mirror pulse provided a further dependency-only readout. No duration variable was passed to the predictor or the pulse reader. The network factory still assumed a flat 1+1-dimensional causal order and a sampling measure. The existing matter clock and material mirrors evolved with local relativistic field rules on the earlier regular numerical lattice. A bound matter field evolving directly on the irregular network, an intrinsic physical rule fixing the density, and generalization to other spacetime dimensions remain open.

## Reproduction

Unzip the archive and run these commands inside irregular_reunion. Python 3 with NumPy and a C++17 compiler named g++ suffice for quick verification. Regenerating the field histories also requires SciPy. Matplotlib is used only for the figure.

```sh
python check_order.py
python predict.py graphs/unlabeled.npz
python reveal.py
```

To reproduce the staged experiment from scratch, work in a fresh copy and preserve the published receipts for comparison. The ensemble uses three worker processes by default on Linux or macOS. GRAPH_WORKERS changes that number.

```sh
export OPENBLAS_NUM_THREADS=1
python make_trip.py
python ensemble.py
python reveal.py
python figure.py
```

protocol.md specifies all preselected tolerances and primary controls. fixture.npz holds the hidden generator's geometry-only records. graphs/unlabeled.npz is the standalone coordinate-free prediction input. The files in private hold the originally withheld native ticks and light returns. receipts contains all 96 realization-level results and the prediction commitment. results.json contains the comparison after opening the clocks. The solver directory contains the field model and frozen preparation. Its additional traced column exports the second reflector position for the new pulse reader.
