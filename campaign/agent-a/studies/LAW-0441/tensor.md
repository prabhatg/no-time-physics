# From directional traffic to two shear waves

[Original protocol](gate.md) · [Additional directional test](direction-gate.md) · [Calculation](tensor.py) · [Numerical record](tensor.log)

## Start with the observable

For a settled three-pair network take a batch of directional messages with nonnegative weights $w_u$. The symmetric second moment is $S=\sum_u w_u uu^T$. Reversing the route preserves the dyad. Momentum flow would also need signed first moments, energies and reactions at the endpoints. The normalized directions, diagonal paths across squares, and conversion between message weight and physical stress are supplied. A diagonal can be a two-hop correlation. Treating it as an instantaneous new link would change the cone. Only the axial walk is used for return memory.

At a wave with direction $n$, write $P=I-nn^T$. The screen is its perpendicular plane. The **locked rule** allows only redistributions at fixed sum on that plane. For $n$ along z the remaining signal is

$$
H=\begin{pmatrix}p&q&0\\q&-p&0\\0&0&0\end{pmatrix}.
$$

For a passive rotation of the measuring axes through $\theta$, $p+iq$ transforms by $\exp(-2i\theta)$. The two circular combinations have helicities of magnitude two. A symmetric difference of x and y counts measures $p$. The difference of the two 45° diagonals measures $q$. Positive backgrounds permit small signed deviations. Axes alone have no $xy$ moment. This is a classical polarization count. Quantized gravitons do not follow.

In vacuum a local way to **preserve** these constraints is to start with symmetric trace-free fields satisfying $\partial_i H_{ij}=0$ and the same for the initial velocity. Evolve each component with the same translation-invariant scalar wave operator and identical gradient memories initialized at zero. Trace and divergence then solve homogeneous equations with zero data. A Fourier mode has just the two entries above. The same argument works on a uniform mesh with commuting differences, using the corresponding discrete wave vector away from its zeros. Centered differences can introduce extra zeros. Source-driven preparation of constrained data is a separate problem. The spatial projector itself contains an inverse Laplacian. No local algorithm for coupling arbitrary changing matter to it is assumed proved.

**Why the simple origin story fails.** A fixed total in the full batch gives $\mathrm{tr}\,\delta S=0$. The screen trace then equals $-n^T\delta S n$. For $\delta S=\mathrm{diag}(1,0,-1)$ it equals one on the z screen. If the same local $\delta S$ obeys zero trace on *every* screen, its quadratic form vanishes identically. [Z3](solver.log) needs just three axes and three diagonals. Restricting by wave vector is a substantive new constraint. A direction-independent total cannot do the job.

## What counting directions actually predicts

Take multinomial draws in a fixed batch and give each of three axes weight $a_0$ and each of six face diagonals $b_0$. Rotational isotropy through fourth order demands $3a_0+6b_0=1$ and $\langle u_x^4\rangle=a_0+b_0=3\langle u_x^2u_y^2\rangle=3b_0/2$. Thus $a_0=1/15$, $b_0=2/15$. Equal probabilities instead give a 3:2 ratio of plus to cross variances. Even the tuned distribution has zero $\langle u_x^2u_y^2u_z^2\rangle$ versus the isotropic $1/105$.

For a symmetric screen probe $J$, extend it by zero in the third direction. Per draw the variance becomes

$$
\operatorname{Var}(u^TJu)=\frac{2}{15}\left[J:J-\frac13(\mathrm{tr}\,J)^2\right].
$$

In a unit Frobenius basis the two shear variances are $2/15$ and the screen trace variance is $2/45$. To turn fluctuations into gravity **postulate** that pole strengths are proportional to these variances with a common susceptibility. This is additional physics. Fluctuation power alone does not fix response or dynamics. Under this postulate the ordinary fixed-total rule produces a scalar. The locked fixed-screen rule removes it. More general correlated message preparations or different susceptibilities leave the scalar strength free.

## Static calibration and radiation

Take symmetric conserved sources including binding and support stress. Assume flat infrared signature $(-+++)$, a single retarded massless denominator and a common Lorentz-covariant numerator at leading derivative order. The only derivative-free bilinear between them up to normalization is

$$
T:T'-\alpha\,\mathrm{tr}(T)\mathrm{tr}(T').
$$

Terms containing wave-vector contractions vanish by conservation. This is a restricted low-energy exchange ansatz. A preferred microscopic network need not enforce it. On a null ray along z, $T^{0\nu}=T^{3\nu}$ cancels longitudinal terms. For real screen components $x,y,s=T^{11},T^{22},T^{12}$ the remaining self-residue is

$$
\frac{(x-y)^2+4s^2}{2}+(1/2-\alpha)(x+y)^2.
$$

For complex amplitudes use absolute squares. Passivity requires $\alpha\le1/2$. A silent screen trace uniquely fixes $\alpha=1/2$. The multinomial alternative gives $\alpha=1/3$. These two cases have different static and radiative predictions.

Use $h_{\mu\nu}$ for dimensionless strain and the universal interaction $h_{\mu\nu}T^{\mu\nu}/2$. Normalize the retarded Green response by $\kappa$ multiplying the trace-adjusted source, with static kernel $1/(4\pi r)$. A rest mass yields $h_{00}=\kappa(1-\alpha)mc^2/(4\pi r)$. Equating to $2Gm/(c^2r)$ fixes

$$
\kappa=\frac{8\pi G}{(1-\alpha)c^4},\qquad
\gamma=\frac{\alpha}{1-\alpha},\qquad
w=\frac{1-\gamma}{2}=\frac{1/2-\alpha}{1-\alpha}.
$$

Here $w$ is the fraction of **static attraction** carried by the trace over the pure tensor pole. It is zero for the locked rule and 1/4 for fixed total. A clock at rest reads $d\tau/dt\simeq1-h_{00}/2$. A radial null signal reads $c\,dt/dr\simeq1+(1+\gamma)Gm/(rc^2)$. That independent spatial reading matters even when two laws agree on the force.

For the shear, the free quadratic kinetic density is $(\dot H:\dot H/c^2-\nabla H:\nabla H)/(4\kappa)$ with source $H:T/2$. Variation reproduces the calibrated pole. Its outward flux is $\langle\dot H:\dot H\rangle/(2\kappa c)$ in the lossless limit. At $\alpha=1/2$ this is $c^3/(32\pi G)$ times the strain rate squared. For an isolated slow source conservation with vanishing surface terms gives $\int T^{ij}d^3x=\ddot I_{ij}/2$ where $I_{ij}=\int T^{00}x_ix_j\,d^3x/c^2$. The outgoing field and power are therefore

$$
H=\frac{2G}{c^4R}\Lambda_n\ddot I,\quad
\Lambda_n J=PJP-\frac12P\,\mathrm{tr}(PJ),\qquad
P_{\rm tensor}=\frac{G}{5c^5}\langle\|I^{(3)}_{\rm STF}\|^2\rangle.
$$

For trace-free $Q$, $\|\Lambda_n Q\|^2=\|Q\|^2-2|Qn|^2+(n^TQn)^2/2$. Averaging gives $1-2/3+1/15=2/5$. The independent 12 by 32 sky quadrature checks two matrices. This recovers the linear GR coefficient **conditional on the pole, matter coupling, constraints and conserved source**. Nothing fixes universal coupling microscopically. The retarded exchange reproduces familiar linear spin-two gravity in this limit. No nonlinear or quantum completion is claimed.

## The scalar alternative at the same Newton constant

For $Q=I^{(3)}$, set $S=\langle\|Q_{\rm STF}\|^2\rangle$, $U=\langle(\mathrm{tr}\,Q)^2\rangle$. The extra trace angular average is $2S/15+4U/9$. The relative coupling changes by $1-w$. The total leading emission ratio is

$$
R=1-\frac56w+\frac59w\,\frac{U}{S},\qquad
\frac US=\frac{e^2(1+e^2/4)}{16(1+73e^2/24+37e^4/96)}
$$

for Kepler motion. The eccentric ratio uses $\mathrm{tr}\,Q=-2\mu GM\dot r/r^2$ and the usual orbit average. For circles $R=(7+5\gamma)/12$. This is a linked clock, radar and radiation test. The [data comparison](observations.md) keeps separate the proposed additive scalar benchmark. At fixed G, adding scalar strength also reduces the tensor share. A simple additive prescription misses this and its rest-density monopole differs for eccentric orbits.
