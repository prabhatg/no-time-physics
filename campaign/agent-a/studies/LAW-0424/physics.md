# Why the switch works and how calibration can defeat it

## The hidden variable

Take two copies of 01, 12, 13, 30 and 20. Attach A to both 0 vertices and B to both 1 vertices. Only the endpoints of edges 20 at node 0 may be interchanged. In the straight circuit 2+ touches 0+. In the crossed circuit the shortest path goes through 1+ in two hops. This is a binary inverse problem with a known graph family. Arbitrary internal geometry is beyond the data. [Earlier derivation](../LAW-0422/math422.md) · [Exact port order](assemble.log).

At each frequency let J be the complete node scattering matrix, with internal ports first. With P mapping waves leaving the junctions back to their incident ports via 14 two-ports, the measured matrix is

$$
S=J_{ee}+J_{ei}(I-PJ_{ii})^{-1}P J_{ie}.
$$

We use voltage ratios in a common real impedance. The largest padded line singular values on the grid are .88844 and .87277. The joint matrices are contractions. A geometric series converges for each sampled frequency. This proves uniqueness of the internal forced solution there. It does not extrapolate to unsampled frequencies or certify transients of a fitted causal model.

**Exact common subspace.** Give both copies of each physical arm equal incident amplitudes. At each copy of a vertex, the port-labeled map is the same. A and B have exchange symmetry on their two internal arms. Propagating through paired two-ports keeps the incident amplitudes equal, even when the opposite endpoints of 20 exchange places. The entire next vector and both exterior outputs in orbit coordinates are identical. Iteration from zero proves equality at every order and in the convergent sum. This allows frequency-dependent complex loss, unequal reflections at the two ends, and even unequal forward and reverse transmissions. It requires identical oriented copies within each pair. Reversing both 12 edges also preserves it. [Z3](solver424.py) checks the real polynomial one-step identity for arbitrary paired port entries and the first difference for ideal real g. Polynomial coefficient equality extends to complex entries. The iteration and convergence arguments are analytic.

## Why weak passive leakage is quadratic

Label ports at each site by local arms and decompose waves into even and odd combinations of the two sheets. A crossing changes only the odd return. For a small local perturbation with the same even-to-even block in the two devices, a path contributing a difference must enter the odd subspace and leave it again. More precisely, if a local perturbation E is inserted in the same port coordinates, nominal resolvents R have a common even block. In the expansion R + RER + RERER + … the first term involving the different odd resolvent in the even output has two E factors. A family of matched smooth perturbations with those properties gives an order-two upper scaling, which can vanish further. A device-dependent change in the even block, or an odd readout, bypasses this argument. Do not infer that all manufacturing errors are second order.

In the pure-delay problem a launch at A has a single incident wave. At step k apply the coin $2\mathbf{1}\mathbf{1}^T/d-I$, record the B component, advance each internal wave to its other endpoint, multiply traversals of 1+ to 2+ in either direction by g and put zero on incoming leads. [The integer recurrence](solver424.py) multiplies each coin by six. It checks both directions through seven steps. With $6^{k+1}$ divided back out the off-diagonal coefficients agree through step six. Straight minus crossed at step seven is

$$
\frac{17+36g-6g^2-(11+48g-12g^2)}{216}=\frac{(g-1)^2}{36}.
$$

The reversal gives 1/9 in amplitude. The ideal probabilities for straight, crossed and reference are 625, 2401 and 2209 divided by 46656 (1.340%, 5.146% and 4.735%). This is a traversal expansion with no edge reflections. The switched bond is physically accessed. A mere change in the mathematical reference direction at both ends would cancel.

## Real lines and junction assumptions

[Component sources](sources.md) · [Wave solver](circuit.py) · [Tests](study.log) · [Nodal solver](nodal.py) · [Checks](nodal.log)

Both signal types use the four measured S entries, retaining measured imperfections. Matched pads on both ends each have amplitude $\sqrt{.9}$, multiplying each element by .9. The fitted phase slopes correspond to .689817 and 1.300361 ns. Fitting constant mean amplitude, pure delay, zero phase intercept and no reflection leaves RMS errors .01734 and .03147 in forward transmission. Largest padded reflections are .05965 and .05849 in magnitude. The calibrated component data need not be exactly reciprocal. Retain both directions and match the orientation across sheets.

For the extension replace the zero-size coin by a symmetric d-port lumped node. Current conservation with shunt admittance normalized to 50 ohms gives

$$
J_d=e^{-2i\omega t_a}\left(\frac{2\mathbf{1}\mathbf{1}^T}{d+G+i\omega Z_0 C}-I_d\right),
\quad C=.3\ {\rm pF},\ G=.01,\ t_a=5\ {\rm ps}.
$$

These are assumed stress values for a capacitive junction and arm delay. The two-arm pieces also use this model. The common mode scatters with $(d-y)/(d+y)$ inside the phase, while orthogonal modes get −1. The magnitude bound follows from $\Re y\ge0$. Real fixtures can have arm asymmetry, inductance and radiative coupling. The second solver independently stamps $(I-S)(I+S)^{-1}$ for every branch into the ten-node admittance, adds the shunt terms and external sources, and solves for node voltages. It agrees within $2\times10^{-13}$ in each of 32 full sweeps across geometry, length, junction, switch and the one-arm delay. This is an implementation cross-check with shared physical premises.

|Quantity in junction model|100 mm|200 mm|
|---|---:|---:|
|Maximum passive difference at 2 ps mismatch on A to 0+|.00008337|.00008258|
|Passive RMS forward difference for that mismatch|.00000617|.00000467|
|Forward RMS difference with one switch and matched arms|.07444|.05960|
|Reverse RMS difference with one switch and matched arms|.07465|.05993|
|Passive RMS forward difference with one fixed set of ±2 ps errors on 14 edges|.0000857|.0000462|

The 1 to 2 to 4 ps changes produce approximately fourfold successive growth in leakage. For the 14-edge pattern scaled to ±10 ps, a receiver knowing the errors in advance and measuring all four entries with independent .01 quadrature noise has passive equal-prior errors .00034 and .03555. At ±2 ps they were .445 and .471. One fixed pattern illustrates a failure mechanism. It supplies no distribution over actual manufacturing errors. **Close the exact passive equality claim for asymmetric hardware.** The switch may still improve discrimination. Passive leakage must be measured independently of its success.

## Why a single time bin is unsafe

Multiply the measured complex sweep by $\exp(7i\omega\hat\tau)$, take an unweighted mean and divide by the seventh power of the mean padded line magnitude. With discrete frequencies $f_0+k\Delta f$, a delay error x enters with leakage factor
$e^{-2\pi i(f_0+(N-1)\Delta f/2)x}\sin(\pi N\Delta f x)/(N\sin(\pi\Delta f x))$
with continuous limits. A 10 MHz spacing aliases delays modulo 100 ns on this grid. The first envelope zero is near .498 ns. Off-grid paths, reflections, the intercept and accumulated junction phase all matter.

For 100 mm the ideal reference, straight-on and crossed-on values would be .21759, −.11574 and −.22685. The simulated rectangular projections with measured lines and ideal nodes give .25742+.02845i, −.11825+.02853i and −.19600+.01277i. With junctions they give .10333−.18143i, −.05062+.09097i and −.09479+.16114i. These numbers show why the study uses a complex template across the band. It recovers a label without claiming to measure a pure seven-traversal probability.
