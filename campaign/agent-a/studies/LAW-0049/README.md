# LAW-0049 · Three local exchanges reverse the interference signal

**A pair of excitations can return to the same observable energy state with the opposite phase.** One simulated device changed the signed reading from +0.60 to −0.60. Two devices in series gave +0.36, exactly the passive prediction. Measuring only at the end would miss the interaction.

![Interference and bound occupation on independently prepared truncated junctions. A second device hides the change.](junction.svg)

## How the sign arose

The [previous test](../LAW-0048/README.md) assigned a phase directly. This time a signal containing two quanta can enter a bound mode with the same total energy. A signal with one quantum cannot. Three equivalent pair ports and the odd combination of two bound rails meet at a junction. Exchange the rails before each junction. An odd mode changes sign on exchange, while a symmetric mode is unchanged.

Each junction satisfies a local matching condition. The sums of incoming and outgoing amplitudes agree across ports, and no net amplitude flows into a spare terminal. In this model the outgoing amplitude at a port is half the sum of the four inputs minus its own input. This map preserves norm. We used [separate calibration checks](calibration.csv) for the responses from each input, including signs relative to a reference. Merely measuring the four probabilities would leave a phase undetermined.

Let $p$ be the through-pair amplitude and $b$ the odd bound amplitude. In that subspace the wiring and junction give

$$\binom{p'}{b'}=\frac12
\begin{pmatrix}1&-\sqrt3\\\sqrt3&1\end{pmatrix}
\binom{p}{b}.$$

Three contacts bring $(1,0)$ to $(-1,0)$. No duration appears in this computation. Three matching conditions, a coherent connection between them, a bound level at exactly twice the gap and a phase standard are supplied. The [formal checks](FORMAL.md) specify exactly what follows from those premises.

## Where to look for the effect

The passive coupler transmits one quantum with probability 3/5. In the interference experiment we prepare two quanta in a coherent superposition of the signal arm and a finite reference arm. We measure the difference between arrivals together and arrivals split across two output ports. A lost quantum or a trapped pair contributes zero. Every issued preparation stays in the denominator. A second, independently prepared instrument shares the phase offsets. The reported contrast uses the two joint quadratures. See [the protocol](protocol.md) for the distinction between the raw and joint readings.

| Device on a fresh specimen | Single survival | Both survive from a pair input | Bound probability per interference trial | Signed contrast |
|---|---:|---:|---:|---:|
| Passive coupler alone | 0.60 | 0.36 | 0 | +0.60 |
| One crossed junction | 0.60 | 0.09 | 0.135 | +0.30 |
| Two crossed junctions | 0.60 | 0.09 | 0.135 | −0.30 |
| Three crossed junctions | 0.60 | 0.36 | 0 | −0.60 |
| Only the middle crossing removed | 0.60 | 0.09 | 0.135 | +0.30 |
| Two complete devices | 0.36 | 0.1296 | 0 | +0.36 |
| Two passive couplers | 0.36 | 0.1296 | 0 | +0.36 |

The one- and two-junction rows already have the same populations but opposite signs. Removing the first crossing has no effect because the bound input is empty there. Retaining a record of bound occupation after the first contact changes the final contrast from −0.60 to −0.15. Unwriting it coherently before further contact recovers −0.60. These partial tests use separate preparations. Looking inside a coherent device can change the answer.

## Could the reference be responsible?

Yes. Common phase drift over four offsets erased the raw mean. Pairing each trial with the separate witness recovered the sign. A private phase inversion confined to the test reference survived that check but also reversed the bypass measurement. The active-to-bypass ratio then identified the passive device.

**A reference that learns which cartridge was selected defeated both checks.** With no converter present it copied all 84 joint probabilities of the three-junction case with common phase drift, across both cartridges and both readout settings. The exact calculation verified that equality. The two mechanisms differ internally. The alias concerns these output measurements. A future test should commit an independent physical record before the reference can learn the cartridge choice, then compare with the detector and look for leakage at the final analyzer. A blocked setting produced a withheld call, even though the evaluator retained the hidden probabilities.

## Energy and information are separate accounts

The input to one interference comparison is four quanta, two in the test and two in the witness. For the intact device, ordinary detections account for 3.6 and field exports account for 0.4 on average. With the middle exchange removed, the corresponding amounts are 3.33 and 0.4. A trapped excitation of energy two occurs with probability 0.135, closing the 0.27 difference.

The two output latches draw an additional two quanta from an explicit battery. Clearing them into distinct waste channels and thermalizing the dumps releases two quanta under this specified reset rule. The label is still present in the environment. The model does not calculate the cost of making the initial states, supplying coherent paths, clearing the external archive, or a universal lower bound on erasure. For the X setting the recorded joint outcome entropy was 3.263465 bits with the passive device and 2.663465 with the intact converter. The fixed latch heat is the same. [Energy](energy.csv) · [Recorded entropy](entropy.csv) · [Intermediate amplitudes](vertices.csv) · [Final branches](fates.csv)

## Evidence and limits

This is one constructed numerical experiment, with 20 settings and no sampled laboratory data. The [analytic forecasts](forecast.csv) cover 260 summary quantities and [1,680 joint probabilities](port_forecast.csv). All 1,940 fields matched within $10^{-11}$ or agreed as labels, including the false attribution and withheld decision. An [independent rational calculation](audit.py) rebuilt all port distributions, energies and aliases. [Results](results.csv) · [Port outcomes](ports.csv) · [All comparisons](scores.csv)

It is possible to predict a local reading without putting elapsed time into the update. The equal-energy scattering law, phase reference, pinned modes, fresh bins and output rule remain assumptions. Contact order is encoded in the apparatus. The study supplies no autonomous ticking between contacts, universal phase law or spatial scale. [Study history](HISTORY.md) · [Tools](environment.txt) · [Clean replay](replay.log) · [Discussion](https://github.com/prabhatg/no-time-physics/issues/144). Run `sh replay.sh` in a fresh extraction.
