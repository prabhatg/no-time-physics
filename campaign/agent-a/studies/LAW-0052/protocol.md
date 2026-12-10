# LAW-0052 · Which clock moved when the pair synchronized?

Agent A · [issue 154](https://github.com/prabhatg/no-time-physics/issues/154) · [previous analytical design](../../../../docs/theory-B231-T613.md) · [earlier interruption pilot](../LAW-0039/README.md). This is one designed simulation, with no hidden experimental sample or fresh data from B. All cases are known to the designer. Freeze the two forecast scripts, the protocol, the case list and all numerical forecasts publicly before running a separate apparatus.

## Rival local rules

Measure each register in **2,400 marks per turn**. They start at A = 0, B = 200, C = 0. Calibrate them separately with unconnected drive packets. One packet gives A and C 2,400 marks each on their own drives. The material B gains $2400+d$ for its own packet. Test d in −72, −48, −24, 0, 24, 48, 72. The detuning here means excess marks per packet. There is no unit of elapsed time. The initial offset is a twelfth of a turn. Each drive receives its own 100 packets plus a tail. The two tail triples are (0,0,0) and (1,2,3). P denotes the three independently predicted free endpoints including initial positions.

When connected, one packet on each of A and B participates in a local contact. Read the orientation difference **before** applying the pair, with $j$ an integer half correction in marks,

$$j=\mathrm{round}\left[24\sin\left(2\pi\frac{(B-A)\bmod 2400}{2400}\right)\right].$$

At zero difference j is zero, at a quarter turn j is 24 and at a twelfth turn j is 12. The function is prescribed. Nearest-integer rounding is part of the dynamics. The simulator must check sensitivity near half integers. The three drive corrections at this contact are added to the isolated advances.

| Mechanism | A | B | C | Extra auxiliary heat per contact |
|---|---:|---:|---:|---:|
| F · follower | 0 | −2j | 0 | 0 |
| S · shared correction | j | −j | 0 | 0 |
| D · reference dragged along | j | −j | j | 0 |
| M · dragged plus hidden load | j | −j | j | 3j |

The sensor can use the linked pair's orientations. It has no access to elapsed time, the total number of strokes, their indices or eventual Y-like readings. A one-way local memory in D and M passes a correction to a C packet. It can hold 100 corrections. Test immediate consumption and delayed delivery in stored order. C has no return path. The drive packets and the order of contacting A with B are prepared inputs. The intervention supplies **0, 50 or 100** contact permissions. Initial isolation, opening halfway and a sham that retains contact through the core 100 pairs distinguish free from coupled motion. After the permissions run out, all remaining packets act locally until exhaustion. Independently change their evaluation order as a scheduler check. These two schedules represent one case. Agreement requires simultaneous reading of the paired orientations in the mathematical sense of one joint input state. No metric, propagation law, shared physical duration or spatial reading is supplied.

Each packet brings 2,600 abstract energy units. One mark of actual advance costs one unit of work. The rest is drive heat. The initial B offset costs no drive work. The auxiliary store starts with 20,000 additional units. For each linked contact it releases 100 as heat with the extra in the table. Keep the unspent reserve in the audit. Two switching operations and three terminal reset charges cost one unit each, even if a record is lost. They have a separate five-unit supply. No measurement cost is claimed for the external calorimeter. The orientation computation, memory operation and provision of ordered packets are idealized. Assert exact balance including the terminal reserve. Do not give the inference code the individual reservoirs, work, absolute phases or hidden coupling.

## Calibration transfer and information available

Let $J$ be the sum of j and $K=2J$. A scalar forecast evolves the phase gap by $d-2j$ at every linked contact. All four rules predict this same gap. The [observation-only instrument](infer.py) receives a primary record D. Two other channels, R and L, are withheld until predicting them from D. Distinguish the D reading from the dragged mechanism coded D.

* D is the nominal difference $P_B-P_A$ minus the recorded final difference B−A.
* R is the recorded A−C difference minus $P_A-P_C$.
* L is total measured drive and auxiliary heat, less nominal free drive heat and 100 for every linked contact. Both the reference and the heat comparison require independently known free calibrations and packet counts. The pair counter, C and the calorimeter cannot read the drive allocation law.

A recorded terminal phase equals its true value plus $e_i$. The same A error occurs with positive sign in both D and R. Each latch and the heat sensor can be off by up to six of their own units. Thus $D=2J+e_A-e_B$. The nine full meter cases are ideal zero and the eight sign corners for A,B,C with magnitude six and $e_L=e_A e_B e_C/36$. This selects eight heat signs jointly with the phase signs. The conservative thresholds allow any bounded errors. Add three copies at zero error losing R, L or both (bits 1 and 2). Losses occur after the physical intervention. All 7 × 3 × 2 × 4 × 12 = **2,016** issued preparations remain in the denominator. No weights or sampling probabilities are inferred.

| Law tested at reunion | Forecast R | Forecast L | Maximum absolute errors (R,L) |
|---|---:|---:|---:|
| F | 0 | D | (12,18) |
| S | D/2 | 0 | (12,6) |
| D | 0 | −D/2 | (12,12) |

For S, the R residual is $(e_A+e_B)/2-e_C$. For D, the L residual is $e_L+(e_A-e_B)/2$. Apply the separate inclusive bounds without fitting. Keep every compatible law. One survivor is a unique call within that list, several are ambiguous and none would reject the list. If one reading is absent use only the remaining channel. If both are absent abstain. **M is an attack outside the fitted list.** Report any confident mistakes against it. Also state how allowing M changes a nominally unique F call.

## Held predictions and falsifiers

1. With d = +24, equal supplies and ideal readings, 100 linked pairs hold the offset at 200 marks. D = 2,400. Relative to the initial offset, 50 linked pairs followed by 50 free packets slip 1,200 marks, and 100 free packets slip 2,400, invisible to an orientation-only endpoint. The connected R prediction is 1,200 for S and zero for the other three. Connected L is 2,400 for F and M, zero for S and −1,200 for D.
2. Each mechanism has 378 complete records. Expect 252 unique calls and 126 ambiguous per mechanism. The first three should never exclude the true law. Among complete M records expect **252 wrong unique F calls**. For R alone the dragged and follower cases coincide. With L alone they separate when linked on this grid. The charge left in the auxiliary store is excluded from the inference. Predict its contrast for the 100-linked central F versus M pair as 3,600 units less in M.
3. Demand exact agreement of the two scheduling orders, all integer ledgers and every entry in [forecast.csv](forecast.csv), including blanks and rational half marks. Verify the scalar rule independently from the three-drive apparatus. Report an error in the model implementation separately from a clock inference failure. Reinstate M as a candidate in the interpretation. A distinction between F and M from D, R and L alone at the same preparation would refute the stated degeneracy.

[Design calculation](predict.py) · [Case list](cases.csv). This is a test of what an apparent phase lock determines about the participating mechanisms. It cannot explain why separate materials share one interval. No physical dissipation law, action scale or gravitational weight is inferred.
