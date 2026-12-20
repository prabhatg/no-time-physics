# Does the selected past state depend on the future geometry?

[Independent forecast](local-plan.md) · [Mode and cell evaluator](local.py) · [All rows](local.log)

**Yes for the positive part of a whole slab.** Give the proposed rule the exact free causal commutator even before testing random sampling. Extend the same flat past by either a stationary future or an expansion. In the homogeneous massive mode the assigned past position variance changes by 34.81% at the longest duration tested. The difference persists as both ends of the slab recede. It concerns which initial state the mathematical prescription selects. A retarded response with a state already prepared in the past admits no such signal from future to past.

## Exact reduction to a two by two Gram matrix

Take metric $ds^2=a^2(-d\eta^2+d{\bf x}^2)$ on a comoving torus with a normalized real spatial standing mode. Use a conformally coupled real scalar with mass m=1 and comoving wave number k=0 or 1. Its rescaled field $\chi=a\phi$ obeys $\chi''+(k^2+a^2)\chi=0$. It is deliberate to start with the conformal curvature coupling, since even this case challenges state selection. A different coupling would require a different transition matrix. The matrix identity below is independent of the potential.

Let $f(\eta)$ be the row mapping initial phase coordinates $(Q,P)=(\chi,\chi')|_{\eta=0}$ to $\chi(\eta)$. The physical field uses $F=f/a$. Set
$$
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
\Delta=F J F^T,\qquad
C=F^T F=\int a^2 f^T f\,d\eta .
$$
The transpose includes the physical four-volume measure, so $C$ has weight $a^2$ rather than 1. This sign convention has $\Delta(t,s)=\sin[w(t-s)]/w$ on the flat initial plateau. Complex conjugation changes the commutator sign and leaves all variance tests unchanged. On a cell partition replace F by the matrix of physical-volume cell integrals of F divided by each square-root cell volume. This is compression *before* taking the positive part. Spatial normalization here grants an exact single Fourier mode, covering complete spatial cells for k=0. 

For nonsingular C, $JCJ=-\det(C)C^{-1}$. Thus $-\Delta^2$ equals $\det(C)$ times the projector onto the range of F. Consequently
$$
[i\Delta]_+ = F\Sigma F^T+i\Delta/2,\qquad
\Sigma = \frac{\sqrt{\det C}}2 C^{-1}.
$$
This uses only linear evolution and the slab, with no supplied vacuum. The matrix $\Sigma$ is pure in oscillator units, $\det\Sigma=1/4$. Two extensions have the same past covariance exactly when their full Grams are proportional, provided the past rows span the oscillator plane. Even a very long subsequent observation can change the ellipse selected from the same past. The matrix C for disjoint intervals adds, but normalization by its determinant is nonlinear.

## Future extension with a common past

Write $w=\sqrt{k^2+1}$ and $v=\sqrt{k^2+4}$. The initial interval $[-T,0]$, $T=2\pi n$, has $a=1$. In the stationary control keep that scale factor to $h+T$. For the curved extension use $a=1+10u^3-15u^4+6u^5$ over $u=\eta/h\in[0,1]$ with $h=.25$, then $a=2$ for T. The join has two continuous derivatives. Let M propagate the rescaled phase vector across the transition. With $f_w=(\cos wt,\sin wt/w)$ define $B_w(t)=\int_0^t f_w^T f_w\,ds$. The extended Gram is
$$
C=-B_w(-T)+C_{\rm bridge}+4M^T B_v(T)M.
$$
Dividing by $T/2$ gives in the limit
$$
\operatorname{diag}(1,1/w^2)+4M^T\operatorname{diag}(1,1/v^2)M.
$$
In the instantaneous control take $M=I$ and zero bridge duration. This is a matched oscillator quench, without asserting smooth geometry. For k=0 the variance is *exactly* $1/\sqrt{10}$ for every positive integer n against the stationary $1/2$. A continuous finite-duration realization with the same qualitative difference exists analytically. With bounded $a\in[1,2]$ the oscillator evolution has $M=I+O(h)$, and $C_{\rm bridge}=O(h)$ by the matrix exponential norm bound. Thus the infinite-slab difference persists for sufficiently short smooth transitions. No singular limit of the matter mass is needed.

|k|n|Stationary past QQ|Expanded past QQ|Relative change|Minimax mismatch|
|---:|---:|---:|---:|---:|---:|
|0|1|.490740|.320752|−34.64%|20.95%|
|0|64|.499851|.325846|−34.81%|21.07%|
|0|∞|.500000|.325929|−34.81%|21.08%|
|1|1|.365926|.274681|−24.94%|14.24%|
|1|64|.353420|.264285|−25.22%|14.43%|
|1|∞|.353553|.264337|−25.23%|14.44%|

The table uses the continuous transition and numerically integrated M. For variances A,B any common choice V must have $\max(|V/A-1|,|V/B-1|)\ge|A-B|/(A+B)$ by the triangle inequality, attained at $2AB/(A+B)$. This holds for every preparation based solely on their identical past, including mixtures averaged over the same internal randomness. Q is accessible to a past-only linear probe: integrate the initial plateau field against $2\cos(wt)/T$ for k=0, or apply its dual Gram-inverse weight in general. A shorter fixed past subinterval also suffices by the same dual construction. The retarded kernel on either common past is exactly unchanged, since both fundamental solutions there coincide. The state difference remains measurable as soon as the prescription treats the two entire slabs as preparation inputs. One cannot alter the already prepared covariance by choosing to change a later metric.

A direct eigendecomposition of the cell matrix at n=1 agrees with the two-dimensional reduction to relative Frobenius error below $2\,10^{-15}$. With 64 time cells per plateau and four bridge cells the position variances differ from the continuum values by less than .057%. Tightening the bridge integration tolerance changed the occupation and bridge Gram by less than $3\,10^{-14}$ in the two tests. These are numerical checks, independent of the earlier event simulation.

## A past-only mode preparation and its price

Take three equal-spaced pulse tags in the stationary past with calibrated impulse gain. Write $g_j=\sin(jwd)/w$ for the response measured j spacings after a unit impulse. At $d=.25$ both modes have $g_1\ne0$. Then
$$
c=g_2/(2g_1),\qquad w=\sqrt{1-c^2}/|g_1|,\qquad
V_{\rm in}=\tfrac12\operatorname{diag}(1/w,w).
$$
The first two equalities are identities. The last uses an independent **stationarity and purity** preparation principle. Invariance under the initial harmonic dynamics forces $V_{QP}=0,\ V_{PP}=w^2V_{QQ}$, and saturating the one-mode uncertainty bound fixes the scale. A Gaussian mode may be prepared by the canonical rescaling of a pure unit-frequency oscillator, $(Q,P)=(Q_0/\sqrt w,\sqrt w P_0)$. Calibrated pulses are assumed to be from the same dynamical law on separate trials, with no unaccounted perturbation of the selected preparation. This is local in past time for the oscillator. The spatial mode itself is extended, so a laboratory acting at a single point has not been shown to prepare a field vacuum. A ground-state resource or an equivalent cooling procedure and a phase-matched actuator are additional physics.

Propagate $V_{\rm out}=M V_{\rm in}M^T$. The occupation for the outgoing oscillator is $n_{\rm out}=(v^2 V_{QQ}+V_{PP})/(2v)-1/2$. Symplectic transport preserves the determinant. For k=0 and 1 the past-only occupations after expansion are .122603 and .051888. The n=64 whole-slab choices give .013571 and .004154 instead, at the price of starting with incoming occupation .052480 and .026296 respectively. With no expansion the past-only preparation has zero occupation. For the pure input the rescaled Hamiltonian gains .745205 and .526953 units of conformal energy. The pump is the prescribed changing geometry, with $d\langle H\rangle/d\eta=(a^2)'\langle\chi^2\rangle/2$ at m=1. No gravitational equation or backreaction is provided. Proper local frequencies after expansion include the additional division by a.

**Rivals.** The mixed input $3V_{\rm in}$ has identical causal response and exact stationarity, with one quantum of initial occupation. It gives 1.36781 and 1.15566 after transport. The response alone cannot determine its entropy. If $wd=j\pi$ for positive integer j then the sampled impulses all vanish, leaving distinct frequencies and vacuum variances indistinguishable. An unknown common gain also loses the absolute scale. The model assumes physical normalization, equal time steps and a comoving geometry. Neither clock durations nor ruler lengths are generated here. A fundamental metric producing the same records remains allowed.

Run **python -B local.py** with OPENBLAS_NUM_THREADS=1. The script uses NumPy and SciPy and shares only the proposed commutator principle and the general scalar setting with the lead calculation.
