# Physical audit of the square

I received the two-generator Hamiltonian and the proposed test of permanent order records. I used the [published experiment, Fig. 2 and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11649071/), the [preprint, Fig. 2 and Supplement Tables S1–S2](https://arxiv.org/pdf/2303.02170) and an [independent amplitude calculation](physicalcheck.py). I had no primary scoring code.

## What the chip tests

Within a fixed probe sector, choose a carrier basis separately at each corner by transporting along a spanning tree. The last edge has the ordered loop product, +I or −I. The carrier then factors out of corner population probabilities. This is why a four-transmon plaquette with one negative hopping can check a sector of the dynamics. A scalar sign wired into the chip gives the same populations. The chip does not test a coherent superposition of probe sectors, an actual pair of controlled operations, return of their carrier, or heralded scattering.

The reported right population after a left launch stays below .05 for more than nine swap times on the π device. The first zero-flux right peak is visually above .80. These are corrected populations on two different chips. Fig. 2 reports 3,000 measurements per point, and the supplement reports average single-qubit readout fidelity 86(2)% for ground versus first excited state. The corrected height times 3,000 cannot be used as an exact count. Site readouts use repeated preparations. No single rising trajectory or individual sequence of visits was recorded.

## Quantitative alternatives

I took the LT, LB, RT, RB magnitudes independently for each chip from Table S2. RT has the negative sign at π. All calculations below use resonant, lossless, single-excitation hopping. The swap time is the inverse of the sum of the four magnitudes in cycles per unit time.

|One swap after launch|Zero chip, 21.280 ns|π chip, 21.441 ns|
|---|---:|---:|
|Untagged, actual sign|.999656|.000234|
|Orthogonal parity tag|.499831|.499267|
|Distinct net winding tags|.471559|.471054|

A reversible tag applies the same Hermitian involution T on every crossing of RT in either direction. At readout, even and odd crossing parity leave tag states with real overlap m equal to the initial expectation of T. Diagonalize T. The two eigenvalues preserve or reverse the sign of RT. Thus on the π chip the predicted probability is

$$P_R=(1+m)P_\pi/2+(1-m)P_0/2,$$

with **both** probabilities computed using the π chip's magnitudes. At one swap the reported ceiling, applied to the ideal model, requires m greater than .90027. This is a descriptive constraint at nominal time. It is neither a confidence limit nor a bound on arbitrary record dynamics. A two-state tag initially orthogonal to its flipped state gives the eight-site ring in the check. An infinite counter recording the signed net crossings gives the infinite line. These tags retain parity or winding at readout and can erase excursions on backtracking. They do not retain every hop.

For launch-duration errors within 5% of a swap, the calculated π-chip probabilities stay above .477 and .441 for the two tags. The script checks .01-swap increments and subtracts the step half-width times the generator row-sum bound. For a projector the derivative magnitude is at most twice its standard deviation times the generator standard deviation, hence at most the generator norm. The walk expansion uses 36 terms beyond the initial state. Through this order a 128-site ring cannot alias the line. The dimensionless generator times duration has norm below 3.4, making the exponential tail smaller than 1e−21 in amplitude. Roundoff is checked by normalization and a larger ring. These checks do not include calibration systematics, unmodeled pathways or losses.

## Scope and decisive controls

A permanent record distinguishing every sign-opposed history, with identical history weights under sign reversal and no sign-dependent feedback, removes the flux interference. A counter recording only total elapsed time, or an ordinary ordered Hamiltonian that can erase intermediate information, survives. An actual mark on every hop needs its own dynamical model. One cannot assume the original amplitudes remain normalized after deleting all cross terms.

The devices used timed preparation, a fast flux quench, a variable evolution interval and readout. They supply time scales, a spatial circuit, calibrated coupling signs and an excitation. The static interaction requires no external choice of which hop occurs next. A sum of amplitudes over alternative words gives no observed unique total order. A shared carrier interacting with both probes also needs a specified physical connection. Spatial separation cannot be inferred from the two labels.

A stronger test would reverse an edge on **one** device, hold the hopping magnitudes and detunings fixed, independently characterize both correlations and loss in a tunable tag, and vary its overlap through zero. In the proposed gate, route all records including failures to a separate log. Compare the measured output mode and carrier with their input states for several probe superpositions, since a sector-dependent delay can record the probe even when the reflected intensities agree.
