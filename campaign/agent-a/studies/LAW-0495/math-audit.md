# Independent mathematical audit · Energy, torque and a reversal test

I received the [protocol](gate.md) before seeing the numerical decisions. The nonexponential extensions here are exploratory. The metric is (+---), s is the supplied geometric-mean interval in seconds and all histories below are prescribed and future timelike. Forces are evaluated on those paths. Realizing them requires an actuator.

## Which histories can radiate positive energy?

Write $Y=\int_0^\infty k(a) U(s-a) da$ for a nonnegative normalized causal density with bounded variation and finite right limit at zero. An instantaneous atom of weight w may also be included by reducing the integrated density to $1-w$ and adding $wU$. Put $D(a)=U(s)\cdot U(s-a)-1\ge0$. With mechanical force K orthogonal to U and emitted four-momentum per ds parallel to U,

$$
K=mc(Y'+hU),\qquad h=-U\cdot Y'=\int_{(0,\infty)}D(a)(-dk(a)),\qquad
R-1=\frac{d\sigma}{ds}-1=\int_0^\infty D(a) k(a)da .
$$

The derivative follows by integration by parts. The instantaneous term contributes no loss on smooth paths. Lab outgoing power is $mc^2 h$ since the boost factor cancels the conversion from ds to lab time. For the frozen exponential $h=(R-1)/T$ exactly. For **all** smooth histories, positivity of h is equivalent to k nonincreasing up to null sets. A positive part of dk can be isolated by a nonnegative smooth test supported away from zero, approximated by squared small rapidity excursions with $D=\cosh\eta-1$. If h must equal a constant times $R-1$ on every path, then $-dk=k\,da/T$ on the open half-line. The delayed part must be exponential. This rigidity requires the stipulated clock rule.

## Circular test and a bound without a fitted timescale

Take $U=\gamma(1,\beta\cos bs,\beta\sin bs,0)$ with $b=\gamma\Omega$, where Ω is lab angular frequency. Define $C+iS=w+\int k(a)e^{iba}da$. The spatial Y rotates with components $\gamma\beta(C,-S)$ in the instantaneous velocity and inward basis. Then

$$
R-1=\gamma^2\beta^2(1-C),\quad
h=\gamma^2\beta^2 b S,\quad
K_{\rm inward}=mc\gamma\beta b C .
$$

The last expression is the spatial inward component of **four-force**, so the lab radial force ratio at fixed speed and radius is C. Thus any excess clock rate requires a deficit in radial response at fixed coasting mass. An independent velocity reader is essential. A momentum inferred by assuming magnetic rigidity would hide that test. For the exponential, $C=1/(1+z^2)$ and $S=z/(1+z^2)$ with $z=bT$.

Every monotone density is a mixture of uniform boxes of widths L, using mixing measure $-L\,dk(L)$. Add w at width zero. For a box let $x=bL$. Then $C=\sin x/x$ and $S=(1-\cos x)/x$. By Jensen,

$$
1-C\ \ge\ \tfrac23 S^2
$$

for every such mixture. Indeed $F(x)=3x(x-\sin x)-2(1-\cos x)^2$ vanishes with its first derivative at zero. On $[0,\pi]$, $F''=2(1-\cos x)(1-4\cos x)+3x\sin x\ge5(1-\cos x)^2$. For $x\ge\pi$, $3x(x-1)>8$. The coefficient is sharp as a single box shrinks. This is a lower bound. It cannot bound the clock shift from above using only a power limit.

A uniform box over exactly one revolution has $C=S=0$, so a nonzero shift costs no steady loss. Here even the external force vanishes for circular motion. The inverse dynamics are pathological. Mixing in instantaneous weight w gives $C=w$, $S=0$, so a radial force measurement can still expose it. More generally zero loss at positive b requires every nonzero box width to be a whole number of periods. Two incommensurate steady drives defeat this exact evasion. Finite errors require additional control of long histories.

## Angular momentum obstruction

For $P=mcY$ and all transfers placed at X, the orbital angular-momentum derivative includes $mc^2U\wedge Y$ beyond the torques from momentum flux. Without intrinsic emitted or applied torque an internal tensor must satisfy $J'_{\rm int}=-mc^2 U\wedge Y$. On the positive circle this implies

$$
\frac{dJ^{12}_{\rm int}}{dt}=mc^2\gamma\beta^2 S
=\frac{P_{\rm out}}{\gamma^2\Omega}.
$$

A finite periodic internal state cannot supply this secular change indefinitely. The external torque $P_{\rm out}/\Omega$ exceeds the localized emitted orbital torque $\beta^2 P_{\rm out}/\Omega$ by exactly this amount. Reversal flips the torque. Intrinsic radiation angular momentum, a displaced contact or a surrounding field can repair the bookkeeping. The outgoing four-vector alone leaves that choice open.

## A pulse comparison with no kernel fit

Prepare a stationary history at $U_0$, switch to $U_1$ for proper dwell L and return to $U_0$. Compare elapsed σ against a matched geometric reference through recovery. Assume $w=0$ and finite mean lag. Put $A=U_0\cdot U_1-1>0$. For each lag a, the current and delayed velocities differ over a total duration $2\min(a,L)$. Integrating and using parts yields

$$
\Delta\sigma=2A\int k(a)\min(a,L)da,\quad
H=\int h\,ds=2A\int_0^L k(a)da,\qquad
\frac{d\Delta\sigma}{dL}+H=2A .
$$

An atom w at zero changes the right-hand side to $2A(1-w)$ for the smooth-switch limit. Equal speed on both legs makes total lab loss $\gamma mc^2H$. For an exponential $\Delta\sigma=T H$. A box of width 2T matches the exponential's mean lag and low-frequency Larmor coefficient. At L=T the normalized clock excess and loss are .75 and .5 for that box, versus $1-e^{-1}$ for both exponential readings. Complementary delay scans identify k in the idealization.

These are limits of fast smooth turns in this memory model. A hard jump is unsuitable for comparing ordinary Larmor power, which depends on ramp duration. Measure the actual pulse shape, subtract ordinary backgrounds only with a separate model, count all launches and allow for position changes on reunion. No accessible sub-Compton switch or independent clock readout has been supplied. [Checks](mathcheck.py) verify finite cases and a delay discretization.
