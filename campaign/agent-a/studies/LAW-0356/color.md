# Can the color field supply both support readings?

[Design](colorplan.md) · [Code](color.py) · [Results](color.log)

**Result.** At fixed return angle the matrix forces balance in every group direction, yet the shape derivative of the action and its variation with the source require **opposite signs** of the same unknown coupling slope. A simple confining string adds a static shape signal and no mixed signal at fixed representation. These are tests of two specified support laws. Neither result is a general statement about QCD.

## A compact return source

Clamp the shape at x=0 and the source at $\theta=\pi/2$. The shape is a volume-preserving stretch, with time multiplied by $e^{3x}$ and space by $e^{-x}$. Compare dimensionless equilibrium costs. Supply the Poisson two-event weight $q=1/(2e)$, conditional gate $p(0)=.8250421496$ and $p'(0)=-29/21$ from [0355](../LAW-0355/variation.md). These data describe the particle gate, not the probability of color confinement. Introduce the loop holonomy V and the return D in the same base frame,
$$
S=q p(x)\log\det[(47{\bf1}-V-V^\dagger)/45]
 +B(x)[3-\mathrm{Re\,tr}(V D^\dagger)] .
$$
Both transform by common conjugation at the base. The rotor interaction is minimized when V=D. The matter term alone prefers V=1. Set $D=\mathrm{diag}(e^{i\theta},e^{-i\theta},1)$ and try V of the same form with angle a. Set $B(0)=1$, $B'(0)=\lambda$. The phase condition becomes
$$
qp\,\Gamma'(a)+\sin(a-\theta)=0,\qquad
\Gamma(a)=\log[(47-2\cos a)/45].
$$
In the matrix test vary V on the left by $\exp(i\epsilon H)$ for Hermitian traceless H. Up to traceless projection the two gradients at x=0 are
$$
-iqp(V-V^\dagger)(47{\bf1}-V-V^\dagger)^{-1},\qquad
(V D^\dagger-D V^\dagger)/(2i).
$$
They cancel on the diagonal solution $a=1.564336853$ and under arbitrary common conjugations. The full eight-direction numerical Hessian has eigenvalues in [1.99949,2.00883] to shown precision for $\mathrm{tr}(H_i H_j)=2\delta_{ij}$. This establishes a numerical local stability check. The cyclic matter gradients on adjacent links balance after transporting the incoming gradient by its link. Omitting transport gives a maximum-component residual at least .00704 in each of 12 frame trials. This is a classical compact-loop source check. A material return, charged endpoints, quantum state, propagation and a separate electric Hamiltonian for the 3+1-dimensional field remain unspecified.

## A sign obstruction with two readings

Read the current $J=\partial_\theta S_{\min}=2qp\Gamma'(a)=.01291886$ on this local branch. Hold x fixed when differentiating the minimizing angle. Write $b=\cos(a-\theta)>0$. Then
$$
a_\theta=\frac{b}{b+qp\Gamma''(a)}=1.000233273 .
$$
The sign follows without resolving the small numerical difference from one. At this phase $\cos a=qp\Gamma'(a)<.009$, so $\Gamma''=(94\cos a-4)/(47-2\cos a)^2<0$ and the stable branch has $a_\theta>1$. At θ=0 the aligned reference has zero shape derivative. At the specified phase the shape derivative relative to that reference and the normalized mixed derivative are
$$
h=2qp'\Gamma(a)+2\lambda(1-b),\qquad
\frac{\partial_\theta h}{3J}
=\frac{(p'/p)a_\theta+\lambda(1-a_\theta)}3 .
$$
The first charge calibration is identical for every λ. Static cancellation requires $\lambda>0$ whereas mixed cancellation requires $\lambda<0$. This obstruction applies to any differentiable B with the stipulated value at zero, provided it has no extra θ dependence. Tuning the slope would cost one real parameter.

|Slope λ|Return contribution to h|Total h|Mixed derivative divided by 3J|
|---:|---:|---:|---:|
|0|0|−.02195182|−.55806220|
|−1|−.00004172|−.02199355|−.55798445|
|2|+.00008345|−.02186837|−.55821772|

The formal slopes needed individually are +526.11 and −7176.93. This last comparison followed the design. A shape-independent adjustment to the **energy zero** has no effect. An independently strained spring, an additional mode, or a representation that changes with the return angle may change the result. Relaxing x and retesting the spring would address a distinct observable.

## Genuine linear potential as a separate control

A compact cosine is not evidence of a confining string. For an exactly specified electric example, take an open one-dimensional gauge chain in the vacuum with no matter except two static conjugate charges. Supply the Hamiltonian $H_E=(g^2/2)\sum_l d_l C_2(l)$ with segment lengths $d_l$. Gauss matching at degree-two vertices transports the representation between the charges with trivial exterior flux. The fundamental Casimir is 4/3 in the convention $\mathrm{tr}(T_a T_b)=\delta_{ab}/2$, by summing the eight generator traces and dividing by three. A flux segment of length R therefore costs $E=\sigma R$ with $\sigma=2g^2/3$. Its force is attractive, $-\partial_R E=-\sigma$. Creating that segment for Euclidean time T, then annihilating it, contributes $\exp(-\sigma RT)$ after source factors are removed. This calculation assumes no screening, no string breaking and no fluctuating endpoints.

The energy derivative at fixed proper time is $-E$ under spatial contraction. The **action** derivative for the volume-preserving spacetime stretch is $+2\sigma RT$, since the time interval grows too. These signs explain the slopes −1 and +2 used as dimensional controls, without identifying the two interaction laws. An additive area cost relative to an empty reference could balance the static action at $\sigma RT=.01097591$ in the chosen units. At fixed representation and tension it has zero θ derivative and leaves the mixed deficit −.55806220. If the identical string is present in the reference, the entire additive term cancels in that difference. No force scale or length was reconstructed from the order. A metric with the same records remains possible. A useful further test would hold the endpoint tension fixed independently while measuring the phase dependence of the flux-sector populations and the support work.
