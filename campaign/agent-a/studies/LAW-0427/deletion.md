# Is the occupied channel necessary for the signal?

[Implementation](network.py) · [Pulse checks](pair.py) · [Output](pair.log) · [Reconstruction](response.md)

## Identical one-site experiments

Let the visible modes be A and B. In the ordered basis $A,L,R,B,d_L,d_R$, take a real four-mode chain with weights $(\sqrt3/2,1,\sqrt3/2)$ on the first four modes. The last two form an isolated dimer with weight $\sigma=\pm1$. All diagonal entries vanish. Physical internal modes are $q_j=(j+d_j)/\sqrt2$ and $p_j=(j-d_j)/\sqrt2$ for $j=L,R$. Monitor the two q modes. Q projects onto their span. The dimer is dark to the endpoints before interventions. In this basis the two networks have different physical connections.

Launch one excitation at A. All times below are in inverse coupling units and total excitation is conserved. Both systems transfer to B at time π. The probabilities on $q_L,q_R$ are $3x(1-x)^2/2$ and $3x^2(1-x)/2$ with $x=\sin^2(t/2)$ by the three-spin version of the chain argument. The joint population peaks at 3/8 in both. Free energy spectra and energy measurement laws agree on corresponding states.

Even arbitrarily many operations on A, B and $q_L$ alone cannot distinguish the signs. Flipping the sign of $d_R$ intertwines the Hamiltonians, fixes those three accessible modes and fixes the initial preparation. Every operation restricted to those modes and external memory commutes with this transformation, assuming vacuum or invariant preparation on inaccessible modes. The same proof works on the right by flipping $d_L$. Apply the intertwiner to each branch of an adaptive instrument, including any global energy measurement implemented covariantly. Each branch has the same probability. Pooling separate runs on fresh systems with different single ports still gives a tie. A control that coherently addresses both locations, even through one wire, is a two-location intervention. Energy-resolved local interactions crossing the omitted mode fall outside the premise.

## Deletion changes the answer

Delete Q by projecting the Hamiltonian to P and keeping the rest fixed. In order $A,p_L,p_R,B$ the remaining chain weights are

$$
f=\sqrt{3/8},\qquad c=(1+\sigma)/2,\qquad f .
$$

For the minus sign the two halves separate exactly. For the plus sign the third moment from A to B is $f^2 c=3/8$, and the probability at π is .626077. This is an operational difference between a required channel and a bypass. In the bypass model the no-signal P premise of LAW-0426 fails. Occupation records alone cannot check that premise. An independent measurement of the joint transition norm would distinguish this particular pair too. Its square is $3/8+(1-\sigma)/2$. See the [eight-mode counterexample](occupation.md) for equality of the norm with differing occupations.

## Two local backactions suffice

Wait $a=\pi/3$, flip the phase of $q_L$ by π, wait $b=\pi/2$, flip $q_R$ by π and wait a again. Measure B. No interior outcome is selected. A local flip exchanges a bright component and its dark partner with a minus sign.

Immediately after the first flip the bright component is $z=(3\sqrt3,0,-3,i)^T/8$ and the dark left amplitude is $i3\sqrt3/8$. Write J for reversal of four coordinates. With $U$ the bright propagator, the bright contribution to the final amplitude is $z^T J U(b) z$. The transpose follows from symmetry of the propagator. Substituting the spin rotation gives $iC$ with $C=\sqrt2(71+12\sqrt3)/256$. The dark contribution is $i\sigma D$ with $D=27/64$. Thus

|Model|Perfect no-pulse transfer at π|Two-flip probability at 7π/6|
|---|---:|---:|
|Bypass|1|.8628888818|
|Cut|1|.0072536094|

More generally take $\langle d_R|h|d_L\rangle=e^{i\phi}$ and its conjugate in reverse. One-port equivalence persists by rephasing. The residual coupling is $(1+e^{i\phi})/2$. If p is the two-flip probability and $p_\pm=(C\pm D)^2$ then

$$
|c|^2=\frac{p-p_-}{p_+-p_-}.
$$

One measured intensity determines the squared remaining coupling within this family. The sign of the phase remains unidentified. This is a model-specific calibration. It can be challenged by direct deletion. The timings were chosen after an exploratory search, as [recorded](gate.md).

## Tolerances and decision rule

Assume each waiting error is bounded by .005, each pulse phase error by .01 radians, and the generator error in operator norm by .003 during the free intervals. An integrated error bound for finite pulses must fit within the pulse allocation. Duhamel's inequality on each free interval and telescoping unitary products bound amplitude error by

$$
1.5(.015)+.003(7\pi/6+.015)+.02 < .054 .
$$

Allow another .03 absolute probability error for preparation and detection together. The bypass probability is above .73548 and the cut probability below .04937. Rounding outward to .73 and .05, classify as bypass for at least 5 B detections in 14 independent runs. The two binomial error probabilities are at most .000428 and .000672. These are conditional design calculations. Real calibration costs are additional. A response inconsistent with both examples requires broadening the model. No finite count can rule out every arbitrarily weak bypass.
