# Independent instrument audit · Electrons turning in magnetic fields

I received the [decision record](gate.md) before the lead scores, then implemented [electroncheck.py](electroncheck.py) separately. The magnetic dynamics and Phase II comparison are exploratory.

## What was measured

[Asner et al., Project 8, Eqs. 2–4, Figs. 2 and 3](https://arxiv.org/pdf/1408.5362#page=4) show a trapped conversion electron near 30 keV in a waveguide. The published value **1.61 ± .04 fW** is the loss inferred from the frequency slope of the **longest track segment** of this example. No separate initial-segment slope is supplied in the text. The experiment also quotes **.66 ± .16 fW** received, which depends on mode capture, and a **1.74 fW** free-space prediction at 90° pitch. Only the slope estimate tests total energy loss here. Its error cannot include every uncertainty of the transfer to a new dynamical model.

With $T=\hbar/(mc^2)$, uniform-field angular frequency $\Omega=|e|B/m$ in proper units and $b=(\gamma^2-1)\sin^2\theta$, the proposed power at small $\Omega T$ is $\hbar\Omega^2 b$. Eq. 3 in the experiment gives the vacuum electromagnetic result $(2\alpha/3)\hbar\Omega^2 b$. Using their 1.74 fW as the reference gives **357.66 fW**, over 220 times the observed estimate. A multiplicative suppression to about .00450 of the proposed loss would be needed, or .00484 at three quoted errors above the estimate. This is a scale test. Without a prediction for the waveguide and reservoir response we should not assign a Gaussian discovery significance.

For orientation, the mean field from the Fig. 3 calibration is .9421(3) T. The quoted .9467(1) T bore field excludes the trapping coil. Neither specifies the illustrated track's exact effective field. With the former and 30 keV, the approximate fractional slope is $\dot f/f=P/(\gamma mc^2)$ at fixed pitch. The observed estimate corresponds to roughly 463 MHz/s. The direct model calculation in that nominal field gives 350 fW and 100,569 MHz/s. Field and angle variations in [the log](electroncheck.log) are small by this standard. The strongest trapping setting accepts pitch angles near transverse, within about 5°. A drastic reduction via a nearly axial trajectory would lose confinement.

## Does a modified momentum law still give the conventional chirp?

For the stipulated external Lorentz force in uniform B use $L$ as the purely spatial generator rotating the transverse components with proper rate $\Omega$. Write $R=Y\cdot U$, $x=\Omega T$, $s$ for local proper increment and prime for its derivative. Conservation with the parallel outgoing channel gives $Y=(R I-TL)U$. Hence $Y^0=R\gamma$, and $(R\gamma)'=(1-R)\gamma/T$ because a magnetic force does no work. For complex transverse component w, $(R-i x)w$ represents the corresponding component of Y. Differentiating this expression using $T Y'=U-Y$, and imposing $U^2=1$, gives

$$
T R'=1-\frac{R(R^2+x^2)}{R^2+(1+b)x^2},\qquad
\frac{d\arg w}{ds}=\frac{\Omega(1-T R')}{R^2+x^2}.
$$

Long after the short transient and under slow cooling, $R-1=b x^2+O(x^4)$. Freezing b gives the local equilibrium equation $R-1=b x^2/(R^2+x^2)$, checked at high precision in the script. At $x\approx2.1\times10^{-10}$ the relative corrections to frequency are minute. The leading cooling rate in laboratory time is $d\gamma/dt=-T\Omega^2 b$. Thus changing stored momentum in precisely this way does not undo the slope transfer. The calculation assumes the observed radiation follows orbital phase and the external field has the standard magnetic coupling.

For 90° pitch the leading equation gives $(\gamma-1)/(\gamma+1)$ decaying exponentially at rate $2T\Omega^2$. Over 15 ms a 30 keV electron would reach about 10.2 keV, moving the cyclotron frequency up by about 947 MHz. At the free-space electromagnetic coefficient the drift is 7.32 MHz. The reported event exceeds 15 ms and contains collisions. These ideal numbers illustrate the scale, without fitting the event.

## Acceptance and a second apparatus setting

The nominal model chirp traverses about 108 bins of 30.52 kHz during one 32.8 μs transform. This could suppress detection of a rapid-loss population under the narrow-line reconstruction. A selected slow track challenges a deterministic law applied to every accepted electron. It does not constrain the full population fraction in a heterogeneous model without raw triggers, noise, failed launches and search efficiency. The outgoing channel alone also fails to specify a detectable electromagnetic spectrum.

[Project 8 Phase II, Fig. 26a and Sec. VIII D 3](https://arxiv.org/pdf/2303.12055#page=27) provide a useful additional check. At the 17.8 keV krypton line, over 25.8–26.0 GHz, all displayed mean first-track slopes lie below 700 MHz/s, with pronounced mode-dependent structure. Using the measured frequency to set $\Omega\approx2\pi\gamma f$ at transverse pitch gives 64,057–65,558 MHz/s under the strong rule and 312–319 MHz/s in the vacuum electromagnetic approximation. The 700 comparison is a graphical envelope, without a fit to point errors. The strong rule would need suppression throughout the band. A mechanism in which radiation depends on boundary conditions can evade a universal free-space mapping. Scanning waveguide impedance while fixing energy and pitch would separate a boundary-insensitive additional loss floor from mode-dependent cooling. Conventional radiation plus a history that stores negligible dissipative weight is still viable.
