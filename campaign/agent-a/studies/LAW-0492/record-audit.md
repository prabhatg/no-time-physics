# Independent physical audit · What counts as a record?

I received the [decision record](gate.md), without a visibility score. [Independent calculations](recordcheck.py) use the fixed SI inputs. All numerical distances in this audit are illustrations.

## The channel constant

For a stationary ideal reflector, one incident massless quantum of angular frequency $w$ gives the support a downward impulse $2\hbar w/c$. Its outgoing energy is $\hbar w$. With no unreflected power or other sources of momentum, the outgoing gross power is $P=Fc/2$. Net energy absorbed by an ideal stationary mirror is zero. The source must supply the incident power or recycle it. A free atom would take recoil energy, and the support and trap can change state. The model requires perfect specular reflection and negligible fractional energy change. For independent free kicks the centered kinetic heating rate would be $J\langle q^2\rangle/(2m)$, not the net outgoing power. In a trap this needs a motional response model.

For one right-moving gapless bosonic mode family with no independent zero mode, there are $dw/(2\pi)$ modes per unit time. At inverse energy $\beta$, the logarithm of the partition function per time is $\pi/(12\hbar\beta)$, integrating $-\ln(1-e^{-\beta\hbar w})$. For K such channels the Gibbs upper bound on entropy flow in nats/s is

$$
\dot S/k_B\le\beta P+K\pi/(12\hbar\beta).
$$

Minimizing gives $C=\sqrt{K\pi P/(3\hbar)}$. Unassisted classical messages decoded from this output are bounded by its average state entropy by the Holevo bound. Use a long stationary block, empty incoming noise floor, finite power above vacuum, no bypass memory, side channel or shared entanglement. Every additional polarization, angle or spatial path must be counted. A finite initial memory adds boundary capacity. Channel loss, restricted spectrum and timing demands can tighten the ceiling. Equality requires usable coding and is not assured for a stream of fixed impulses.

This agrees with [Pendry (1983)](https://doi.org/10.1088/0305-4470/16/10/012). See [single-channel qualifications](https://arxiv.org/abs/quant-ph/0001007), [bosonic channel capacity](https://arxiv.org/abs/quant-ph/0308012) and [2026 review of receiver limitations](https://arxiv.org/abs/2604.07087). [Microwave heat transport over a metre](https://doi.org/10.1038/nphys3642) tests the thermal conductance quantum. It offers no direct measurement of a gravitational channel count.

For one channel the protocol gives $P=3.24205\,10^{-16}$ W, $C=1.79426\,10^9$ nats/s and $J\le2.58857\,10^9$ per second **if each mark communicates a fresh independent bit**. If instead the receiver must recover a source-side Poisson occupancy history, take disjoint preset bins of width $(\ln2)/J$. Each occupancy is an independent fair bit, requiring $J$ nats/s and hence $J\le C$. This stronger test presupposes a clock for registering the bins. Timing randomness generated locally during detection need not communicate anything about an upstream history. With allowed bit error e, Fano's inequality reduces the per-bin requirement to $\ln2-H_2(e)$ in nats. Erasure heat requires its own bath and memory conditions. A reversible known update has no universal one-bit debit.

## Countermodel at the same force

A monochromatic coherent state at frequency $\nu$ reflected in an ideal single mode gives Poisson number statistics of intensity $J=P/(h\nu)$. The two paths imprint different field phases. Their outgoing coherent-state overlap gives $\Gamma=2J\sin^2(qd/(2\hbar))$ and $\Omega=J\sin(qd/\hbar)$ up to orientation, with $q=2h\nu/c$. No independent message is sent. As the carrier frequency is lowered, $J$ grows, $\Omega\to Fd/\hbar$ and $\Gamma\to0$. At 1 MHz, $d=10$ μm, the model gives $4.89\,10^{11}$ quanta/s and $\Gamma=.043$ per second. This is an illustrative steady-state sequence of increasingly soft carriers. It requires a port that reflects those frequencies. It is not evidence that cesium actually reflects them. Finite bandwidth, finite duration and elastic coupling limit an apparatus. [Radiation-pressure shot noise](https://pubmed.ncbi.nlm.nih.gov/23413350/) is a real optical mechanism. An emitted field in which an upstream random symbol can be decoded is an extra resource.

Common fluctuations shared by every atom in a shot can shift an entire fringe without reducing its single-shot contrast. Feedback using measured impulses could restore phase. A phase-insensitive fringe extraction constrains the model only if unresolved impulses are sufficiently independent between samples.

## Exploratory strengthening using the same bosons

For K = 1, assume precisely one specularly reflected boson per event in the signal stream. Let the mean outgoing occupation $n(w)$ determine both $P=\int\hbar w n(w)\,dw/(2\pi)$ and $\Gamma=\int(1-\cos(2wd/c))n(w)\,dw/(2\pi)$ under the independent Poisson kick law. Thermal statistics are not assumed. Define $\beta=\sqrt{\pi/(12\hbar P)}$, $u=\beta\hbar w$, $\epsilon=2d/(c\beta\hbar)$, $y=\Gamma/(C\epsilon^2)$. Then $Fd/\hbar=C\epsilon/2$. The shot-noise disk and 90% response imply $J/C\ge.9^2/(8y)$.

Apply the Gibbs upper bound using the dimensionless cost per occupied boson $L(u)=.2u+2.5(1-\cos(\epsilon u))/\epsilon^2$. This uses a trial reference state, independent of attainability. For $b=\ln2$,

$$
\frac{.9^2 b}{8y}\le\frac{bJ}{C}\le
2.5y+U,\qquad U=.1+\frac{3}{\pi^2}\int_0^\infty -\ln(1-e^{-L(u)})\,du .
$$

For $\epsilon\le.002$ (including $0<d\le80$ μm with these inputs), on $[0,50]$ use $L\ge.2u+2.5(.499)u^2$ by the cosine remainder. Above 50 use only $L\ge.2u$, which permits wraps. The code integrates an upper bound using left rectangles, bounding the first interval of width h by $h[1+\ln((1+.2h)/(.2h))]$ and the tail by $e^{-10}/[.2(1-e^{-10})]$. At 50,000 subdivisions $U<.59614$, confirmed at twice the resolution. The positive quadratic root demands

$$
\Gamma\ \ge\ 1.23\,\frac{(.9Fd/\hbar)^2}{2J_{\max}}.
$$

This is a tightened necessary condition, conditional on an extra spectral identification. It uses conservative quadrature with floating point, not an interval-arithmetic certificate. A broad entropy-carrying spectrum and perfectly monochromatic recoil cannot be optimized independently. Packets with multiple bosons per event, ancillary record carriers and non-Poisson backaction require a different calculation.
