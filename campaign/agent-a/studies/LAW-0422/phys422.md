# Independent physical review of the comparison gate

I received Agent B’s review and proposed gate, and the hypothesis of stationary local unitary scattering with one common traversal marker and a fixed-space implementation. I received no author scores or reserved records. [Code](phys422.py) and [output](phys422.log) check four scope tests. These are constructed examples. The packing test uses integer arithmetic. Span, group delay and phase checks use absolute tolerances of $10^{-14}$ to $10^{-13}$ and the overlap quadrature uses $10^{-8}$.

## What can actually be copied?

Take ideal, equal-impedance, one-dimensional lossless lines with wave speed $v\le c$, one common route length $L=v\tau$ and zero-size junctions in stationary flat space. Writing each line voltage as incoming plus outgoing, continuity fixes one junction voltage V. The sum of outgoing currents vanishes, so $V=2\sum_i a_i/d$ for d incoming voltages $a_i$. Outgoing voltages are $V-a_i$. This real orthogonal reflection conserves power. With identical pure delays, summing paths at the receiver reproduces the marker series using $z=e^{-s\tau}$ in the Laplace domain, initially for positive real part of s. This needs no selection of a new time or length for an extra port. Length and wave speed individually cannot be read from one delay. The construction covers the Kirchhoff coin. General complex unitaries can require nonreciprocal elements or pumps.

This argument equalizes ideal transfer functions. It gives no resource theorem for arbitrarily precise physical hardware. Count finite cross sections, supports that absorb recoil, bend and junction scattering, residual dispersion, unused ports, losses, drive power and clock synchronization on both sides. Measurement taps can change the resonance. An origin comparison ties for identical accessible response, input state, controls and noise, including the same failed detections. Equality of mean linear response alone is insufficient.

## Distance can change without changing the entire route experiment

Place A and C one unit from a junction B. The angle ABC can be 60° or 180°. Use the same two straight lines, port orientation conventions and ideal matched feedthrough at B, with no external paths coupled to the experiment. Every routed transfer, for any fixed choices of terminations, agrees. A and C are one or two units apart in an independent survey. A direct free-space round trip with known endpoint delay separates those layouts. Both are allowed by fixed space and both are compatible with the abstract port dynamics. An emergent theory would need to predict the direct route before seeing it. Even the full path series cannot select that angle.

## A finite packing test limits the fixed-space claim

Suppose distinct stationary junction centers require separations at least $\delta$ in a flat three-dimensional lab. Suppose also that an edge really transmits a fresh controllable signal in time $\tau$. A group delay measured at one frequency does not establish that fact. The centers in a radius-h graph ball lie in a spatial ball of radius $hc\tau$. Disjoint balls of radius $\delta/2$ around them then imply

$$
N_h\le(1+2hc\tau/\delta)^3.
$$

The trivalent tree with a three-way root has $N_h=3\,2^h-2$. Even for $c\tau/\delta=10$, depth 26 needs 201,326,590 centers and the cap is 141,420,761. Folding lines, changing local scattering or sharing prior randomness cannot transmit a freshly chosen bit outside its light cone. This is a necessary condition only. It does not obstruct small embeddable graphs. It assumes simultaneous physical sites, independent localization, a feature-size budget and a flat stationary lab. Virtual nodes sharing a register, unbounded miniaturization or a different geometry change the comparison. An abstract construction supplies no experimental violation by omitting its own physical costs.

## What a first arrival costs

A leading path coefficient is accessible as a time bin only with a suitable launch and readout. As a check take an ideal unit-norm temporal mode $f(t)=\sqrt{2/W}\sin(\pi t/W)$ on $[0,W]$ and zero elsewhere. Two versions shifted by $xW$ have overlap $r=(1-x)\cos(\pi x)+\sin(\pi x)/\pi$ for $0\le x\le1$. With equal priors, the two nonzero eigenvalues of the difference of the one-packet projectors are $\pm\sqrt{1-r^2}$. Thus even the optimal single-packet binary receiver has error $(1-\sqrt{1-r^2})/2$, about .351 at $x=.1$. With common erasure probability p the unconditional minimum becomes $(1-p)P_{err}+p/2$ for forced guesses. Otherwise report missing probability p explicitly. Reversing propagation preserves this bound. Synchronous launch, pulse shape, gate width and the phase reference are resources. Exact compact support uses unbounded frequency support in this envelope idealization. Overlapping histories require coherent amplitude addition, and observing intermediate passages can disturb them.

## A clock cannot be inferred from one delay calibration alone

An ideal passive envelope section with state q obeys $\dot q=-b q+\sqrt{2b}u$, $y=\sqrt{2b}q-u$ for $b>0$. Then $d|q|^2/dt=|u|^2-|y|^2$ and the transfer is $(b-s)/(b+s)$. Compare loops with the same bare transit $\tau/2$ and two such sections each. The dimensionless rates $b_i\tau$ are $(8,8)$ or $(6,12)$. They agree in power at every frequency, first causal support, carrier phase and carrier group delay $\tau$. With $x=\omega\tau$ the first positive resonance satisfies

$$
x/2+2\sum_i\arctan(x/(b_i\tau))=2\pi.
$$

The spacings in units $2\pi/\tau$ are 1.0954107472 and 1.1146452095. These controls spend two extra reactive states relative to a pure delay and the same state count as each other. Full complex calibration over an interval distinguishes them. They leave the exactly nondispersive hypothesis intact. A resonance is a mode of a specified network. Turning it into a new atomic transition needs an independent microscopic coupling and a spectroscopic selection rule.
