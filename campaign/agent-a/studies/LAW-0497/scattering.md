# Can a delay and an effective mass come from the same exchange?

## A conditional one-port collision

A mobile carrier enters and leaves a resonator. Oppositely propagating internal amplitudes have uncoupled energies ±vp in a transverse momentum sector p. A local exchange g between them gives
$H_d=vp\sigma_z+g\sigma_x$ with eigenvalues $\pm D(p)=\pm\sqrt{g^2+v^2p^2}$. Energies are offsets from a supplied carrier. A perturbation near p=0 then sees an effective inertial mass $m=g/v^2$. This mechanism generates curvature from two linear modes. It assumes their speed and the coupling. Under a weak force within the band $\dot p=F$ gives acceleration $E''F$. A moving wave packet near the upper minimum and its lower-band counterpart have opposite signed curvature. The hole mass is quoted positive.

Let the two components couple equally to corresponding channels of a flat continuum. In the eigenbasis the retarded elastic amplitudes are

$$
S_\pm(E,p)=\frac{E\mp D-i\gamma}{E\mp D+i\gamma},\qquad
W=\frac{S_+}{S_-}=\frac{A-iB}{A+iB},\quad A=E^2+\gamma^2-D^2,\quad B=2\gamma D .
$$

The pole energy half-width is γ. For instance, a resonator amplitude solves $\hbar\dot a_\pm=-(\gamma\pm iD)a_\pm+\sqrt{2\hbar\gamma}\,f_{\rm in}$, with $f_{\rm out}=f_{\rm in}-\sqrt{2\gamma/\hbar}\,a_\pm$. No opening or closing pulse sets the dwell. The incident wave packet supplies the start. After escape the internal excitation is absent. The outgoing carrier can still distinguish paths. For a coherent superposition of the two conditional channels one must recombine their internal labels. Preparing a fixed spin across p generally fails to prepare the p-dependent eigenvectors. The calculation assumes resolved momenta or a calibrated encoder and inverse encoder.

At E=p=0 both phase derivatives give the same port delay $T=2\hbar\gamma/(g^2+\gamma^2)$. At fixed g this is largest at $\gamma=g$, when $T=\hbar/g$, the relative phase χ is π and $m v^2 T=\hbar$. This equality follows by **choosing** the maximizing width. Neither energy conservation nor autonomy enforces it. At general width,

$$
\left.\partial_p^2\chi\right|_0=-\frac{2T}{\hbar m}.
$$

This proposed transfer uses independent mixing and port measurements. Near the matched center $\chi=\pi+(E^2-v^2p^2)/g^2+O((|E|+|vp|)^4/g^4)$. A centered Gaussian spectral intensity with variance $\sigma^2$ at p=0 has $1-|C|^2\simeq2(\sigma/g)^4$. A train of n fresh pulses and n coherent returns of the same spectral mode need not agree.

For a fixed conditional response $C={\rm Tr}(\rho W)$ sees only the joint energy and momentum distribution. An incoherent mixture of energy bins and a coherent packet with the same weights have identical C, although arrival-time detectors can distinguish them. Full unconditioned recovery of a pure actuator requires unit overlap also with its **input**, modulo known free transport. A phase common to both branches can disperse the actuator and keep V=1. No path record, return to the initial state, and erasure of the tick are three distinct demands. [The independent audit](phase-audit.md) constructs discrete correlations $E=\pm vp$ giving W=−1 with nonzero marginal bandwidth. With the same marginals but independent draws, one example has V=.48249. It also constructs multipole rivals matching the low-order readings with far less leakage. A compact pulse and finitely many rational poles approaching identity at high energy cannot give an exact nontrivial constant relative phase on an open interval.

## A local exception with a finite propagation band

Use a semi-infinite nearest-neighbor lead with real hopping J, $E=2J\cos k$ for $0<k<\pi$. Terminal energy is ±D, and the terminal bond is $\sqrt{aJ}$, where a here is an energy. Put an incoming wave $e^{ik(n-1)}$ and a reflected wave $r_\pm e^{-ik(n-1)}$ on sites $n\ge1$. At the terminal $u_0$ satisfies $(E\mp D)u_0=\sqrt{aJ}(1+r_\pm)$. At site 1 substitute this into $E(1+r_\pm)=J(e^{ik}+r_\pm e^{-ik})+\sqrt{aJ}u_0$. The relative scattering has the previous form, now with

$$
A=a^2-D^2+4J(J-a)\cos^2 k,\qquad B=2aD\sin k .
$$

For a centered π setting (a=g, p=0), exact π throughout an open band requires **a=J=g**. Referred to site zero, the two amplitudes are then $+e^{-ik}$ and $-e^{-ik}$. Every incident spectral shape in the propagating band has perfect relative visibility. The lead self-energy is energy dependent. This is outside the flat-bath rational model. The same sign can be understood by folding a uniform line about a bond into even and odd sectors. A freely traveling excitation passes the bond. Expressing that transfer in parity variables produces opposite reflection signs. There is no independent new force in this reformulation.

**A failure of the shared-clock identification.** At the matched point the port delay referred to site zero is $T_{\rm port}=\hbar/(2J\sin k)$. Varying D at fixed lead instead gives the contact time $T_{\rm contact}=-\hbar\,\partial_D\chi/2=\hbar/(J\sin k)$. The mass relation uses the latter. At band center $m v^2T_{\rm port}/\hbar=1/2$, despite exact π erasure. Even a perfect fringe cannot select the clock. A shift of the reference plane adds a propagation phase. Independent measurements of the contact perturbation and the arrival at a marked receiver are essential. No claim is made near a vanishing group velocity.

[Boundary solver](band.py) · [results](band.log). The direct terminal equations and the reduced response agree in 1,980 cases. Both derivatives check at five energies. For uniform incident weight over $|E|\le J$ and $a=g=.8J$, V=.99457, ten independent uses give .94698, ten coherent uses of the same spectral sample give .56599. A matched lead gives one in all three. These are stationary scattering predictions with an infinite lead and carriers prepared on the continuum. A finite chain alone cannot provide arbitrary asymptotic scattering states. The [finite controller](model.md) instead pays for a receiver.

Stationarity means energy conserved during the complete collision, with the controller's supports included. The model conserves transverse quasimomentum for a translation-invariant interface. A discrete lead or rigid mirror does not conserve the carrier's longitudinal momentum alone. In physical reflection a support accepts the opposite impulse. If a movable support ends at different displacements or radiates differently, the resulting overlap has to be included. An isolated free apparatus with all support and launch degrees of freedom recovered has not been constructed.
