# Two ways to read the exchange

## A clock made of heat arrivals

As a separate single-packet experiment, send one quantum per trial from the smooth wall ports at $\nu=1.5$, normal incidence. Choose the incident port with Boltzmann weights proportional to $\exp[-\mu(\nu+w z_i)/T_i]$. This is a dilute packet protocol. It does not replace the many-boson thermal calculation. Record the inward heat count $Y=e_i-e_j$ and outward charge J for **every** contact, including reflections. Stop on first reaching m net heat counts. No instrument reading of elapsed time is needed for that stop.

For independent and identically prepared contacts with $\langle Y\rangle>0$ define $a(z)=E[z^J;Y=1]$, $b(z)=E[z^J;Y=-1]$, $c(z)=E[z^J;Y=0]$, where the semicolon denotes expectation times the indicated event's indicator. First-step conditioning gives

$$
g=a+cg+bg^2,\qquad E[z^{J_{\rm stop}}]=g^m.
$$

The root continuing to 1 at z=1 is the single-level transform. A backward step requires two new passages. A reflection has zero heat but can transfer charge. Changing a common waiting time leaves the distribution unchanged. Differentiation or a stopped centered random walk gives

$$
E[J_{\rm stop}]=mR,\quad R=\frac{E[J]}{E[Y]},\quad
\mathrm{Var}(J_{\rm stop})=m\frac{E[(J-RY)^2]}{E[Y]} .
$$

The increments are bounded and positive drift gives finite mean stopping time. Controlled reset, port selection and a complete arrival record are essential. At fixed exterior 0.75 GeV and m=8, the results are

|Bulk temperature|Mean charge at the stop|Variance|
|---:|---:|---:|
|0.375 GeV|−2.002|7.840|
|0.500 GeV|+1.061|48.053|

The same eight counts can indicate opposite charge flow. [stop.py](stop.py) checks the transform and propagates raw moments independently. At the second temperature a cap of 1,024 trials left 0.03174% unfinished and failed the original accuracy test. We extended the cap to 5,120. The completed probability then rounds to one. [Log](stop.log). Counting records supplies order and a relational stop. It does not fix a duration, energy standard or distance.

### A challenge even to complete pair data

Let independent heat signs be biased toward positive heat. Independently set $J=M\sigma$ with identically biased independent signs $\sigma$ and fair binary activity masks M. Compare independent masks with consecutive blocks drawn uniformly from 000, 011, 101, 110 with a stationary uniform block offset. Every pair at every lag is independent in both models, including the full independent heat record. The hidden process has reversal-symmetric mask statistics. With the same sign biases both models can have the same forward/reverse fluctuation ratio. Yet three consecutive contacts all carry charge with probabilities 1/8 and 1/12. The probability of an odd mask count in a triple changes from 1/2 to 1/3. Independent random-phase resets and a threshold of 5/12 at 340 triples bound either Hoeffding error by 0.009 under perfect readout. This mathematical rival requires a correlated reservoir. It does not claim to be the droplet dynamics.

## Laboratory test of the statistical prediction

A two-resonator device can test the counting law independently of the failed cosmology. The physics target is whether linear passive quantum mixing predicts high-occupation behavior once single-quantum mixing and thermal inputs have been fixed. [Microwave number readout](https://arxiv.org/abs/2010.04817) and [parametric beamsplitting](https://arxiv.org/abs/2303.00959) provide component precedents. Their performance does not establish the error budget of this experiment.

1. Prepare two independent geometric number distributions with ratios $r_+=\exp[-\mu(1.5+w)/T]$ and $r_0=\exp[-1.5\mu/T]$ using the dimensionless ratios in the model. The apparatus does not require a GeV laboratory temperature. Verify occupancies and lack of correlations. Record the initial charged-mode occupation without demolition or prepare randomized Fock inputs with the same distribution. Include the vacuum. Use pulse energy bookkeeping for a frequency converter, including its pump.
2. Calibrate the two-mode mixing angle with single excitations only. Target 0.81881 radians, corresponding to transfer probability 0.533387. Lock the pulse, reverse its phase in control runs, test identity and full swap, randomize preparation order and measure cross talk, loss, dark counts and reset memory. For a number-preserving two-port mixer total excitation before and after agrees. Record mismatches and failed reads even when using error correction.
3. Take 200,000 reset trials. Blind the analysis to all but J modulo four after subtracting the incoming charged occupation. Read the two low bits. Use the two-channel relation $V=0$ for the second harmonic in [statistics.md](statistics.md), and report the unconstrained residual separately. At 20,000 simulated repetitions of this design, the middle 95% of inferred affinities is 0.472–0.516 for a true 0.4941. The middle 95% of inferred $P(|J|\ge4)$ is 0.01107–0.01210. About half the unconstrained second weights are negative at this boundary. This is sampling noise. The three-port extension at 2.5 returns a negative second weight in about 8.7% of simulations. Do not silently discard those runs.
4. In a **separate 42,000 trials** unlock the full register. The lower-tail nonlinear rival in [rival.log](rival.log) and the passive prediction differ despite identical population histograms modulo four and identical first two moments. Test the specific rival with null probability 0.00829420 versus 0.01156620 under passive mixing. With total absolute probability error no larger than 0.0005 in either hypothesis, 416 or more large transfers reject the rival with size at most 0.00884 and power at least 0.9901. These [binomial calculations](lab.log) are for two fixed predictions from separate calibration. The finite training histogram alone does not guarantee this error budget. A low count does not uniquely establish the rival.
5. The 242,000 trials exclude calibration, independent resets for correlation checks and invalid runs. At an illustrative 10 ms per reset this is about 40 minutes of active acquisition before overhead. An incident total above 15 has model probability about $6.7\times10^{-6}$ for the first test. Account for it and any unresolved outcomes by worst-case assignment. If independent validation of the total classification and calibration errors fails, do not claim the quoted power. Changing pump strength or the gate duration can change both the spectral resolution and the number of modes. Resolve that ambiguity before interpreting disagreement.

A positive outcome supports the statistical constraint in the device. It would not establish a dark droplet, a cosmic survival mechanism, or an origin for time. A discrepancy surviving the controls would motivate a search for hidden ports, nonlinear scattering or correlated input states.
