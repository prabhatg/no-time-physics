# Release of trapped energy and a distance reading

## Energy, exchange and recoil

[0449](../LAW-0449/energy.md) required a sink for the change of swap energy. Here the free bond term has the opposite sign, $g(I-X)$. Define $V$ as the complete bond term minus this bare term. With no applied controls,

$$
\Delta\langle H_f+JL+V\rangle=g\,\Delta\langle X\rangle .
$$

This is an exact energy account including interaction. The antisymmetric state is now upper. The reverse process must absorb energy. An externally imposed pulse, switch or momentum clamp adds its own work.

Consider a bright excitation at rest in the vacuum at weak coupling. The off-diagonal $gpY$ vertex connects it to a dark excitation with recoil $-k$ and an emitted quantum $k$ of frequency $\omega=\sqrt D$. In $N$ cells the squared bare matrix element is $\epsilon g^2\omega/(2N)$. At leading order, energy conservation at the [lock](model.md) gives

$$
1=u+u^2/2,\qquad u=\sqrt3-1,\qquad
E_{\rm wave}/K=0.7320508,\quad E_{\rm recoil}/K=2-\sqrt3.
$$

This uses the actual lattice dispersion for both final states. In an infinite medium the rest shell has nonzero phase space. The leading weak-coupling Golden Rule in units $K/\hbar$ is

$$
\Gamma_*=\frac{\epsilon g^2 u^3}{2\pi(1+2Ju)} A(u),\qquad
A(u)=\left\langle\prod_{i=1}^3(1-u^2 n_i^2/4)^{-1/2}\right\rangle_{S^2}.
$$

Set $s_i=2\sin(k_i/2)=u n_i$ to get the displayed Jacobian. The derivative of the final energy supplies the denominator. For $0<u<2$ the shell lies inside the transformed cube. Convexity of $-\log(1-z)$ puts $A$ between $(1-u^2/12)^{-3/2}$ and $(1-u^2/4)^{-1/2}$. With Newton normalization,

$$
\boxed{\Gamma_{\rm SI}=0.121443902\,Gm_I^3c/\hbar^2}.
$$

This is a prediction conditional on the unit phase vertex and the matched mass. [Code](bond.py) checks the angular integral against 18 orders of a Dirichlet moment expansion and checks selected cross terms at twice the angular resolution. [Results](bond.log) give $A=1.072365081$. Setting the one allowed mass separately to an electron or proton gives lifetimes $1.92\times10^{17}$ or $3.10\times10^7$ years. These are distinct scale choices. No disappearance claim follows. The dark product retains excitation number and inertia, and no electric charge assignment or detector map has been derived.

At infinite volume the coordinate vertex creates a second qualification. Static dressing of one fixed bright source has occupation $\epsilon\Delta^2/(2N\omega^3)$ per soft mode. The energy sum is infrared finite but the number diverges logarithmically. The bare-vacuum overlap vanishes in the static infinite-volume limit. The rate above is a leading hard transition estimate with finite resolution. Neither an exact isolated particle pole nor a fully dressed exclusive decay has been proved.

## Why the calibration is incomplete

Replace $p_i$ in the port rotation by $[(I-\alpha L)p]_i$. This is a positive bond Hamiltonian for every real $\alpha$. It matches the eigenvalues of **all frozen classical port matrices**, every static coordinate force at this order, and the full response to uniform applied momentum. The rest decay rate is multiplied by $(1-\alpha u^2)^2$. At $\alpha=1/12$ the filter is a positive average with half on the site and one twelfth on each neighbor, and the rate ratio is .91267796. The signed stencil at $\alpha=1/u^2$ cancels the leading emission shell, but does not address higher orders, free fall or zero-mode drift. Thus the long-range static force does not by itself force the predicted decay.

For a nondegenerate two-port matrix whose eigenvalues do not depend on a controlled phase parameter $s$, differentiating the upper eigenvalue twice gives

$$
|\langle d|h'(0)|b\rangle|^2= -\Delta\langle b|h''(0)|b\rangle/2 .
$$

The right side is the sudden curvature in the original bright state. An adiabatic measurement of the eigenvalue gives zero. Compare the curvature and resonant transition at the **same spatial harmonic** to test the vertex. A sign reversal of $Y$ survives a squared-rate test and needs a phase-sensitive interference measurement.

## A ruler from collective emission

Hold two identical bonds fixed on distinct supports. Prepare their one-bright-excitation symmetric and antisymmetric superpositions. This is a separate geometry with the support taking momentum and negligible recoil energy. The emitted frequency is now $\Delta=1$. Add the two emission amplitudes before squaring. In leading order, at equal on-site rates and with no other loss,

$$
\frac{\Gamma_+-\Gamma_-}{\Gamma_++\Gamma_-}
=\frac{\langle w(n)\cos(k(n)\cdot R)\rangle}{\langle w(n)\rangle},
\qquad k_i=2\arcsin(n_i/2),\quad w=\prod_i(1-n_i^2/4)^{-1/2}.
$$

For a nearest neighbor the ratio is **exactly $5/6$** by cubic symmetry since $\sum_i(1-\cos k_i)=1/2$ on this shell. At an arbitrary pinned frequency below 2 the same ratio is $1-\omega^2/6$. Any common isotropic-in-$D$ filter cancels. At large separations retardation and linewidth must be controlled before using the Markov rates. In a finite closed resonator, compare short-time coupling strengths into a resolved shell instead of irreversible rates.

Compare this reading to the old static Green function range $R_{\rm stat}=1/(4\pi L^{-1}_{0R})$ and the low-frequency delay of [0440](../LAW-0440/README.md). The code integrates the lattice heat kernel $\int_0^\infty\prod_i e^{-2t} I_{R_i}(2t)\,dt$ and checks the exact nearest-neighbor difference. That static/delay comparison is a repeat. The new test links it to the finite-frequency emission contrast.

|Offset in graph links|Static range|Collective contrast|Continuum sinc|
|---|---:|---:|---:|
|(1,0,0)|.92463|.83333|.84147|
|(5,0,0)|4.94237|−.15499|−.19178|
|(3,4,0)|5.00521|−.18036|−.19178|
|(7,0,0)|6.96195|.10603|.09386|
|(4,4,4)|6.95251|.10504|.08678|

Two equal Euclidean lengths give distinct readings, and one oscillatory reading need not specify a unique distance. The count of flips can label an interval while this normalized rate ratio can be read without an absolute time standard. Both require a shared calibration. The graph, mode preparation, phase conventions, and dimensional scales remain supplied. An ordinary background with the same Hamiltonian has identical predictions.

## Clock coherence with its field

As a control, pin one excitation and retain only the diagonal force. Start in the bare vacuum, remove the mean mode and apply ideal external pulses. The two histories displace each oscillator differently. The half squared displacement difference gives $|\rho_{bd}(T)/\rho_{bd}(0)|=e^{-\chi}$ with

$$
\chi_R=\frac{\epsilon\Delta^2}{2N}\sum_{k\ne0}\frac{1-\cos\omega T}{\omega^3},\quad
\chi_H=4\chi_R(T/2)-\chi_R(T),\quad
E_f=\frac{\epsilon\Delta^2}{N}\sum_{k\ne0}\frac{1-\cos\omega T}{\omega^2}.
$$

$E_f$ is the bright branch's free field energy in a Ramsey dwell. It is balanced by negative interaction energy while coupled. Switching off the force costs work. A frequency-resolved measurement satisfies $dE_f=2\omega\,d\chi_R$ in these units. The [replay](bond.log) evaluates both echo formulas on $16^3$ cells. At $T=5$ it finds $\chi_H/\epsilon=.21790$ and $\chi_R/\epsilon=.09697$. The reversal can increase decoherence. In the large-box continuum window $1\ll T\ll1/k_{\min}$ the leading logarithms are $(C/\pi)\log T$ and three times this for the echo. This is vacuum dressing, distinct from independent Poisson phase noise. Thermal occupations, nonideal controls, the off-diagonal vertex and recoil are outside the pinned diagonal calculation.
