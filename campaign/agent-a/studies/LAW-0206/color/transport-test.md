# A two-area test using actual gauge transport on causal covers

**Certified conditional link sums on numerical orders.** An SU(3)-center Wilson action on a chosen set of faces gives a normalized loop expectation 29/32 for one face and 841/1024 for two. The two loops have the same perimeter. A perimeter law calibrated on the first misses the second by 87/1024. A different face assignment also changes the result. Causal order and color symmetry alone do not select a string tension.

[Protocol](transport.md) · [Source](loops.py) · [Every order](loops.log) · [Earlier four-tube readings](vortex.log)

## Constructing the transport

Use all 4 original and 128 held-out four-dimensional Poisson histories of LAW-0204 and LAW-0205. The frozen copies of the sampler, original panel and tagged-loop counts are in [the hash list](transport.sha256). Check all role sizes and the two original E-role tag counts. New inputs include the first event in the supplied sorting as source, a fixed random permutation for path ordering and a gauge action. The first event is minimal. Selecting it does not require that the order have a unique minimal element.

Put a Z₃ link variable ωᵃ I on every cover, ω=exp(2πi/3), a=0,1,2 with uniform prior. Reversing a link takes its inverse. For each sink with k two-cover paths from the source, order the paths by the intermediate event's position in the inherited permutation. Write hᵢ for each path product. Treat hᵢhᵢ₊₁† as an elementary face. Give each face weight 30 for identity and 1 for either nontrivial flux, a Wilson action exp(β Re tr U/3) up to normalization with β=(2/3)log 30. This choice reproduces the q=1/16 single-piercing calibration. The action is invariant under local center rotations. It describes the center subgroup, without integration over all SU(3) links.

The source links may be shared between sinks. Conditional on them, all terminal links are distinct and no terminal link is a source link. Each path product therefore has an independent Haar prior. Changing variables at a sink to h₁ and the k−1 consecutive differences is bijective. The differences have independent weights (30,1,1) after including the action. One face gives

    W₁ = (30+ω+ω*)/32 = 29/32.

Two adjacent faces multiply to hᵢhᵢ₊₂† as the shared path cancels. Hence W₂=W₁². Both closed loops traverse exactly four links. [Enumeration](loops.log) independently sums all 3^(2k) link assignments for k=2,3,4. The inferred coefficient is −log(29/32) per chosen face. Faces have no supplied equality of *physical* areas in this cover test.

## Availability and held-out score

| Nominal n | Held-out orders with both areas | One-face contours | Two-face contours |
|---|---|---|---|
| 128 | 31/32 | 2,127 | 1,464 |
| 256 | 32/32 | 9,002 | 6,867 |
| 512 | 32/32 | 28,625 | 22,555 |
| 1024 | 32/32 | 84,405 | 68,820 |

All four original orders and 127/128 held-out orders support both measurements and clear the .01 model difference. The missing order n=128,r=12015 has no sink with three paths. The result clears the 90% **availability** gate. Contours share edges and are not independent trials. The scores use ideal conditional expectations. No finite-sample Wilson readout was simulated.

**Matched perimeter rival.** Give independent link phases a mean (29/32)^(1/4), then randomize vertex gauge frames. This preserves all loop averages and restores gauge invariance of the ensemble. Every four-edge contour has expectation 29/32. Thus the single-area calibration leaves a sharp discriminator if the two-face identification is supplied.

**Closed complex challenge.** For k=3 include the third possible elementary face with the same action. Its flux is constrained by the other two. With identity weight b, the relative-phase partition sum is b³+6b+2. The mean of every face, including the previous two-face product, is (b³−1)/(b³+6b+2). At b=30 this is 26999/27182. As a further calibrated rival choose the root of b³−58b−30=0 between 7 and 8. Then both means are 29/32. [Exact tests](controls.py) check the formula and match. The action is still gauge invariant. The distinction is which surfaces the dynamics treats as elementary.

## Transfer to the four tagged loops

An alternative planar preparation assigns one elementary plaquette per tagged piercing candidate, shared across all tubes that contain that event. One construction starts with a planar subdivision of the four rectangular differences. Insert one flux plaquette for each associated event and impose flat holonomy on the unused cells. On a simply connected open planar grid, gauge-fix a spanning tree and eliminate faces from the boundary inward. Equivalently set all vertical links and the bottom horizontal links to identity, then reconstruct each horizontal edge uniquely from the one below and the intervening flux. With open boundaries and center variables the plaquettes are therefore independent before reweighting. Each measured loop has conditional mean (29/32)^N for its tagged count N. No actual embedding of the causal cover complex into the plane is asserted.

Recomputing the four count inputs on every history agrees with [the old records](vortex.log). The transferred mixed-log test is unchanged at 0/4 and 27/128 within 10%. The imposed thickness, durations and lengths give a density-dependent ensemble tension. The action explains the earlier marking law only after choosing the face weight and the map from event to area. The causal-cover experiment uses counts of oriented faces. The planar experiment imports metric geometry. Both permit a fundamental metric. Neither has a physical QCD string, electric dynamics or nuclear binding. A stronger test would derive the face selection from local propagation and hold it fixed across coarse graining.
