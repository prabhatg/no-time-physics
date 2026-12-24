# How a moving node takes the kick

## The four-site action

This is a variational integrator with a moving sampling frame. Extended-time versions follow the Lee and Kane–Marsden–Ortiz idea reviewed [here](review.md). The question specific to #979 is which conserved momentum this construction buys.

Use indices mod four, $D y_i=(y_{i+1}-y_{i-1})/2$, $L y_i=2y_i-y_{i+1}-y_{i-1}$, $K=2+L$. Node i moves by angular offset $X_i$ from $\pi i/2$. With $R(s)=\exp(sD)$ define

$$
q=(y,X),\quad M=\mathrm{diag}(1_4,I1_4/4),\quad H=\mathrm{diag}(K,L/2),
\quad w_i=(R(X_i)y)_i,\quad W=\tfrac14\sum w_i^4,\quad U=q^THq/2+\lambda W.
$$

I is total node inertia. Four independent samples share a common origin. The action per link is

$$
S(q,z,h)=\Delta^TM\Delta/(2h)-h[U(q)+U(z)]/2+
 f(h)\Delta^TH\Delta/4,\qquad \Delta=z-q.
$$

First fix $h=h_0=1/2$, $f(h_0)=0$. This is the free #979 map on y with a dynamical interaction. At each step, $Mz=2Mq-Mq_{\rm old}-h^2\nabla U(q)$. Here and below M multiplying the full vector includes the unit field masses. The node frequencies in continuous time at zero field obey $\omega_X^2=8\sin^2(k/2)/I$ with $k=0,\pi/2,\pi,3\pi/2$. On the map replace $\omega$ by $2\sin(\omega h/2)/h$. One global slide is free, two relative modes are degenerate and the alternating mode is stiffest. They are scalar coordinates along the ring. At I=1 or 4 the free nonzero modes lie strictly inside the stability interval.

### Exact charge, finite interaction

Under $X_i\mapsto X_i+s$, $y\mapsto R(-s)y$ every sample is invariant. D is skew and commutes with K. Thus

$$
\sum_i W_{X_i}=(\nabla_y W)^TDy,\qquad
 Q=\sum_i p_{X_i}-p_y^TDy .
$$

For a link the incoming and outgoing canonical momenta are $p=-\partial_q S$, $p'=\partial_z S$. Differentiate the symmetry of S to get $Q'=Q$ exactly. In particular the fixed-step expression on consecutive field values x,y is $\sum_i I(X_i-X_{i,\rm old})/(4h)-y^TDx/h$. The two half potential terms cancel in the **total** charge. Individual half-step kinetic and endpoint canonical impulses need not agree. For a fixed step the kinetic node kick is $-h\lambda(\nabla_y W)^TDy$. The spring forces telescope. The field change has the opposite sign. This holds for arbitrary nonlinear trajectories.

[Lean](Work.lean) proves the rational four-entry update including the arbitrary gradient and its matching node impulse (fourStep, adjoint, nodeSum). The symmetry calculation relating gradients is analytic. It is not encoded as a matrix exponential in Lean. The Python check includes 100 nonsymmetric states.

### Six steps

Start the nodes at rest, $X=0$, $y_i=\cos(\pi i/2+\alpha)$, $y_{\rm old}=y/2$. The free coefficients of y for the six kicks are $1,1/2,-1/2,-1,-1/2,1/2$. For an instantaneous coefficient t,

$$
 W=t^4[3+\cos(4\alpha)]/8,\qquad
 -h\sum_i W_{X_i}=\tfrac14 t^4\sin(4\alpha).
$$

The fourth powers sum to $9/4$. The perturbation of the force argument only enters at second order. Thus

$$
\Delta P_X=+\frac9{16}\lambda\sin(4\alpha)+O(\lambda^2).
$$

Lean verifies the free orbit, polynomial sum for arbitrary rational quadratures a,b and the real double-angle identity. The polynomial is an identity by expansion, so it extends to real quadratures. For the endpoint trapezoid the free endpoints agree, giving the same first derivative. With I=1, λ=.01 and α=π/8 the finite-step kinetic ratio is 0.561581. This is a new trajectory. Freezing X recovers the old clamp, whose support takes the reaction.

## Making the time link dynamical

Fixed steps do not conserve the natural interacting extension of #979's energy. The maximum deviation over this example is 0.0003492 in model units. Now put $h=t_{j+1}-t_j$, vary interior times and take

$$
 f(h)=h-h_0+A(h-h_0)^2,\quad v=\Delta/h,\quad
 E=-\partial_h S=v^TMv/2+q^THz/2+
 \lambda[W(q)+W(z)]/2-2A(h-h_0)\Delta^TH\Delta/4.
$$

Time variation equates neighboring E values exactly. For A=0 the positive root at given endpoints is

$$
 h=\sqrt{\frac{\Delta^TM\Delta}{2E-q^THz-\lambda[W(q)+W(z)]}}.
$$

For evolution also solve $(M+hfH/2)v=p-h\nabla U(q)/2$ and $p'=p-h[\nabla U(q)+\nabla U(z)]/2$. This is a global energy equation, requiring communication across the slice. A local lapse law has not been found. Zero displacement can be degenerate. No global existence is claimed. On the free calibration mode K=4, at fixed p and h₀ the derivative of the step energy for A=0 is $-\|v\|^2-v\cdot y-2\|y\|^2$, strictly negative away from rest at the origin. Positive A contributes another nonpositive term. The weak six-step branch thus exists locally. E is the conserved discrete Noether energy. Identifying it with continuum laboratory energy would require another argument.

[The replay](adaptive.log) starts with p=0 and chooses E by setting the first h to 1/2. At I=1, λ=.01, α=π/8, changing A from 0 to 1/2 changes six-step duration from 2.99989062 to 2.99991415. Both match the initial energy, free calibration and first-order recoil. Their difference is measurable with an independent reference in principle. The reference step, initial energy and action extension have been supplied. The solution updates intervals without predicting an absolute time. Event order here is the link order, and reversibility supplies no thermodynamic arrow.

## Physical interpretation

In a real planar oscillator restricted to the first harmonic, write $y_i=Q_1\cos\theta_i+Q_2\sin\theta_i$, $\theta_i=\pi i/2$. Then $w_i=Q\cdot n(\theta_i+X_i)$ with $n=(\cos,\sin)$. The field term in the charge is exactly $2(Q_1\dot Q_2-Q_2\dot Q_1)$ in continuous time. The symmetric subspace with antipodal nodes sharing offsets is invariant. Here a mechanical angular momentum is possible. In the continuous apparatus rescale K by $(\pi/3)^2$ so the period is 3. The torque integral uses $\int_0^3\cos^4(2\pi t/3)dt=9/8$. This gives the same first derivative. Without the rescaling the period is π and the coefficient is $3\pi/16$. The autonomous energy is $\dot q^TM\dot q/2+U$ with the rescaled K. Its derivative and that of Q vanish. [Direct integration](stage.log) checks both to below $2\times10^{-10}$ in 24 runs with 101 samples each. The net rotation costs at least $P_X^2/(2I)$ from Cauchy–Schwarz. Relative motion costs extra.

On a general lattice the generator has symbol $i\sin k$, whereas a rigid displacement calibrated at $k=\pi/2$ has $2ik/\pi$ per unit angle. They differ even in slope around zero. For a common offset, invariance forces $W(X,y)=W(0,R(X)y)$. On an infinite lattice the multiplier $\exp(iX\sin k)$ has arbitrarily distant Fourier coefficients for nonzero X. This prevents a strictly bounded stencil for the exact transported sample. A local rigid translation and a conserved spacetime momentum have not followed from this phase symmetry. See the [eight-site discriminator](bench.md).
