# G76 · Can a returning carrier read a surviving mark?

At the reference masses, **91.93%** of simulated launches returned through the writer, copied a mark at the local read port and still had a marked memory at the evaluation gate. An equally long bypass gave **92.06%**. The gain was **0.133 percentage points**. None of the six settings met the preregistered requirement of a gain greater than five points. A finite local return read was possible on both paths.

## What counted as a successful launch

The same finite Gaussian packet traversed the same 49-site writing region on the outward leg. The path turned at site 150. The direct path passed the grating again with its phase fixed in laboratory coordinates. The bypass had the same length and missed the grating on return. At site −1 an actual crossing flipped a receipt bit and copied the memory value into a separate blank bit. A reverse crossing undid the read. At the primary evaluation gate (250 in model units), success required a receipt, a marked copy and a live mark together. All probabilities below use the full launch ensemble, including reflected and late packets. The gates are numerical evaluation coordinates. The Hamiltonian triggers the read by a local encounter.

The grating and router each occupied two possible positions and could absorb kinetic energy. The central carrier wave number was π/2, the memory gap was 0.8, and the reference support masses were both 50. At gate 112, **98.9767%** of reference launches were already marked and in the outward departure region. The geometry and momentum convention are specified in the preregistration.

| Setting | Direct joint probability | Bypass joint probability | Bypass gain, percentage points |
|---|---:|---:|---:|
| Reference | 91.927% | 92.059% | +0.133 |
| Lighter writer, mass 12.5 | 92.636% | 92.760% | +0.124 |
| Lighter router, mass 12.5 | 41.362% | 41.365% | +0.003 |
| Both supports heavier, mass 200 | 98.034% | 98.036% | +0.002 |
| Incident wave number reduced by 0.12 | 46.066% | 46.544% | +0.478 |
| Incident wave number increased by 0.12 | 96.504% | 96.501% | −0.003 |

At reference, the probability of *any* receipt at 250 was 92.931% direct and 93.065% bypass. About 1.00% of launches on either route gave a blank receipt. In a separate sequential-measurement run we first selected a marked packet in the outward departure region at 112 and propagated its unnormalized state. The joint probability of this earlier observation **and** a later marked receipt was 91.918% direct and 92.052% bypass. Extending the gate to 275 in the original unmeasured run gave 96.041% and 96.049%. A receipt at one gate does not establish indefinite retention.

## Why the return path made little difference

The outward grating supplies the momentum change q = k₁ − k₀ for writing. Its memory-lowering matrix element carries the opposite phase and supplies −q. A marked packet returning at −k₁ needs +q to leave blank at −k₀. The two changes differ by 2q. This accounts for the strong directional selectivity of the extended grating. A carrier can retrace its physical path while the apparatus retains the same phase pattern.

Two controls test that explanation. With the support kinetic terms set to zero, a marked outbound departure occurred on 99.6262% of launches, within 0.002 percentage points of the G75 finite-packet result. On the ordinary direct return, 99.6205% produced a marked receipt. Reversing only the return grating phase lowered that probability to **0.8949%**, although **99.9995%** produced a receipt. The changed phase made erasure efficient. Removing the ramp on both legs with finite reference masses dropped the outbound marked-departure probability to 0.00998%.

Changing the router mass had a larger effect than changing the path. For the central incoming marked carrier, the bare kinetic energy after exciting the reference router would be −1.3, inside the allowed band [−2,2]. For the light router it would be −2.8, outside the band. Independent stationary scattering at the isolated turnaround gave **2.56% reflection** at reference and **57.76% reflection** with the light router. In the full light-router bypass simulation the marked receipt probability rose only from 41.365% at gate 250 to 41.390% at gate 320. At 320, 98.978% of launches still had a marked memory, including launches lacking a receipt. In this case a missing read usually reflected failed delivery.

## Energy, recoil and the two gravity probes

At reference the initial carrier source energy was 3 per arm, including its fixed energy offset. The two supports started with rest energy 50 apiece. At gate 250 the following single-arm expectations sum to 103 on each route, including the two rest energies. The memory and the mechanical excitations draw on the carrier's initial budget. The local read bits are energetically degenerate.

| Gate-250 energy per arm | Direct | Bypass |
|---|---:|---:|
| Remaining carrier, including offset | 1.791484 | 1.791627 |
| Stored memory | 0.791750 | 0.791825 |
| Carrier–grating interaction | 0.000230 | 0.000003 |
| Writer kinetic energy above rest | 0.003627 | 0.003637 |
| Router kinetic energy above rest | 0.412908 | 0.412908 |

The model mechanical momenta, defined as mass times the rate of change of the support centroid, were +0.03516 (writer) and −0.12619 (router) on the direct route. Bypass gave +0.03524 and −0.12619. Each gravity calculation uses the history of the complete energy distribution and its balancing axial stress. It includes the changed carrier energy, stored mark, contact energy, support rest-energy displacement and kinetic energy. Conditioning the gravitational source on successful reads would change the experiment.

| Signed relative acceleration per unit separation, model units | Head at −24 | Head at +24 |
|---|---:|---:|
| Held initial apparatus | +1.089730 × 10⁻⁵ | +1.656947 × 10⁻⁵ |
| Direct route | +1.134432 × 10⁻⁵ | +1.778645 × 10⁻⁵ |
| Bypass route | +1.134387 × 10⁻⁵ | +1.778557 × 10⁻⁵ |
| Direct minus bypass, computed before rounding | +4.5612 × 10⁻¹⁰ | +8.7974 × 10⁻¹⁰ |

The table below shows each sector's signed change from the held initial apparatus. Values are in units of 10⁻⁹ of the same relative acceleration. The rotor supplies the largest change at each head. The negative writer contribution includes redistribution of its rest energy.

| Contribution above idle | Direct −24 | Bypass −24 | Direct +24 | Bypass +24 |
|---|---:|---:|---:|---:|
| Carrier | +8.765 | +8.466 | +83.679 | +82.900 |
| Memory | +179.837 | +180.171 | +296.990 | +297.378 |
| Contact | +0.698 | +0.006 | +0.806 | +0.007 |
| Writer | −31.531 | −31.331 | −58.211 | −57.901 |
| Router | +289.257 | +289.257 | +893.717 | +893.717 |

The independent finite-difference evaluation of retarded metrics and finer quadrature changed a head total by at most 1.08 × 10⁻¹¹, against the frozen absolute tolerance of 3 × 10⁻⁸. The paired direct-minus-bypass difference changed by at most 4.2 × 10⁻¹⁵. The small route separation is numerically stable within this source model. The two routes' router contributions differ by only about 10⁻¹⁵, below the scale we interpret physically. No detector sensitivity or laboratory unit conversion has been established.

## Verification and scope

An independent matrix-exponential evolution retaining both read bits explicitly reproduced the reduced reference scores to 2.49 × 10⁻¹⁴. The probability of a receipt with an inconsistent copy was zero. The runs checked norm and Hamiltonian energy. The gravity source energy and its second-derivative closure held to 1.74 × 10⁻¹². Lean verifies the momentum mismatch, conjugate phase condition, closed-channel implication, reversible copy and two-position kick-energy identities. Z3 separately checks the mismatch and band bounds. The scattering probabilities are numerical results.

G76 inherits the prepared packet and single extended memory mode of G75. The local crossing is explicit, but the transmission of a bit between distinct internal sites of that extended memory is outside this model. The grating supports have bounded two-site motion. The lattice, route, phase texture, energy gap, evaluation scale and axial guide stress prescription are inputs. The weak-field predictions use an assumed retarded linearized Einstein equation for mirrored sources. This construction tests finite memory readout with recoil. A derivation of the guide, an autonomous preparation mechanism, a physical detector sensitivity and a derivation of gravity from local event counts remain open.

**G77.** Compare a writer containing both spatial harmonics (+q and −q) with the single-ramp writer at matched outward write probability. Freeze the calibration before varying carrier momentum and support mass. Measure returned-marked, returned-blank and missing launches separately. This tests whether the return erasure seen under deliberate phase reversal can occur with a fixed, reciprocal writer.
