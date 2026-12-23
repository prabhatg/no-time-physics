# Can a record carry away energy and generate attraction?

## A local model

Take a positive potential $u$ (acceleration $+\nabla u$), a vector memory $q$ with units of acceleration, and a mass density $\rho$. Use smooth finite sources, a supplied three-dimensional Euclidean background and CMB rest time. Impose isolated boundary conditions and remove the constant potential mode. This is a preferred-frame weak-field theory. In particular the laboratory is moving. Let $p=\nabla u$. Add to the matter energy

$$
\int d^3x\left[\frac{2\dot u^2/c^2+|p|^2+|p-q|^2+\tau^2|\dot q|^2/2}{8\pi G}-\rho u\right].
$$

Attach to each point a semi-infinite transmission line $Q(s,t)$, $s\ge0$ in seconds, $Q(0,t)=q(t)$. Add $\tau\int ds\,d^3x (|Q_t|^2+|Q_s|^2)/(8\pi G)$. The record is an outgoing wave. Its displacement depends on the source history. The independent incoming state and denial of access to outgoing modes define the arrow. A finite reflecting line would return information.

Variation of kinetic minus potential energy gives

$$
2\ddot u/c^2-\nabla\cdot(2p-q)=4\pi G\rho,\qquad
\tau^2\ddot q/2+q-p=\tau Q_s(0)=-\tau\dot q+2\tau\dot Q_{\rm in}.
$$

The last equality uses $Q=Q_{\rm out}(t-s)+Q_{\rm in}(t+s)$. The field flux is $-\dot u(2p-q)/(4\pi G)$. The bulk energy excluding $-\rho u$ changes, after boundary flux, at rate $\rho\dot u+\tau\dot q\cdot Q_s(0)/(4\pi G)$. The line takes exactly the opposite of the latter power. With $\dot\rho=-\nabla\cdot j_m$, mechanical work $j_m\cdot p$ and the derivative of $-\rho u$ leave just a divergence. A prescribed test source needs actuator work. In the absence of incoming waves the power exported per volume is $\tau|\dot q|^2/(4\pi G)$. Incoming thermal waves can return energy. Retain the flux at infinity or integrate over the full line. Translation symmetry transfers momentum to field and line modes as well. No generally covariant stress tensor has been established. The continuum bath needs regularization for an absolute vacuum or thermal energy density. Interpret the balance for disturbances or a regulated system.

Static relaxation sets $q=p$. Gauss's law then gives $-\Delta u=4\pi G\rho$, with $u=GM/r$ outside a sphere. Eliminating the fields leaves $-\int\rho u/2$, hence $-GMm/r$ for a separated pair. This derives the pair interaction given local gradient elasticity, linear universal coupling, dimension and normalization. **The origin test fails.** Freezing q at zero still gives half the attraction. Disconnecting the dissipative lines while retaining q gives the same static extremum. Relaxation selects a steady solution and makes records. The existence of the static force does not require an irreversible write.

## One response feeds all probes

For $e^{-i\omega t}$ put $x=\omega\tau,\ y=ck\tau,\ D=1-ix-x^2/2$ and $\chi_N=4\pi G/k^2$. The deterministic susceptibility $u=\chi\rho$ obeys

$$
h=\frac{D}{2D-1}=\frac12+\frac{1}{2(1-ix)^2},\qquad
H=\frac{\chi}{\chi_N}=\frac{h}{1-2(x/y)^2 h}.
$$

The front speed is c from the principal wave part, with local oscillators and independent lines. The long-wave scalar phase speed tends to $c/\sqrt 2$. Identifying it with the observed tensor waves would fail. The near-zone approximation $H\simeq h$ is used only at $|\omega|\ll ck$. It cannot transport a message instantaneously. Positive energy for fixed sources and outgoing boundary conditions exclude growing homogeneous modes for nonzero k. Explicitly

$$
\operatorname{Im}H=\frac{x}{(1+x^2)^2|1-2(x/y)^2h|^2}.
$$

At fixed k the full retarded H tends to zero at high frequency. Its dispersion sum $(2/\pi)\int_0^\infty \operatorname{Im}H\,dx/x=1$ recovers the static strength. The reduced h tends to 1/2, so its dissipative integral recovers only the other half. [Time-domain drive and independent integral](mechanism.py) give energy residuals below $2\times10^{-14}$ in normalized units at three wave numbers [in this run](mechanism.log). These checks address the equations, without deriving the postulates.

Quantize the linear reservoir in thermal equilibrium. In the two-sided angular frequency convention with inverse measure $d\omega/(2\pi)$ the symmetrized spectrum is $\hbar\coth(\hbar\omega/2k_BT)\operatorname{Im}\chi$. At fixed nonzero k the DC value is $2k_BT\tau\chi_N$. For a static density difference define $U=\int |\Delta\tilde\rho|^2\chi_N\,d^3k/(2\pi)^3=2E_G$. Long-time dephasing is $k_BT\tau U/\hbar^2$. Require the [0437](../LAW-0437/derivation.md) **total** rate $fE_G/\hbar$, $f=(r+r^{-1})/2$, $r=3\ln3/\pi$. This extra matching hypothesis gives

$$
\tau=\frac{f\hbar}{2k_BT}=1.4028633\ {\rm ps},\qquad (2\pi\tau)^{-1}=113.450\ {\rm GHz}.
$$

This is a characteristic frequency of the chosen loss curve. It is neither a hard cutoff nor a smearing length. The bath temperature is identified with the CMB by hypothesis, with no claim that the microwave photons constitute the bath. The CMB uncertainties alone give about 0.022% in lag. The trit rule fixes neither temperature nor pole weights. A moving superposition samples shifted frequencies. The equilibrium quantum medium can mediate coherent phases. It does not implement the positive classical measurement and feedback instrument of 0437.

## How much information does the environment actually acquire?

Exploratory consequence. Prepare the medium in a Gibbs state with no accessible purification. Prescribe two source histories in the medium frame, differing by a static smooth profile switched on for time L then off. Compare outgoing states after the cycle. In a regulated normal mode of frequency $\nu$, let $\delta\alpha$ be their displacement difference and $b=\hbar\nu/(2k_BT)$. For thermal oscillators the negative log visibility is $\sum |\delta\alpha|^2\coth(b)/2$ and the negative log **squared** fidelity is $\sum |\delta\alpha|^2\tanh(b)$. These follow respectively from the thermal displacement characteristic function and the equal-covariance Gaussian fidelity. Their per-mode ratio after dividing the second by twice the first is $\tanh^2 b$. Heating a mode enhances decoherence while obscuring its displacement.

For the whole medium $-\ln F\le E_\Delta/(2k_BT)$ since $\tanh b\le b$, where $E_\Delta=\sum\hbar\nu|\delta\alpha|^2$ is the work for the **difference drive**. It is not necessarily the heat of either branch. A square pulse has Fourier modulus squared $2(1-\cos\omega L)/\omega^2$. Thus

$$
E_\Delta=\int\frac{d^3k}{(2\pi)^3}|\Delta\tilde\rho|^2
\frac{2}{\pi}\int_0^\infty(1-\cos\omega L)\frac{\operatorname{Im}\chi}{\omega}\,d\omega
\le 2U .
$$

The bound uses positivity and the full dispersion sum. By fidelity monotonicity, reading only the outgoing waves cannot improve on reading the whole medium. Equal-prior single-shot success satisfies $P_{\rm guess}\le(1+\sqrt{1-\exp[-U/(k_BT)]})/2$ **uniformly in hold time**. This result needs linear thermal displacement, a prescribed pulse, fixed rest frame, no readout of the incoming purification and no hidden active amplifier. Moving sources can keep doing work.

For two Gaussian profiles of mass $10^{-14}$ kg, each with one-axis SD 1 μm and separation 2 μm, $E_G=Gm^2[1/(\sqrt\pi\sigma)-\mathrm{erf}(d/2\sigma)/d]$. The asymptotic visibility exponent grows at 9.05 per second, yet success is at most 0.50000356. A thermally dephased source can leave a nearly unreadable record even after many dephasing times. This directly limits the interpretation of gravity as accumulating reliable classical information. No lab has measured this example here.
