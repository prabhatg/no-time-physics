# T39 · A count can identify elapsed events until the records are unwritten

Given equal prior odds of two or six turns, a reader seeing only the number of marks in six initially clear bits identified the correct event count on **78.4876%** of simulated preparations. Reading just the clock bit gave **51.9480%**. With initially randomized memory, count accuracy fell to **50%** even though every local interaction was performed. A clear memory thus supplied a physical resource for telling these two histories apart.

Each cell records the XOR of the clock bit before and after one turn, implemented coherently by two controlled flips around the rotation. G102 supplied the turn probability p=0.36 from an independent energy-transfer calibration. With fresh clear cells, the Hamming count has distribution Binomial(n,p). Its expectation divided by p equals the number of turns; a single observed count need not identify n uniquely. Six turns give an empty clear tape with probability (1−p)⁶=0.0687195. With initially uniform masks the count has distribution Binomial(6,1/2) for either n. The encoded readout assumes both a known blank baseline and an ordered sequence of locally accessed bits. [Calibration](G102_bond_calibration.csv) · [Bayes discrimination](discrimination.csv) · [Complete readout probabilities](observed.csv)

| Initially clear tape, six turns | P(clock returns to 0) | P(all memory cells read 0) | P(clock and all cells read 0) |
|---|---:|---:|---:|
| Forward | 0.500241 | 0.068719 | 0.068719 |
| Undo clock rotation only | 0.500032 | 0.068719 | 0.038881 |
| Undo all controlled gates in reverse order | 1.000000 | 1.000000 | 1.000000 |

The table distinguishes undoing a clock rotation from unwriting a correlated tape. The complete echo also returned the originally randomized memory to its initial mixed state, including its 1/64 probability of all zeros. A path-and-record calculation predicted the joint frequencies without a numerical circuit model. An independent 128-dimensional controlled unitary reproduced the joint outcomes to 1.56×10⁻¹⁵. All **45 checks** passed. The Hamming-count accuracy with a clean tape is exactly 76648061/97656250 for the declared equal-prior task. [Forecast](forecast.csv) · [Readout entropies](summary.csv) · [Checks](checks.csv) · [Figure](figure.svg)

The memory starts with low entropy in the useful preparation. A complete microscopic inverse consumes the stored record to restore that preparation. The simulation supplies the gate order and access to the full register; its reader never needs a timestamp. It models no work reservoir, thermal erasure or guaranteed permanent arrow. It gives an operational estimate of the number of these calibrated transitions. [Protocol](protocol.md) · [Replay](README.md)
