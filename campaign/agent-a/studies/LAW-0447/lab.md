# Laboratory proposals

## Primary bench test · Does the same wave carry the same mechanical work?

The [tidal equations](source.md) admit a trap. The response to prescribed stress can agree exactly even though two models predict different forces back on the source. Test this with a mode and an oscillator which can exchange energy in both directions.

Choose one unit-normalized shear, for example an xy stress with profile $\cos kz$. Its divergence vanishes. At linear order take $S=\lambda y$ where y is the displacement of a tunable unit-mass oscillator. Let $\dot E=kB,\ \dot B=-kE+8\pi G k\lambda y$ in one real quadrature. Write $W=(E^2+B^2)/2$ and

$$
H=\kappa_s W+(p_y^2+\Omega^2y^2)/2-8\pi G\kappa_s\lambda yE,\qquad
\{E,B\}=k/\kappa_s .
$$

Both models obey the same E equation. Mechanical reaction is $8\pi G\kappa_s\lambda E$. Compare metric work $\kappa_s=1/(8\pi G k^2)$ and a local curvature store $\kappa_s=1/(8\pi G k_0^2)$. Put $x=\sqrt{\kappa_s}E/k$. The canonical stiffness matrix has diagonal $k^2,\Omega^2$ and off-diagonal $-g$ with $g=8\pi G\sqrt{\kappa_s}\lambda k$. At resonance $\Omega=k$,

$$
D(k)=(\omega_+^2-\omega_-^2)/2=|g|,\qquad
D(2k_0)/D(k_0)=1\ \text{or}\ 2 .
$$

Use $k_0=1$, $\lambda\sqrt{8\pi G}=.2$ in scaled units. Both total quadratic energies are positive at both settings. The expected angular frequencies normalized to the reference are

|Setting|Metric work|Local curvature store|
|---|---|---|
|Reference|.89443, 1.09545|.89443, 1.09545|
|Twice the wave number|1.94936, 2.04939|1.89737, 2.09762|

[Four independent time integrations](sources.py) and [checks](sources.log) compare normal modes and total energy to $10^{-9}$. These oscillators implement a mechanism. They do not produce measurable gravitational radiation.

**Apparatus.** Estimate $100–500 incremental using a microcontroller or real-time audio board, converters and a tunable electrical resonator, assuming an existing computer and oscilloscope. Use e.g. a 1 kHz reference, a sample rate well above both resonances and an independently measured time base. Implement the wave mode, measure the physical oscillator voltage and current, apply the reciprocal force through a transconductance stage and record supply power. Hide the choice of return law from the analyst. A programmed open-loop trace can fake forward transmission, so also measure the oscillator reaction after the drive is disconnected.

1. Disable coupling and measure each bare frequency and damping. Calibrate drive-to-mode conversion and spatial overlap separately at both settings. Do not calibrate the return gain at the second setting. Reverse drive polarity and exchange pickup channels. Reject clipping, unstable feedback and unresolved peaks by fixed pilot criteria.
2. Use impulses with both signs, fit the two ringdown frequencies and cross-check by a swept drive. Correct detuning using $D^2=g^2+(k^2-\Omega^2)^2/4$. Bound contact resistance, oscillator mass, residual gain drift, sampling delay, loss and phase errors before revealing labels.
3. For each unknown take 16 independent paired reset blocks. Classify mean ratio above 1.5 as the local store. Under conditional Gaussian block SD ≤.25, aggregate absolute bias ≤.05, joint completeness ≥.998, the worst conditional error is $\Phi(-7.2)=3.01\times10^{-13}$. With no decision on incomplete sets, unconditional false call probability is below .01 and correct-call probability at least .99799. These are conditional design figures. A failed pilot or unstable nuisance calibration makes the test inconclusive. Count every launch and missing readout.
4. Vary the oscillator stiffness and test the detuned relation. An unconstrained frequency-dependent coupling $\lambda(k)\propto1/k$ lets the local model imitate metric work. Without independent calibration of the coupling, the proposed test loses identifiability.

## Two secondary tests

* Program symmetric storage of four two-state labels. Inject normalized helicity one and two modes separately with known spatial periods. Read stored and rejected intensity every cycle. Compare 32 and 512 hops with the same phase counter. The unwanted signal should retain .396 and .944 of its initial intensity at one wavelength. Repeat with ports closed and with reversed update order. A physical optical implementation would also need state preparation, a determination of undetected losses and a costed supply of fresh ports.
* Retain [LAW-0446's three-load comparison](../LAW-0446/lab.md) on the same programmable platform. Measure switching work for all eight subsets in randomized order and subtract singles and pairs. Use normal and reversed loading ramps and successively smaller strengths. Two rules with identical two-source calibration predict a normalized connected coefficient of 1 versus 1.370 at background +.2 and 1 versus .630 at −.2. This tests nonlinear response independently of the mode-splitting experiment. The new walk by itself supplies no value for that coefficient.

The [cosmology reanalysis](cosmology.md) needs no new equipment and already disfavors the proposed boundary component. No hardware measurements or vendor quotes were obtained.
