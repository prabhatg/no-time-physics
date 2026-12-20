# Does return-triggered work tell time and distance apart?

[Forecast](clocks-plan.md) · [Evaluator](clocks.py) · [Results](clocks.log)

Supply the two comoving rails of [LAW-0344](../LAW-0344/rays.md), perfect immediate returns, a unit-mass free oscillator initially at rest, and impulse and calorimetric standards. At each departure kick the oscillator with impulse $r^n$ where n is the number of completed echoes. No timed pulse generator is needed. Equal **proper** intervals D are still a physical assumption. Free rotation of the vector $(p,ωq)$ between kicks gives
$$
2W=\left|\sum_{n=0}^{N-1} r^n e^{inωD}\right|^2
=\frac{1-2r^N\cos(NωD)+r^{2N}}{1+r^2-2r\cos(ωD)}.
$$
The oscillator is isolated apart from the kicks. The source must supply or accept the energy changes $p\Delta p+(\Delta p)^2/2$. The final reading is conserved until read. For $N=64,r=.75$ replacing the numerator by one costs at most $2.02\times10^{-8}$ relative to the limiting signal. With the supplied $ω=.7$ rad per proper unit and $ωD\in[0,π]$ invert the cosine. Only after that predict work at $ω=1.1,r=.5$ in independent preparations. Absolute rate is supplied. The continuous exponential law requires an additional limit with small proper spacing. The controller alone cannot enforce it.

Numerical propagation uses independent rotations with the integrated lapse on every trip. Relative RMS in percent over 4096 trials per row includes all clipping. The [log](clocks.log) gives delta-method 95% RMS half-widths and 1% failure counts. The simulated .2% meter is an assumption.

|History|Duration|Length from D/2|Held-out work|Added short pair length|
|---|---:|---:|---:|---:|
|Flat .7|.119|.119|.151|.391|
|Flat 1|.128|.128|.123|.176|
|Flat 1.4|.156|.156|.013|.073|
|Flat 4, aliased|87.8|87.8|166.6|87.8|
|Earlier flux twin|.124|2.581|.127|.205|
|New twin|.125|13.594|.121|.450|

For the earlier twin the cone-only length error was 6.54% at infinite counts. Here the additional work identifies a different lapse. The flat 4 control instead fails on every energy trial while the cone-only duration RMS is .275%. These instruments use different standards.

## Exactly equal bulk, flux, full echo period and all oscillator work, different instantaneous length

In flat-slice conformal coordinates with unit comoving gap and central reflection at x=0, set
$$
a=1-A\cos(2πx)+B C,\qquad C=\frac17\sum_{j=2}^8\cos(2πjx).
$$
Each full trip takes proper duration 2, while the reflection-slice length is $1-A+B$. For these even periodic histories the normalized cone mean equals $\langle a^3\rangle/a(0)$, averaging one period. The normalized bulk mean is $V=4\int_0^1(1-x)^3a^4dx$. Thus matching the *full independent aggregate count laws* to flat needs two equations. Unweighted causal incidence automatically agrees. No claim is made for the complete distribution of interior causal comparisons.

Take $.25\le A\le.30$ and $.36\le B\le.5$, so $a\ge.2$. The [Arb tests](clocks.py) convolve the finite Fourier coefficients. They check that $g=\langle a^3\rangle-a(0)$ changes sign from positive to negative across B for the entire A interval. Moreover
$$
g_B=3B/7+3\langle(a-1)^2 C\rangle-1\le3B/7+3(A^2+B^2/7)/2-1<0.
$$
The unique continuous root B(A) lies within .0001 of .3711 and .47992 at the two endpoints respectively. Using $4\int_0^1(1-x)^3\cos(2πjx)dx=3/(πj)^2$ for positive j, the enclosed signs of V−1 at those roots are negative and positive. Continuity proves an exact twin with length at least 1.06. The numerical root has A=.282159692, B=.439494126 and length **1.15733443**. Extra modes in the log are exploratory. All full-trip oscillators share the flat work regardless of frequency. These imposed geometries are kinematic rivals, with no stress equation imposed.

**New discriminator.** Add a rail at comoving fraction 1/256. Multiply the short inferred duration by 128 to estimate the initial length, which equals the reflection length by periodicity. The short train fails with 102% RMS on the new twin. The tiny phase makes inversion ill-conditioned and the lapse changes over successive echoes. A separately calibrated oscillator 256 times faster with just two kicks yields $2W=1+r^2+2r\cos(256ωD_{short})$. It estimates 1.15236 noiselessly and passes the registered noisy gate. This uses an extra spatial ratio and a frequency ratio, with a fresh alias risk. A fundamental metric generating these same records survives throughout.
