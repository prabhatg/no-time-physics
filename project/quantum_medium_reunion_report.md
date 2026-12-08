# Does a moving clock keep its rate when conserved quanta take different routes?

A two-site matter clock rode an externally driven out-and-back path through a medium of moving, individually countable excitations. Adding 80% more routing gates in the traveled region changed the mean traveler/home phase ratio by **+0.0254% at 0.8c** and **+0.0364% at 0.6c**. Every paired change was smaller than the prespecified 1% tolerance. Changing which regions contained the quanta produced a much larger effect even when the total inventory and the circuit wiring were fixed.

## Reunion

Each entry is the mean over 12 paired microscopic realizations. The two original inner-site drive records are the same in every condition. The outer clock site follows the binding forces. All 96 home/traveler comparisons, including the additional redistribution control, reached reunion under the protocol's completion criterion.

| Medium preparation | 0.8c traveler/home | 0.6c traveler/home |
|---|---:|---:|
| Original routing | 0.712969 | 0.870260 |
| Extra routers, same quanta | 0.713150 | 0.870577 |
| Same refined circuit, quanta moved from the exterior into the traveled region | 0.826388 | 1.009161 |
| Same refined circuit, fresh quanta supplied in the traveled region | 1.122370 | 1.367978 |
| Earlier independently simulated light clock on the same inner-site drive | 0.722196 | 0.871430 |
| Earlier independently simulated bound-matter clock on the same inner-site drive | 0.721398 | 0.868065 |

At 0.8c the paired refinement shifts ranged from 0 to +0.153%. At 0.6c the range was 0 to +0.175%. The baseline fast ratios ranged from 0.709642 to 0.716304 across seeds. In seed 0 the traveler and home devices registered 53 and 75 whole ticks in the original and refined cases. With fresh quanta they registered 84 and 75. The rising-threshold counter and phase reconstruction have different endpoint conventions, so a whole-tick ratio can differ from the phase ratio.

With fresh quanta the fast mean ratio rose by 57.42% relative to baseline. The mean of the per-seed median outbound coasting gaps fell from 0.732 to 0.407. The shorter signal flight lets the traveler complete more internal exchanges. A ratio above one here describes clocks whose material operating conditions differ. The trip includes launch, turnaround and reunion, and its phase ratio is averaged across the whole path.

## The microscopic change

The simulator constructs an irregular circuit on a supplied flat 1+1-dimensional causal geometry. Each of two oppositely directed families has a Poisson stream of incident packets, initialized once at its boundary with density 256 per unit null label. The traveling marker enters a slab extending from 64 to 512 in the generator's spatial chart. The slab and exterior streams have separate boundary supplies. The exterior circuit stays fixed in all three primary comparisons.

A slab packet has two local modes. Initially one is occupied. At a randomly positioned router a unitary mixes the one-excitation states, leaving the empty and doubly occupied states unchanged. A single rotation through π/6 sends an excitation down the delayed route with probability 1/4. An additional rotation through π/6 at 80% of these routers raises that probability to 3/4. The delayed mode holds the excitation locally, then releases it onto an outgoing lightlike link. The storage links span 0.35 to 1.05 null-label units. The source, router, storage and drain define the directed paths. The 80% is a count of added routing gates in the slab, not an 80% increase in every kind of spacetime event. This experiment builds a new irregular microscopic circuit on the inherited drive geometry.

The refined and fresh cases have identical links and gates. In the fresh case both inputs at each doubled router are occupied. The local unitary preserves that two-excitation sector, so both output paths carry one excitation. The protocol changes the physical incoming state. In a separate diagnostic, run after the primary test, exactly one occupied exterior input was emptied for every extra slab input filled. Each directed family moved a number of quanta equal to 10% of its original slab input count. Both the wiring and total input count matched the refined case. The fast ratio rose by 15.88% and the slow ratio by 15.92% relative to refinement. Matching total inventory leaves considerable freedom in local encounters.

A binding signal couples to an occupied counterpropagating mode where the two paths meet. Its force update receives the two detected photon counts. Clocks receive no distance goal, local density estimate or elapsed duration. The generator uses null labels to construct intersections and the supplied inner-site drive. At a delay vertex the stored route has equal increments of the two null labels, which specifies the geometry of a timelike storage link. No universal sequence of simultaneous updates advances the system. Null geometry, its scale, storage lengths, incoming states and local couplings are model inputs.

## What the signals actually met

The first fast traveler completed 658 out-and-back exchanges in the original medium. Replaying those same 1,316 binding flights against the refined circuit held their endpoints fixed. This removes mechanical recoil as an explanation for any change in encounter identities.

| Quantity on the fixed path | Observed |
|---|---:|
| Original occupied crossings | 693,566 |
| Refined occupied crossings | 693,732 |
| Individual flights with different encounter IDs | 895 of 1,316 |
| Original ID/flight encounters lost under refinement | 28,492 |
| New ID/flight encounters gained under refinement | 28,658 |
| Additional occupied crossings with fresh quanta | 423,250 |

Thus the almost unchanged total hides substantial changes in the physical encounters. In seed 0, over both directions, the baseline and refined circuits each had 2,763,535 incident excitations across the finite initialization window. The matched routing realization changed the output choice for 552,268 of the original slab excitations. The fresh preparation added 1,105,600 excitations. The input counts cover the entire simulated reservoirs, while the crossing counts cover just the named signal flights. Each packet retains its route across successive encounters.

## Local quantum gates and the bound length

An emission contains 98,304 repulsive-channel photons and 32,768 attractive-channel photons. Conditional on an occupied encounter, one photon can transfer to a fresh loss mode by a local partial swap. Its transfer probability is μ/(512k), with μ equal to 2.4 or 0.9 for the respective channels. The dimensionless signal energy k in the medium frame is fixed by the emission direction and rapidity. This Doppler-sensitive coupling was specified before the experiment and remains a physical assumption.

For n actual occupied crossings the forward survival probability is the product of n local survival factors. Distinct photons have independent, initially empty loss modes. We sample the finite binomial count at reception and use the signed difference between the two channel counts to drive recoil. This contracts the local gates exactly for the measured transmission statistics under the specified assumptions. The simulator records total photons lost per channel, without resolving which sink got each lost photon. The router occupations are sampled once per packet from their Born probabilities. Probes couple to occupation, the two output modes never recombine, and router branches remain correlated across repeated probes. In this circuit those properties permit sampling the joint occupation history this way.

For uniform independent crossings at rest, the ensemble survival over a gap r has the Poisson benchmark exp(−μr). The two forces balance at r = ln(3)/1.5 = **0.732408**. Increasing the uniform mean local occupancy by 80% suggests a gap of **0.406893**. These are analytic benchmarks. The encounter processor never uses either gap or the expected number of crossings on a flight.

In free-pair tests both sites recoil. We initialized gaps of 0.33, 0.85 and 1.35 and kicked the sites in opposite directions at exchange 85. Each entry below covers 36 runs, three gap choices on each of 12 media. Recovery is the first of five consecutive gap readings within 3% of the corresponding benchmark after the kick. The late statistic is the median of the last 20 exchange readings.

| Supply and routing | Predicted gap | Range of late medians | Exchanges to recover | Late medians within 3% |
|---|---:|---:|---:|---:|
| Original | 0.732408 | 0.719790–0.741934 | 13–28 | 36/36 |
| Refined, unchanged supply | 0.732408 | 0.721725–0.743150 | 14–29 | 36/36 |
| Refined, fresh supply | 0.406893 | 0.395099–0.414772 | 13–30 | 36/36 |

Fluctuations persist after recovery. Some of the late 20-exchange samples had only 11 individual readings in the 3% band.

## What this tests about time

On the refined fast trip, the clock reads 1.14% below the independent bound-matter reference and 1.25% below the independent light reference. On the slow trip the corresponding differences are +0.29% and −0.10%. The earlier reference fixtures use interpolated readings from their own independent devices, while the new clock records its phase at its last completed exchange before reunion. For the 0.8c refined comparisons the largest unobserved interval between that exchange and reunion was 1.38 null-label units. Independent references share the driven inner-site trajectory and have their own internal structure.

The present two-level circuit acts on the emission and return sequence of this bond. A detector counts upward crossings in the local occupation of the inner clock site. This clock's reconstructed phase advances by a fixed angle per completed exchange, a consequence of its chosen unitary. Simply putting an echo counter on those same flights would largely reproduce its phase ratio by construction. The independently simulated clocks above supply a harder comparison. The observed discrepancy persists at high speed. This run establishes a working event-driven material clock and conditional robustness to rerouting. Deriving a universal clock rate, the underlying geometry, and the local interaction law remains open. The drive, signal sources, delay medium, damping and photon sinks form an open apparatus. Global energy–momentum conservation and quantum recoil of an entangled apparatus were not demonstrated.

## Verification and reproduction

An independent scalar solver intersected every source, propagation, storage and exit segment on small circuits. All 1,080 comparisons with the optimized encounter search returned exactly the same sets of IDs. An exact state-vector calculation for two signals probing the same routed excitation gave joint survival 0.7300. Independently redrawing the branch at each probe would give 0.7225. The saved first fast traveler can be replayed from per-flight encounter IDs, signal energies, receiver order and the detection seed. This replay uses no spacetime coordinates. It reproduced all impulses exactly, 693,566 crossings, 53 threshold ticks and 53.310853 reconstructed cycles. Every run balanced emitted photons against detected and lost photons. These are signal-number and route-occupation checks.

The archive includes the protocol, both drive and reference fixtures, all per-seed readouts and summary statistics, representative full trajectories, the coordinate-free example port list, the small unitary tests, and the figure. Extract the archive and run the commands from the quantum_medium_reunion directory. Python 3 and NumPy are sufficient for the physics and checks. Matplotlib is needed only for the figure. The archived run used Python 3.12 and NumPy 2.3.5.

```sh
python run.py --workers 2
python redistribution.py --workers 2
python verify.py
python analyze.py
python figure.py
```

results/ratios.csv contains both whole ticks and fractional cycles for each arm. results/summary.json contains the per-speed mean, sample standard deviation and range, with changes computed within each paired seed. The fixed-endpoint audit and each channel's photon ledger are in the individual seed records. The separate redistribution control is in results/redistributed.json. The figure uses ranges across seeds in its left panel and the seed-zero, initial-gap-0.85 preparation in its right panel.
