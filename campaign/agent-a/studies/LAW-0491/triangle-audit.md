# Independent audit · Two protected coherences

Let $p_S$ be the rate for **exactly** subset $S$ receiving the same kick $\theta$. Let $r=\omega/\sin\theta$, $k=1-\cos\theta$ and impose marginal rates $r,r,2r$ with the same streams in both experiments. Counting the two unit gaps minus the double gap gives $p_C=p_A+p_B+2p_{AB}+p_{ABC}$. The $A$ versus $B$ exchange and $AB$ versus $C$ conversion decay rates obey

$$
\Gamma_E/k=p_A+p_B+p_{AC}+p_{BC},\qquad
\Gamma_C/k=p_A+p_B+p_C+2(1+\cos\theta)p_{AB}+p_{ABC}.
$$

The factor for $AB$ follows from $1-\cos(2\theta)$. Summing and eliminating $p_C$ gives

$$
(\Gamma_E+\Gamma_C)/k=2r+2(p_A+p_B)+2(1+\cos\theta)p_{AB}\ge 2r.
$$

Equality requires $p_A=p_B=p_{AB}=0$. The entire equality segment is $p_C=p_{ABC}=g$, $p_{AC}=p_{BC}=r-g$ for $0\le g\le r$. It gives $(\Gamma_E,\Gamma_C)=2k(r-g,g)$. If stream statistics depend on preparation, the two opposite endpoints can protect both experiments separately.

## Escape preserving the complete isolated one-clock laws

Set $\phi=\theta/2$. Use two global Poisson mark types at rates $r(1+\cos\phi)$ and $r(1-\cos\phi)$. At the first rotate both low gaps by $\phi$ and at the second rotate both by $\phi+\pi$. At either mark rotate the high gap by $\theta$. These rotations are proportional to the actual gaps modulo full turns. Every mark preserves both coherences exactly, without changing its statistics between experiments. Yet each low clock has generator

$$
r[(1+\cos\phi)e^{i\phi}+(1-\cos\phi)e^{i(\phi+\pi)}-2]
=r(e^{i\theta}-1).
$$

The high clock has twice that generator. Populations are unchanged. Thus all isolated one-clock channels agree, including compositions with local probes that do not inspect the hidden marks. The counterexample relaxes the fixed elementary angle, permits a large advance and preserves additivity as an ordinary shared random time. A direct counter of microscopic marks would distinguish it.

## Readout

Measure both quadratures with the same independently chosen exposure and select the preparation without changing the noise source. The conversion phase velocity in the elementary model is $-2(1-\cos\theta)\sin\theta\,p_{AB}$ in the positive-phase convention. One quadrature alone can mistake phase for decay. The normalized contrast product at fixed exposure $t$ obeys $V_E V_C\le e^{-2\alpha\omega t}$. With an independent reference stopped at count $N$ of rate $R$, the weaker exact bound is $V_EV_C\le(1+2\alpha\omega/R)^{-N}$ by multiplying the two denominators and dropping nonnegative terms. Exposure calibration, pump phase, correlated analysis pulses, joint controls spanning different excitation numbers and discarded outcomes must be accounted for. Decay inferred solely from bare-state populations cannot establish either coherence.
