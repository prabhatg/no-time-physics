# H24 · Local comparison and a dimension test

## What is postulated

Give each event a chart for comparing nearby displacements. A physical comparison is the change of a squared interval. In a flat reference patch its first variation along b is $h_{\mu\nu}b^\mu b^\nu$. Diagonal probes and sums of two probes determine the symmetric array by polarization. A shift of endpoint coordinates changes this comparison by the projected difference of the shifts. Demand that the action of a closed exchange is insensitive to a consistent change of chart at every vertex. This is a **local gauge principle**, stronger than commutation of disjoint events. It is not derived from a partial order.

Use a Cartesian incidence complex with d spatial labels, pitch a, one time label of step $\tau=a/n$ in units $c=1$, and a supplied Lorentzian tangent form $\eta=(-,+,\ldots,+)$. Place each component on a half-cell offset along the axes occurring an odd number of times in its indices. Thus a diagonal comparison lives at a site, an off-diagonal one at a face center and a vector at an edge center. A difference $D_\mu$ reads the two neighboring half offsets with opposite signs divided by their separation. The operations toggle that parity, commute and obey summation by parts. The Fourier symbol in physical offset phases is $iP_\mu=2i\sin(k_\mu a_\mu/2)/a_\mu$. There are no additional zeros inside the Brillouin zone. Offsets for time components are part of the rule.

The symmetric comparison changes by $D_\mu\xi_\nu+D_\nu\xi_\mu$. One independent endpoint displacement per direction is represented on the corresponding dual edge. These are infinitesimal relabelings on an already specified complex. A graph rewrite rule producing the complex or its signature remains open.

## One local exchange equation

Take the most general self-adjoint quadratic two-difference kernel **built only from P and this same metric**, reflection even, without a mass or extra fields. This restriction is an explicit assumption, stronger than cubic symmetry. Write $V_\mu=P^\alpha h_{\alpha\mu}$, $S=P^\mu V_\mu$, $H=\operatorname{tr}_\eta h$. Its four structures are

$$
A P^2 h_{\mu\nu}+B(P_\mu V_\nu+P_\nu V_\mu)
+C(P_\mu P_\nu H+\eta_{\mu\nu} S)+D\eta_{\mu\nu}P^2H.
$$

Reciprocity ties the two terms multiplying C. Vertex invariance requires the divergence to vanish for arbitrary h. Independent coefficients give $A+B=B+C=C+D=0$. With $A=1$ denote the resulting kernel by K. In position space replace each $P_\mu P_\nu$ by $-D_\mu D_\nu$. Use the exchange equation and its variational origin

$$
Kh=16\pi G T,\qquad
I=-\langle h,Kh\rangle/(64\pi G)+\langle h,T\rangle/2 .
$$

The sign is chosen for positive kinetic energy of the physical modes. This is the linearized Einstein kernel with a discrete incidence derivative. It is a known structure. The divergence identity $D_\mu T^{\mu\nu}=0$ follows for sources. G, the common matter coupling, reference speed and field content were supplied. If independently exchanging subsystems have opposite divergences, weighting their sources by different constants violates the identity unless those constants match on the exchange. This conditional universality says nothing about disconnected sectors or gravitational self-energy.

For a conserved source in harmonic gauge the response is proportional to $(T_{\mu\nu}-\eta_{\mu\nu}T/(d-1))/P^2$. In three spatial dimensions stationary dust gives $h_{00}=8\pi G\rho/|\mathbf P|^2$ and $\Phi=-h_{00}/2$. A second positive rest energy following the same coupling feels attraction. This is the missing scalar response in 0460. Its price is a full symmetric potential with temporal components and constraint equations, rather than a spatial shear alone. Only flat linear exchange has been implemented.

Nonzero null P has a transverse space of dimension d−1. A symmetric traceless tensor there has $(d+1)(d-2)/2$ components. [Direct matrix ranks](exchange.log) give 0, 2, 5, 9, 14 for d from two to six after removal of gauge vectors. Off shell only gauge vectors remain in the kernel. At d=3 these are plus and cross relative to the difference momentum. Exact continuum helicity language applies in the isotropic limit. The Gauss-type equations are consequences of chosen relabeling symmetry. Unlike a compact balanced stress measurement, h is a potential. Its double differences can be measured as curvature.

## A conditional selection of d

Define a layer as one explicit advance of the reduced physical equation. For a Fourier component u set $X=\sum_i\sin^2(k_i a/2)$ and $b=X/n^2$. Then

$$
u_{j+1}=(2-4b)u_j-u_{j-1},\qquad
\sin^2(\omega\tau/2)=b .
$$

The invariant $\mathcal E=(u_j-u_{j-1})^2+4b u_j u_{j-1}$ equals $(1-b)(u_j-u_{j-1})^2+b(u_j+u_{j-1})^2$. Require positive definite energy for every nonzero physical spatial mode, including the corners of even boxes. The homogeneous drift at $k=0$ is fixed by boundary conditions and is treated separately. At $b=1$ the repeated eigenvalue −1 admits $j(-1)^j$ and above it a branch grows exponentially. Thus **strictly** $d<n^2$. Odd boxes alone can miss the failure. This argument uses explicit nearest-axis updates in the physical sector. It does not assume a nearest-axis stencil for every unreduced component of K.

Require at least one propagating polarization, so $d\ge3$. Now **minimize positive integer n over the joint class of dimensions and clocks**. One layer fails, two layers permit exactly d=3. The two polarizations follow without inserting the number two into the polarization condition. This is a discrete optimization hypothesis, not a proof that nature optimizes update count. Noninteger subdivisions or three layers admit other dimensions. Moreover, the fastest nonzero stencil response on an axis traverses a site in one layer, twice the infrared speed at n=2. Calling n the measured causal hop count would already be wrong.

## A stronger rival than changing the clock

An independent mathematical review found a four-dimensional alternative with **the same layer count, axis increments, linear gauge symmetry, infrared normalization and source conservation**. It uses a diagonal stencil inside one cube. Let $q_i=\sin(k_i a/2)$, $X=q^2$ and write the linear spatial curvature, dropping a common scale, as

$$
R_{ijkl}=q_iq_k h_{jl}+q_jq_l h_{ik}-q_iq_l h_{jk}-q_jq_k h_{il}.
$$

It is invariant under all spatial shifts and involves no lapse or shift variable. Add a stiffness with coefficient 0.01 in cutoff units. For unit Frobenius norm transverse traceless h the resulting Rayleigh quotient is $X+0.01 Q$, where

$$
Q=\sum_{(ij)(kl)}\left(R_{ijij}R_{klkl}-\tfrac23 R_{ijkl}^2\right)
$$

over the three pairings of four distinct axes. Use real Fourier amplitudes or the Hermitian form. The curvature products are co-located in the staggered convention. Each coordinate appears with degree at most two in q, hence no coordinate shift exceeds one pitch. The added stiffness respects the linear constraint because it is separately invariant. Only the reduced transverse traceless quadratic form is needed after eliminating constraints.

For unit h each curvature is a contraction with vectors $q_i e_j-q_j e_i$ and its partner. Thus $|Q|\le5X^2/4$, ensuring positivity for $0<X\le4$ and the upper bound below 4 for $X\le15/4$. Above that value all $w_i=q_i^2>3/4$. Set $H_{ij}=h_{ij}/(q_i q_j)$ and $B_{ij}=H_{ii}+H_{jj}-2H_{ij}$. Expanding gives

$$
Q=\prod_i w_i\left[-\tfrac12\sum_{i<j} B_{ij}^2+\tfrac16(\sum_{i<j} B_{ij})^2\right].
$$

Transversality $Hw=0$ and tracelessness give $\sum_{i<j}w_iw_j B_{ij}=0$. Cauchy bounds the last square by $6(7/16)^2\sum B^2$, forcing Q negative. If B vanishes, H is a sum of a row and column vector, so $Hw=0$ would give h=0. At the corner the five stiffness eigenvalues are 3.98 three times and 3.99 twice. [Independent computations](exchange.py) also test 1,024 random momenta and the algebraic reduction. The upper branch is stable.

**Decision.** Three dimensions follow only inside the first stencil and cost class. A one-cell locality requirement alone fails to select them. The four-dimensional alternative has five physical modes, so it is a counterexample to dimension selection from stability and propagation, not a second account of the observed polarization count. Even in d=3 a spatial Einstein term multiplied by an extra scalar Laplacian is separately gauge invariant and moves the dispersion while preserving the long-wave calibration.
