# Laboratory test · change the duration, keep the endpoint

**Cheapest decisive test of the two specified linear responses.** Two quadrature channels on a programmable state-variable filter can replay each mode sequentially, using an independent digitizer and ramp generator. This checks the transfer calculation only. For a physical many-body analogue use an existing quasi-2D gas with a flat central region and tunable attraction. [Observed quench fragmentation](https://arxiv.org/abs/1907.12550) motivates the platform. The following two-mode ramps and error budget are proposals. No shot data were collected. Neither platform tests the existence of cosmological dark matter.

## Mechanism and calibration

For an initially near-noninteracting dilute Bose gas the linearized continuity and phase equations give, for fractional density $u$, phase $v$, $\epsilon_k=\hbar k^2/(2m)$ and $g n/\hbar$ in radians per second,

$$
\dot u=2\epsilon_k v,\quad
\dot v=-(\epsilon_k/2+g n/\hbar)u,\quad
g n/\hbar=-4K t/T,\quad \epsilon_k=K r^2 .
$$

Set $K=54.77226$ radians per second. The two kinetic frequencies are 140.217 and 219.089 radians per second. Thus $r=1.6,2$ and $k_1/k_2=4/5$. Calibrate dispersion in the free gas with independent recoil spectroscopy, density and interaction separately. Check spatial transfer with a reference grating. The end attraction is the same for both runs. With $\tau=t/T$, $KT=\sqrt{0.3}Y$ the mode equation is exactly the reduced onset equation in [history.md](history.md). This analogue matches the soft linear dynamics only. Its equation of state, equilibrium sound speed and wall tension need not match the relativistic field.

Launch a weak traveling sideband with $v(0)=-iu(0)/2$ using a phase-referenced Bragg pulse. The opposite Fourier coefficient is its conjugate. Use separate randomized preparations per mode to limit mixing. Start at fractional contrast 0.002 or below, verify half-amplitude scaling, and require depletion, loss and amplified background noise small enough for the bias budget. Measure the modulus of the coherent density Fourier coefficient relative to a matched launch calibration. Use both quadratures and correct imaging attenuation and modulus noise bias before taking logs. The observer needs a phase reference, a calibrated length, a clock gate, a coupling ramp, pump energy and heat removal. A quench has an external work source.

|Ramp duration|Gain at 1.6|Gain at 2|Log ratio $D$|
|---|---:|---:|---:|
|10 ms|1.9500|2.1753|−0.10933|
|30 ms|13.7410|9.5317|+0.36577|

[Calculation](lab.py) · [Outputs](lab.log). Each gain is an amplitude ratio. An endpoint ranking by instantaneous growth favors 2 both times. The longer ramp makes the longer wave win. A generic time-dependent Bogoliubov calculation predicts this too. Agreement would discriminate against endpoint selection, with no preference over conventional dynamics.

## Prospective decision

Use independent paired blocks, each with the two transfers and matched launch references. Assume Gaussian paired log errors with standard deviation bounded by 0.20 and aggregate signed systematic bounded in magnitude by 0.03 separately per ramp. Qualify this independently in a pilot. No power claim applies if phase stability, finite size, image resolution, calibration drift, losses, heating or correlations violate those bounds. For the 30 ms test alone, 24 blocks give a one-sided critical value $0.03+2.576(0.20)/\sqrt{24}=0.13516$ for $D\le0$. The worst-case predicted power is above 0.99999. This is the low-cost primary comparison.

For the full reversal allocate an additional 441 blocks at 10 ms, require mean $D<-0.05453$ there and the long-ramp criterion above. Each one-sided threshold spends 0.005, family size at most 0.01. Worst-case joint power is at least 0.99538 by a union bound under the stated model. Cost is at least 930 driven launches plus references, losses and pilot. Count every preparation. Record silence, clipping, missed starts and lost shots as unresolved. An incomplete planned sample is inconclusive. No outcome-dependent replacements. Power is conditional on complete qualified records. Reversing the seed direction should preserve gain. Repeat at zero attraction for unit gain and with randomized launch phase to identify preparation artifacts.

Failure under calibrated conditions challenges this mapping. A separate wall test would require a self-bound medium with calibrated interactions across the full density range. Measure planar excess energy per area by subtracting the coexistence bulk energy at fixed charge, then vary interface area. A relative uncertainty well below 6% is needed to distinguish the wall rival. The linear apparatus cannot decide that question. No decisive direct dark-matter experiment can be costed until the scales, yield, portal and survival are specified.
