# The inverse fails the magnetic return

**REFUTED in scope.** Even on prescribed smooth Wilson data, the minimal stencil's ensemble mean retarded inverse fails [LAW-0176's quadratic magnetic return](../../LAW-0176/ports/README.md). Its formal infrared coefficient is exactly right. Its actual coefficient at each fixed positive return time is unbounded along some refinement sequence. The argument below extends the numerical free instability in [Aslanbeigi, Saravani and Sorkin (2014)](https://arxiv.org/abs/1403.1622) to a certified zero and a test at the source. No inference about the exact response at fixed nonzero field follows from differentiating at zero.

## Exact ensemble equation

**VERIFIED analytically.** Use [frozen conventions](protocol.md), $c_0=\sqrt6/4$, and the massless operator $-B=(I-W)/(c_0L^2)$ for signature +---. The strictly past matrix W uses the four weights and arbitrary compact parallel transports. On N events the inverse is $c_0L^2\sum_{j=0}^{N-1} W^j$. Gauge factors telescope, including for a pure gauge. This finite transfer need not preserve norms.

For prescribed straight U on a homogeneous Poisson process, the Palm mean with both endpoints inserted and the off-diagonal entries multiplied by ρ is, including the diagonal contact,
$$G_L=c_0 L^2\sum_{j\ge0} (h_L U)^{\circ j},\quad
h_L=L^{-4}\mathbf1_{J^+}e^{-z}(1-9z+8z^2-4z^3/3),\quad
z=\pi(t^2-r^2)^2/(24L^4).$$
Here composition integrates spacetime and the zeroth term is the identity. Consecutive open intervals on one chain are disjoint and contain none of its inserted vertices. Poisson factorial moments give ρ per integration, and independently averaging each weight with binomial thinning p gives the prefactor p and count mean z, so $L^{-4}=pρ$. For absolute summability replace each weight by its magnitude and use time ordering in a bounded diamond, giving a factorial divisor. Finite field derivatives add at most polynomial factors in chain length there. No factorization between different chains is needed.

## Free instability

**VERIFIED with interval arithmetic.** Set L=1. With Laplace variable s, spatial Fourier vector k and $w=s^2+|k|^2$, write $\widehat h=f(w)$. Lorentz invariance gives the radial transform by analytic continuation from future timelike Laplace vectors. At k=0 integrating hyperbolic angles gives
$$F(s)=f(s^2)=\frac{4π}{s}\int_0^\infty τ^2 K_1(sτ)h(τ,0)\,dτ.$$
Let $a=π/24$, $x=1+j/2$, $Q(x)=(1-2x)(1-x)(1-2x/3)$. The moment of $τ^{4x-1}$ is $a^{-x}\Gamma(x)Q(x)/4$. The leading $1/(sτ)$ term of $K_1$ vanishes by $Q(1/2)=0$. The convergent integer-order log series for $K_1$ gives
$$F=\sum_{j\ge0} C_j(s/2)^{2j}[Q\log(s/2)+D_j],\quad
 C_j=\frac{π\Gamma(x)a^{-x}}{2j!(j+1)!},\quad
 D_j=\frac{Q'+Q(ψ(x)-\log a)}4-Q\frac{ψ(j+1)+ψ(j+2)}2.$$
The log moment follows by differentiation. Quartic damping dominates the absolute Bessel series on compact s sets away from zero in the right half-plane. The j=0,1 terms give $1-c_0s^2$.

[Certificate](certify.py) uses a disk centered at **0.3755983314413 + 5.052238653973 i** of radius $10^{-11}$. On it $4<|s|<6$, $|\log(s/2)|<3$. For j≥100 each term is bounded by $E_j=10^4 j^4 8^x\Gamma(x)9^j/(j!(j+1)!)$ using $|Q|≤2j^3$, $|Q'|≤5j^2$, $|ψ|≤2j$ at the arguments here by monotonicity and integer recurrence. Successive ratios are below 1/2 by $\Gamma(x+1/2)/\Gamma(x)≤\sqrt x$ from Cauchy–Schwarz. The total tail is below $2.1\times10^{-100}$. For $P=F_{0:99}-1$ at the center, $|P|<1.58\times10^{-12}$ and $|P'|>1.82$. Differentiating each term twice bounds $|P''|<5.07\times10^6$ throughout. Thus on the boundary the linear term dominates the constant, Taylor remainder and tail together. Rouché gives one simple zero of $1-F$, also a conjugate zero. The corresponding spatially constant homogeneous wave $e^{st/L}$ grows at a rate exceeding $0.37559/L$. No count of all poles is asserted.

## Transfer to magnetic response

**VERIFIED analytically.** For the supplied symmetric gauge and $b=qB$, strip off the straight endpoint phase. Composition now includes $\exp(\pm i b(u_1v_2-u_2v_1)/2)$ between successive displacement vectors u,v. Write the stripped kernel as $g_0+b^2g_2+\cdots$. Reflection in the plane containing the magnetic axis and the displacement kills odd powers. At large Re s the convolutions converge absolutely by exponential weighting. Put $d=1-f$, $g=\widehat g_0=c_0/d$, primes denoting w derivatives. The quadratic source in $G=c_0 I+h\circ G$ is −1/8 times the squared transverse cross product. Contracting the two Fourier Hessians gives
$$\widehat g_2=A(w)+k_\perp^2 B(w),\quad
 A=-f'g'/d=-c_0 f'^2/d^3,\quad B=-(f'g''+f''g')/d.$$
In particular A has a triple pole. Neither free nor quadratic mean can converge distributionally on a slab containing the source as L decreases continuously to zero. Indeed their spatial integrals scale as $L^3$ and $L^7$ times their respective unit functions of $t/L$ (distributionally including contact). Cone support allows a compact spatial cutoff on each slab. Convergence would bound these scaled distributions uniformly on a compact time interval by finitely many test-function seminorms, by uniform boundedness. Rescaling tests on dyadic annuli then bounds the unit distribution by a polynomial in annulus size, hence it is tempered. Its Laplace transform would be analytic for Re s>0, contradicting the pole by analytic continuation.

**VERIFIED follow-up at the exact return.** [Separate design](axial.md). Let α, β be the causal radial profiles for A,B in $σ=t^2-r^2$. They exist directly by convolution. A w derivative of a radial transform corresponds to the profile $-\frac14\int_0^σ h(v)dv$, by taking a time derivative and transforming. Thus A and B are sums of convolutions of bounded-on-slabs radial kernels with ordinary retarded resolvents. These profiles are smooth inside, with β vanishing at the cone. For instance scaling each convolution diamond to unit proper time gives an analytic integral in σ times $σ^{2(n-1)}$ for n factors. The time-order factorial bound applies on compact complex σ sets too. The time derivative of a causal radial primitive is $2t$ times its radial integrand, so its transform is $-4$ times the w derivative of the transform of that integrand. These identities apply as causal distributions. In particular the radial derivative of β is exponentially transformable since it equals $(2t)^{-1}∂_t β$ away from the locally regular tip.

Inverting the spatial derivatives gives the value at the origin $g_2(t,0)=α(t^2)+4β'(t^2)$, with the last derivative in σ. Denote the transform of the causal radial extension of this value by J. As $β(0)=0$, the primitive identity implies
$$J'(w)=A'(w)-B(w)=-c_0\frac{f'(w)^3}{(1-f(w))^4}.$$
The fourth-order pole survives. Formally keeping only $f=1-c_0w$ gives $J'=1/w^4$, hence the leading $J=-1/(3w^3)$. The retarded inverse of $1/w^3$ is $\mathbf1_{J^+}σ/(64π)$, reproducing the benchmark $-T^2/(192π)$ versus the direct link rule's zero.

But the actual coefficient scales as $L^2g_2(T/L,0)$ by four-volume and flux scaling. If bounded for all sufficiently small L at any fixed T>0, then $g_2(u,0)=O(u^2)$ at infinity. Its radial extension would be polynomially bounded throughout the cone, making J analytic for Re s>0. The displayed derivative precludes this. Simple thinning only changes L. A fixed positive smoothing length retains a nonlocal scale.

## Scope and replay

**UNRESOLVED beyond the control.** Independent compact angles do not supply straight transport. Starting with electric zero, triangle phase kicks followed by incoming Casimir rotations generate correlated registers. They can retain path information. Neither a product of prescribed phases nor the Poisson factorization across successive hops follows. No battery, field preparation or detector dynamics was derived. A different stencil must first remove unstable zeros. The LAW-0176 residual repair survives as a competitor with extra metric and field inputs.

**VERIFIED replay.** Internal independent audit from parent equations and the prior benchmark. Run `bash replay.sh` with parent dependencies and Lean 4.19.0 on PATH. [First scan](first.log) stopped at false solver success close to zero. [Corrected scan](search.log) enforces the frozen residual gate. The quadrature is discovery only. [Interval results](certify.log) repeat at 160 and 240 bits. [Lean](Pole.lean) checks moment and Hessian identities, axial cancellation after clearing denominators over integers, and singular obstruction under left zero absorption. Initial omega normalization failed on numeral products, repaired by explicit sums. [Z3](algebra.py) independently checks real polynomial identities, a complex nonzero cube and the double-zero null. Three exclusions and one witness, no timeouts. The transform, convergence arguments and physical mapping are analytical. After finishing the independent derivation I compared the parent symbol code and found the same Bessel coefficients.
