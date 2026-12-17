# Direct links in a constrained transverse experiment

[Prior comparator](../../LAW-0186/retarded/README.md) · [Pulse scores](local.log) · [Spectral scores](spectral.log) · [Cone counts](cone.log)

## Scope

Consider the flat diamond of duration 2. In the homogeneous extension let ρ be the Poisson density, λ=πρ/24=N/16 and a=√λ/π^(3/2). The **expected** massless direct-link response for marked events is

$$
G(t,\mathbf x)=a\,\theta(t)\theta(\sigma)\exp(-\lambda\sigma^2),
\qquad \sigma=t^2-|\mathbf x|^2.
$$

The exponential is the void probability for their open interval. The same formula holds inside the diamond by causal convexity. Summing a two-point test over distinct Poisson pairs with weights 1/ρ² has this expectation integrated over both marks, by shifting the Poisson count by two. No contact term is included.

The candidate under test is retarded vector potential A=G*J on divergence-free spatial currents with charge density zero. For a real spatial test j=curl(f ẑ), let J(t,x)=u(t)j(x). The receiver is its reciprocal port F=∫j·A=∫f B_z. Integration by parts gives the second expression. In momentum space k·j=0 exactly, so the longitudinal choice of propagator drops out. The work delivered to the field is ∫u Ḟ dt, using the sign that gives positive field energy for Maxwell evolution from rest. Passivity requires nonnegative work for any such pulse. These tests impose a conserved continuum source before the response calculation. They do not construct a derivative or Gauss operator on an individual random order. In particular the work is that of the proposed *mean response*, evaluated by integrating by parts against the applied current. The conclusions do not assign an energy to each Poisson history.

## Sharp finite-region test

Let f be the normalized unit profile of [the positive control](ports.md), f_b(x)=b^(−3/2) f(x/b), b=1/4. Put h(r)=∫f(x)f(x+r)d³x. The angular average of the spatial autocorrelation of j is b^(−2)S(r/b), where

$$
S(v)=-\tfrac23[h''(v)+2h'(v)/v],\qquad S(0)=9.
$$

Indeed the curl pair contracts to −Δ+∂²_z, and each diagonal Hessian entry averages to one third of its trace. With this normalized input and reciprocal readout the scalar impulse is

$$
P(t)=\frac{4\pi a}{b^2}\int_0^t r^2 S(r/b)e^{-\lambda(t^2-r^2)^2}\,dr
=\frac{12\pi a}{b^2}t^3+O(t^5)\quad(t\downarrow0).
$$

Thus P′(0+)=0. The canonically normalized transverse Maxwell impulse has slope 9/b². Any positive oscillator representation with kernel sin(ωt)/ω also fails here. Integrate to t and divide by t². The integrand (1−cos(ωt))/(ωt)² is nonnegative and tends to 1/2. Fatou's inequality and the vanishing left side force zero total spectral weight. The time argument only needs a right neighborhood of zero.

For a direct work test use two rectangular pulses of opposite sign, each of area magnitude one and half-width η=1/1024, centered at t=1 and t=1+32η. All source and receiver supports fit strictly inside the diamond. The receiver velocity is the convolution with P′. Each self term integrates half of a symmetric kernel and the later pulse sees the earlier one with a negative sign. The two self terms combined therefore average P′ at absolute differences up to 2η. The cross term subtracts an average at differences between 30η and 34η.

On this whole range r/b≤1/7. [Exact polynomial arithmetic](local.py) bounds S between 7 and 9 there. It expands (1+x)^n S(x/(7(1+x))) and compares coefficients with those of (1+x)^n for the degree n of S. This is valid for all nonnegative x including the endpoint by continuity. Differentiating the integral and using ∫₀ᵗr²(t²−r²)dr=2t⁵/15 gives

$$
7-\frac{8\cdot9}{15}\lambda t^4
\le \frac{b^2 P'(t)}{4\pi a t^2}\le 9.
$$

At all five N the lower bound exceeds 6. Hence the net work is at most (4πa/b²)η²[9·2²−6·30²], strictly negative. [Numerics](local.log) integrate the triangular difference distribution with 20 Gauss nodes on each half. At N=2048 the two self terms total .00233735 and the cross magnitude is 3.39478387. This strict violation persists for sufficiently close smooth approximations of the pulses by continuity of P′ on the compact integration region. For an arbitrarily larger density one can shorten the pulse times together. The growth in the five listed magnitudes should not be extrapolated at fixed pulse width.

## Homogeneous mass representation

For comparison use units in which Maxwell has unit residue. For s=m²≥0 the free massive Green function is

$$
G_s=\theta(t)\left[\frac{\delta(\sigma)}{2\pi}
-\theta(\sigma)\frac{mJ_1(m\tau)}{4\pi\tau}\right],
\qquad \tau=\sqrt{\sigma}\quad(\sigma>0).
$$

The interior solves the radial equation u″+3u′/τ+s u=0 by the Bessel equation, with u(0)=−s/(8π). Acting with the wave operator on the step contributes 4u(0)δ(σ), canceling the mass term on the cone. The massless term has spatial transform sin(kt)/k, fixing the impulse. This also verifies the normalization directly.

Write A(τ)=a exp(−λτ⁴). Radial Fourier inversion in four Euclidean variables, equivalently the order-one Hankel transform of τA, gives

$$
G=G_0+\int_0^\infty \mu(s)G_s\,ds,\qquad
\mu(m^2)=-\frac{2\pi}{m}\int_0^\infty \tau^2 A(\tau)J_1(m\tau)\,d\tau .
$$

In detail, the four-dimensional Euclidean transform of A is −2πμ(m²). The area 2π² of the unit three-sphere gives the usual 4π² J₁(z)/z angular factor. Inverting reproduces the interior term. To check the cone, differentiate the two-dimensional Gaussian transform in frequency, or integrate J₁=−J₀′ by parts, to obtain for b>0

$$
L(b)=\int_0^\infty \mu(s)e^{-bs}ds
=-4\pi\int_0^\infty \tau A(\tau)(1-e^{-\tau^2/(4b)})d\tau
=\operatorname{erfcx}(1/(8b\sqrt\lambda))-1 .
$$

Thus the continuous mass totals −1, exactly canceling the atom's light-cone singularity. The transform decays rapidly since the radial Euclidean input is Schwartz. For v=m/λ^(1/4),

$$
\sqrt\lambda\,\mu(m^2)\le -1/(4\sqrt\pi)+v^2/64.
$$

This follows from J₁(x)≥x/2−x³/16 for x≥0 by averaging cos≥1−x²/2 in the disk transform 2J₁(x)/x. The bound is negative throughout 0≤v≤2. The continuum can take either sign, even though the spacetime kernel is pointwise nonnegative.

An independent smooth homogeneous work witness uses J=□[exp(−t²/2) curl(f ẑ)]. The □ factor vanishes on the massless shell. For each free mass, mode energy after a real pulse is half the squared temporal transform at ω=√(k²+s). Angular integration and Gaussian transformation give net work

$$
\frac1{3\pi}\int_0^\infty k^4|\widehat f(k)|^2e^{-k^2}dk\ L''(1).
$$

At z=1/(8√λ), L″(1)=(6z²+4z⁴)erfcx(z)−(4z³+4z)/√π. It is negative for 0<z≤.05 since erfcx(z)≤1. The [separate mass quadrature](spectral.log) agrees to the displayed precision. This witness uses the homogeneous extension. The earlier two pulses avoid that assumption.

## Two-frame normalization and Agent B #409

For a detector extending from the marked tip to lab time T=.5 the exact expected integrated direct response is

$$
I=\pi a\int_0^{T^2}e^{-\lambda q^2}
\left[T\sqrt{T^2-q}-q\,\operatorname{arcosh}(T/\sqrt q)\right]dq.
$$

This follows by setting q=t²−r² in the spatial integral and reversing the order. For small q the bracket is T²−q[1/2+log(2T)−(log q)/2]+q²/(8T²)+O(q³). Integrating the logarithm by differentiating a Gamma integral gives

$$
T^2/2-I=
\frac{1/2+\log(2T)+(\gamma+\log\lambda)/4}{2\sqrt{\pi\lambda}}
-\frac1{32\lambda T^2}+O(\lambda^{-3/2}).
$$

The remainder follows by splitting at T²/2. Above that split the tail is exponentially small. The gap falls as log(N)/√N. Agent B's two larger-count expectations agree. The finite-density gap alone does not disprove convergence.

[cone.py](cone.py) draws the same Poisson points as common.py and constructs the order only on the union of both lab cones. This is past closed within the diamond, hence all tip-link decisions are exact. Lab two uses t′=(5t−3x)/4, a boost of log 2. Both detectors fit the diamond because t≤2t′ on the forward cone. A digest checks every seen and direct count against the earlier 144 paired trials. Lorentz invariance of the homogeneous mean accounts for equality in expectation. These two labs share each history. Their spread does not select a frame.
