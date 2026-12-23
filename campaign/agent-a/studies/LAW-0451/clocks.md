# Two clocks and a ruler from a circulation

Use the [action](model.md) in the circular subsector with uniform fixed strain. Set $A=2\pi\mu$, $B=S_0/2$. Eliminating the phase velocity by a Legendre transform at fixed $Q$ gives radial Routhian $-(AR+B/R)\sqrt{1-\dot R^2}$. Thus

$$
H^2=P_R^2+(AR+B/R)^2,\qquad R_*=\sqrt{B/A},\quad M=2\sqrt{AB}.
$$

## Exact finite-amplitude result

At conserved radial energy $H$, $U=R^2$ satisfies

$$
\ddot U+\frac{4A^2}{H^2}U=\frac{2(H^2-2AB)}{H^2},\qquad
\Omega_R=\frac{2A}{H},\qquad T_R=\frac{\pi H}{A}.
$$

A more energetic radial oscillation runs slower. Write $U=U_0+D\cos\Omega_R t$ with origin at the outer turning point. The turning radii obey $R_+R_-=B/A$, so $\langle1/U\rangle=1/\sqrt{U_0^2-D^2}=A/B$. Hamilton's phase equation at fixed instantaneous $R,P_R$ is $\dot\theta=(A+B/R^2)Qe^{-2\phi}/H$ for the uniform phase component. Consequently

$$
\boxed{\frac{1}{2\pi}\oint d\theta=Qe^{-2\phi}}
$$

per **radial** cycle, for every finite amplitude in this family. The integral follows a fixed angular marker and must be unwrapped through a cycle. One endpoint phase modulo $2\pi$ misses integer turns. At $\phi=0$ the two clocks return together for integer $Q$. Varying the bias makes the ratio continuous even when the winding stays fixed. There is no irreversible arrow. A time-reversed solution reverses the record sequence.

[Direct numerical integration](loop.py) uses the first-order Hamilton equations for $R,P_R,\theta$, checks $R^2$ at 801 points against its independent oscillator solution and integrates back to the start. All nine cases at $H/M=1.01,1.2,2$ pass absolute $10^{-7}$ checks. The phase turns remain 1, 1.3406401 and 3.6642083 within their respective triples. This is a calculation, not a clock measurement. [Log](loop.log)

## What an observer could read

* **Time.** An unwrapped phase record relative to a radial crossing supplies a count without reading the simulator time. Equal spacing in seconds still requires an energy standard, constant environment and a detector. In the exactly stationary lowest state there is no radial tick. The limit means a small perturbation around it.
* **Distance.** In the small-amplitude limit $\Omega_R R_*=1$. With units restored, $L_*=cT_R$ for a circle. A weak phase disturbance makes one trip around it in this same limiting period. A separate static estimate is $L_*=M/(2\mu)$ and a field-energy measurement gives the radius of gyration only with a shape model. The mean graph arclength and a straight separation are different. Holding length fixed and deforming a circle can change chord lengths without changing the static energy. At finite amplitude $T_R$ measures $H$, not the instantaneous circumference. Propagation speed, tension, shape, ports, launch and readout remain resources.
* **Identifiability.** Relabeling the worldsheet leaves the ratio unchanged. The embedding action already uses an ambient metric. A fixed-spacetime current-carrying string predicts the same record probabilities with the same controls. A clock-defined parameter plus a background ruler or a fixed time plus a pulse-defined ruler both remain possible. Neither origin is selected.

A phase rate is also a chemical potential. Measuring a gap between different $Q$ sectors requires a charge reference or a partner receiving the difference. For two identical loops the charge-conserving gap $M(Q+1)+M(Q-1)-2M(Q)$ is a second difference, with a different strain response. In the large-number limit its logarithmic slope tends to $-3\,\partial_\phi\ln M$ at fixed ratio of $Q,N$. Giving a single-loop first derivative the status of every atomic clock would be unjustified. A breathing clock keeps both labels fixed.

## Gravity gives a sign test

In an adiabatic bias hold the radial action $I$ fixed. Since $dI/dH=1/\Omega_R$, $I=H^2/(4A)-B$. Thus $H^2=4A(B+I)$. With constant tension the dimensionless identity $H\Omega_R=2A$ yields

$$
\partial_\phi\ln\Omega_R=-\partial_\phi\ln H .
$$

Write $a_I=\partial_\phi\ln H$. The center acceleration in a slowly varying exterior is $-a_I\nabla\phi$. A metric interpretation would require the clock rate to change as $+a_I\delta\phi$. It changes as $-a_I\delta\phi$. The ratio is −1 whenever the response is nonzero. If it vanishes there is no matched scalar acceleration to calibrate. These statements refer to the same species and action, with fixed ambient time used to compare transported frequencies.

This sign persists in one explicit radial quantization. Take the positive square root of $-\partial_R^2+(AR+B/R)^2$ on the half-line with the regular Friedrichs solution at zero. The ansatz $R^\lambda e^{-AR^2/2}$ times a polynomial in $AR^2$, $\lambda(\lambda-1)=B^2$ with the larger root, gives the Laguerre spectrum

$$
H_j^2=2AB+A(4j+2+\sqrt{1+4B^2}),\qquad
(H_j-H_i)(H_j+H_i)=4A(j-i).
$$

The logarithmic response of a radial transition is exactly the negative of the response of its equal-population mean energy. This calculation leaves out all nonradial fluctuations, the quantum stress of the phase and possible counterterms. It is a check of ordering sensitivity, not a quantization of the whole string.

For the unexcited classical sector a different conditional clock compares two values of $Q$ at fixed $N$. Put $D=4\pi\mu N^2e^{2\phi}$. Since $M'=2D/M-M$, a nondegenerate gap has slope $-1-2D/(M_1 M_2)$, below −1 at nonzero winding. The first-derivative clock has slope $-2-\partial_\phi\ln M$. Neither rescues the radial result. See [the scalar mechanism](gravity.md) and [measurement scope](data.md).
