# Can a pump reverse a conversion without changing its focusing?

[Original plan](protocol.md) · [Four-channel evaluator](pump.py) · [Results](pump.log) · [Independent three-channel challenge](delayplan.md)

I recovered the interrupted test from the plan and the three-channel reviewer's conventions and results. I implemented the full four-channel calculation separately. All numbers below are conditional on a classical plane pump, the Einstein metric and the stipulated matter action. There are no laboratory data here.

## Linearized equations

Write the metric as $-2e^{2\sigma}du\,dv+a^2(e^{2b}dx^2+e^{-2b}dy^2)$ with $A_x=A$. Use the Einstein action and canonical mass term for $\chi$, with scalar and Maxwell kinetic coefficients $e^{g_1\chi},e^{g_2\chi}$. In the background $\sigma=b=\chi=0$, $\phi_u=S$, $A_u=aV$. Both kinetic invariants vanish. The background equation $a''=-\kappa^2(S^2+V^2)a$, $\kappa=\sqrt{4\pi G}$, keeps $a=\cos(\sqrt2\kappa u)>0$ throughout the two slabs. At nonzero Fourier frequency in v the vv Einstein constraint sets $\delta a=0$ since the vv stress is quadratic. The conformal factor drops out of the kinetic terms and its perturbation multiplies zero background potential gradient. Other polarizations and transverse momentum are excluded by the preparation.

In variables $Y=(a\delta\phi,\delta A,a\delta b/\kappa,a\delta\chi)=(s,p,h,x)$ the quadratic Lagrangian, up to boundary terms, is

$$
Y_u\cdot Y_v-M^2 x^2/2+x(g_1 S s_v+g_2 V p_v)-2\kappa V h p_v .
$$

For example the Maxwell term before expansion is $e^{g_2\chi-2b} A_u A_v$, while the shear kinetic term is $a^2 b_u b_v/\kappa^2$. The u variation of the normalization contributes only v boundary terms. For $e^{-i\omega v}$ the first-order equations are

$$
s'=-g_1Sx/2,\quad p'=\kappa Vh-g_2 Vx/2,\quad h'=-\kappa Vp,\quad
x'=(g_1Ss+g_2Vp)/2-iM^2x/(2\omega).
$$

This anti-Hermitian generator $iH$ preserves norm at each positive null momentum. At high frequency the mass and first-order mixings do not change the common principal cone. Solving for x with its derivative neglected gives the light generator $i\omega zz^T/2$, $z=(.2S,.1V)$, besides shear mixing. This approximate contact model cannot track rapid massive phases at a sharp pump edge.

## What the observer needs

With no shear mixing, each effective slab at the carrier gives $I-2zz^T/(z^Tz)$. The ordered product has rows $(-.28,.96)$ and $(-.96,-.28)$ for plus then minus. For the full model changing both pump signs V conjugates the transfer by $D=\operatorname{diag}(1,-1,1,1)$. These two histories reverse the order. Every single-port probability and every output intensity from a diagonal input ensemble agree exactly. Changing the photon convention also changes the launch vector by D and leaves observations unchanged. A physically fixed equal in-phase light input reads the difference. Without a phase standard the proposed order measurement fails. Zero matter coupling also gives zero contrast.

|Mediator M|Carrier contrast|Packet contrast|Carrier light input delay sum|Carrier visible determinant slope|
|---|---:|---:|---:|---:|
|Contact with shear|.537587|.555599|1.999993|2.000001|
|3|.529992|.481245|3.318984|2.912456|
|10|.525872|.547306|5.019363|.853760|
|30|.537191|.554659|4.174381|2.839014|
|100|.537547|.555514|4.210171|2.689218|

M=30 passes the frozen .01 carrier tolerance around .5376 and .4 packet threshold. At this mass the normalized packet outputs in scalar, photon, tensor and heavy channels are (.222188, .776925, .00000984, .00087692) versus (.777062, .222267, .00000130, .00066982). Equal thermal light occupations give .499596 photon fraction for both. This assumes initially empty shear and heavy channels. Full equal occupation is invariant. The coherent vector also predicts mean fractions for a phase-locked classical field. A one-quantum interpretation additionally assumes passive linear quantization, single-excitation preparation and ideal detection. Independent simulated photon counts give 3158/4096 and 875/4096, with individual exact 99% intervals [.75365,.78771] and [.19735,.23057]. All 938 and 3221 other outputs count as no photon. These intervals measure only synthetic counting noise.

## Why the reduced delay fails

The delay of a constant slab is $\int_0^{40} e^{-iHu}(\partial_\omega H)e^{iHu}du$. Composition adds the second matrix conjugated by the first transfer. Only the heavy diagonal has derivative, $M^2/(2\omega^2)$, giving a positive semidefinite delay with full trace $80 M^2/(2\omega^2)$. The free massive mode alone has the same trace. For the effective model the derivative is $zz^T/2$ and the trace is 2. The table distinguishes the sum of the first two diagonals of the **full** delay from $\partial_\omega\arg\det U_{\rm light,light}$, which uses only the outgoing light block. The visible block loses norm. An outgoing amplitude of order $1/M^2$ with phase proportional to $M^2/\omega$ can retain a finite frequency derivative. Matching a carrier contrast does not validate either delay prediction.

In the [three-channel challenge](delay.log), a visible determinant slope can even become undefined. For its positive matter derivative B with zero gravitational row, each forward or backward propagation from the gravitational port can move an angle at most $\int\kappa |V| du$ out of that port, by differentiating its magnitude and bounding the photon amplitude by the complementary norm. With total angle $\Theta<\pi/2$ the survival amplitude has modulus at least $\cos\Theta$. Splitting the propagation at a B insertion bounds the absolute gravitational amplitude derivative by $\int\mathrm{tr}(B)\sin^2(\Theta/2)du$, since the two partial angles add to $\Theta$. The complementary minor identity $\det U_{ll}=\det U\, U_{hh}^*$ then gives the reviewer's relative slope bound. Complete conversion in a constant pure electromagnetic pump hits a focusing zero for initial parallel rays. The brightening example $\kappa V=1/[2(1-u)]$ ends at $u=1-e^{-\pi}$ with $a=\sqrt{1-u}[1-\log(1-u)/2]>0$ and complete conversion. No such one-hidden-port bound is assumed for the full four-channel model.

## Energy and convergence

The measured norm is proportional to light-front flux at fixed $\omega$. For a local inertial observer with time direction $(\partial_u+\partial_v)/\sqrt2$ just after the pulse, the free on-axis phase energies are $\hbar\omega/\sqrt2$ for light and $\hbar(\omega+M^2/(2\omega))/\sqrt2$ for the massive output. This uses a geometric optics energy assignment for the tensor mode. Averaging each frequency's excess energy **fraction** over packet number weights gives .03959 and .03024 at M=30. The pump can supply the difference. These fractions are not a ratio of total integrated energies. The model neglects pump depletion and detector recoil. The sharp edges supply arbitrarily high frequencies. As an exploratory control at the carrier with gravity switched off in both models, replace each square envelope by $\sqrt2\sin(\pi u/40)$ in local slab coordinates. It preserves the integrated effective generator. The plus-first extra energy fraction at M=30 falls from .03176 to .000000148 while contrast stays .537601. The initial ODE comparison failed its $10^{-7}$ map tolerance at M=30 by reaching $3.0\times10^{-7}$. Refining relative tolerance from $2\times10^{-8}$ to $2\times10^{-9}$ against $2\times10^{-10}$ gives $2.8\times10^{-8}$.

Carrier eigendecomposition and a block exponential agree in amplitude to $5\times10^{-11}$ here, with unitarity residuals below $10^{-13}$. Composite 10- and 16-node Gauss rules in $\pi/\omega$ resolve the rapid massive phase with at most eight radians of free two-slab phase per panel. Computed packet differences are below $10^{-8}$, a numerical refinement check. The log labels the algebraic contact model M=0 merely as a code sentinel. No massless mediator interpretation applies. Energies, dimensions, phase conventions, orientation, coupling signs, packet bandwidth and aligned pump clocks are supplied. The result compares two prescribed matter theories on an imposed spacetime.
