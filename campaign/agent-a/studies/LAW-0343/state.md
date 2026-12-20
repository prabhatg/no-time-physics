# A positive state on each graph fails a vacuum test on the mean

[Forecast](state-plan.md) · [Evaluator](state.py) · [Values](state.log)

**Independent physical audit.** A positive quantum realization of each sampled commutator exists. In the stationary independent-cluster realization, increasing the event density cannot give the free Klein–Gordon vacuum. Even a source profile completely silent in that vacuum has positive variance. The argument uses the proposed cluster weights and flight law, with separate covariance calculations. It does not use the parent simulation or its samples.

## Finite realization and a state-independent cost for independent clusters

Use the retarded response G including integration volume, commutator matrix $i\Delta=i(G-G^T)$ and $W-W^T=i\Delta$, $W\succeq0$. Reversing the sign convention conjugates W. For cluster order X,Y,Z put $a=3D^2/4$, $G_{YX}=G_{ZY}=a$ and $G_{ZX}=b$ as supplied by the pilot. The proof allows arbitrary real b. Put
$$
L=\sqrt{2a^2+b^2},\qquad u=(a,-b,a)^T/L.
$$
Then $-\Delta^2=L^2(I-uu^T)$ and the eigenvalues of $i\Delta$ are $0,\pm L$. Its positive part is
$$
W_+=\tfrac12[L(I-uu^T)+i\Delta].
$$
It defines one oscillator per cluster after setting the central mode to zero. In an oriented orthonormal frame on the noncentral plane the two coordinates are $\sqrt L Q,\sqrt L P$ with $[Q,P]=i$. Every allowed covariance V of the three real readings satisfies $\mathrm{tr}\,V\ge L$, by the uncertainty inequality on this plane. The positive part saturates this bound. It represents a choice of state.

For a real smooth test f use $\Phi(f)=\rho^{-1/2}\sum_i f(x_i)\phi_i$ in this convention. Equivalently the physical field at an event is $\sqrt\rho\phi_i$ and integration weight is $1/\rho$. Thus the smeared commutator uses exactly the normalization of the retarded response. Use stationarity in the preparation frame, and product states over clusters conditional on the sample. Conditional cluster covariances may depend on the marks. Assume the preparation is independent of where the probe is placed. When f has time support of width T less than D, restrict to clusters whose two flight times both exceed T. At most one cluster entry can then be in the support. Integrating the translated cluster origin, each diagonal entry multiplies the same $\int f^2\,d^4x$. The clusters discarded in this lower bound have nonnegative total quadratic forms. The immigrant intensity is $\rho/3$. Consequently
$$
\mathbb E\,\mathrm{Var}\,\Phi(f)
\ \ge\ \frac{D^2}{2\sqrt2}(1-T^2/D^2)^2\int f^2\,d^4x.
$$
This bound survives classically mixed product preparations by the conditional variance identity. It holds for every mass, independent of how b is assigned on long flights. For $f=(\Box+m^2)h$ with compact smooth h, the free field equation gives zero smeared operator in every free Klein–Gordon state. These two predictions differ even for probes contained entirely in the interval where the retarded mean is exact.

## Reading the discrepancy

Take the real standing wave $\sqrt2\cos(px_1)$, $p=\pi$, spatially averaged per unit volume as the large-window limit. For the covariance use a temporal profile f of unit squared norm over $[0,1]$. The two null directions are independent. For mass zero the positive part has diagonal $L(1,2,1)/4$ and real XZ entry $-L/4$. Its consecutive real entries vanish. With $C(u)=\int_0^{1-u} f(t+u)f(t)dt$ the predicted variance is
$$
V_+(f)=\frac L3\left[1-\frac{1}{p^2D^4}\int_0^1C(u)\left(\frac{\sin(pu)}p-u\cos(pu)\right)du\right].
$$
Indeed the XZ cross term averages $C(r+s)\operatorname{sinc}(pr)\operatorname{sinc}(ps)$ over two independent densities $2r/D^2$. At fixed $u=r+s$ one integrates $\sin(pr)\sin(p(u-r))$ over r from zero to u. The script checks both forms. The corresponding vacuum prediction is $|\int f(t)e^{ipt}dt|^2/(2p)$. The consecutive commutator term instead integrates one flight with the weight $2a/3$, giving $\sin(pu)/p$ on the full probe window.

Use $h=\sin^4(\pi t)$ on the window and zero outside, $n=h''+p^2h$. Independently normalize each displayed profile. The smeared commutator coefficient for h and its derivative is .088764392085 by both calculations. The variance gate fails in all nine comparisons.

|Profile|Free vacuum|D=2|D=4|D=8|
|---|---:|---:|---:|---:|
|h|.067100|1.41413|5.65683|22.62741|
|n|0|1.41405|5.65681|22.62741|
|h+.1n|.007268|1.41387|5.65677|22.62740|

These are numerical quadratures with 32 and 64 Gauss–Legendre nodes, not observations. Width, direction, wave number and timing of the test are supplied. The argument tests intrinsic quantum variance. Sampling error of a classical estimate of the mean retarded response is a different observable.

## Heat and a rival preparation

If an independent Hamiltonian $H=\omega(Q^2+P^2)/2$ is supplied, the Gibbs state at $z=e^{-\beta\omega}$ multiplies the real covariance of the positive part by $(1+z)/(1-z)$, and leaves the commutator fixed. The occupation is $n=z/(1-z)$, energy $\omega(n+1/2)$, entropy $-\log(1-z)-n\log z$ and free energy $\omega/2+\log(1-z)/\beta$. At z=0, 1/4, 1/2 the respective variance factors are 1, 5/3, 3 and entropies are 0, .74978, 1.38629. L fixes a commutator scale. No frequency, temperature, conserved total stress or thermal arrow follows from it. Counting one canonical pair per cluster in a spacetime region is insufficient to infer a spatial density of simultaneously available species.

The strongest caveat is a state correlating distinct clusters. Take two oscillator planes with the same local covariance $5I/6$ and cross block $\pm\mathrm{diag}(2/3,-2/3)$. Both choices are positive quantum states verified in the script. They have identical commutators, local energies and local entropies. The variance of $(Q_1+Q_2)/\sqrt2$ changes between 1/6 and 3/2, with the opposite change for the summed P. Thus the product lower bound is scoped. A joint quadrature measurement can distinguish these preparations. The resource is shared entanglement.

A further necessary condition controls even correlated preparations. Write $v_i=f(x_i)/\sqrt\rho$. Testing uncertainty against the vector $\Delta v$ gives $v^TVv\ge\|\Delta v\|^2/(4\|V\|)$ when $\Delta v\ne0$, where the norm is the spectral norm. On isolated flights the squared norms of the columns of $\Delta$ are $a^2+b^2,2a^2,a^2+b^2$. If $\|V\|\le B$ uniformly over samples, the same translation argument gives the lower bound $(1-T^2/D^2)^2 a^2\int f^2/(3B)$. This applies directly to finite windows containing all clusters touching the support, with a bound independent of the window and density. Evading this second obstruction requires loss of uniform operator control, which need not imply divergent energy at every site. The existence of an unrestricted correlated continuum limit is open.

All durations and lengths for these readings come from the preparation and test apparatus. A fundamental metric producing the same records remains allowed.

## Constructive follow-up after the product test

A finite family of probes can evade the uniform-norm bound. The following construction is adversarial. It supplies the desired continuum covariance as data, together with a shared preparation over clusters. No new numerical scores are used. The lead investigator independently tests a related correction on compressed commutators in [the port study](ports.md).

Fix k linearly independent, real, compactly supported smooth profiles in a common temporal window narrower than D. Hold D, mass and pilot parameters fixed. Keep all sampled clusters intersecting the supports, including their partners. Let F have those profiles as columns sampled with weights $1/\sqrt\rho$, and $H=F^TF$. As $\rho\to\infty$, H converges to the continuum Gram matrix, positive definite by hypothesis. Also $F^T\Delta F\to\Delta_*$, the free smeared commutator by the mean response identity. Both convergences are in probability by Poisson averaging over clusters. The entries are finite-variance cluster sums because $\|\Delta\|$ is uniformly bounded by some C for fixed parameters. In particular the pilot Laguerre marks admit the fixed-x bound stated in the parent study. One can also use $|L_n^1(x)|/(n+1)\le e^x$ from the integral of $e^{-t}t^{n+1}J_1(2\sqrt{xt})/\sqrt{xt}$ divided by $(n+1)!$, which evaluates to $e^{-x}L_n^1(x)/(n+1)$ by the Bessel series.

Supply a target $V_*+i\Delta_*/2\succeq0$ on this finite family. Form the corrected matrix
$$
W_F=V_*+i\Delta_*/2+[i(F^T\Delta F-\Delta_*)]_+ + \epsilon H .
$$
The positive part of an imaginary skew matrix has transpose difference equal to that matrix by spectral pairing. Thus $W_F-W_F^T=iF^T\Delta F$, $W_F\succeq\epsilon H$, and $W_F$ converges to the chosen target as $\epsilon\to0$. This works with singular targets, including null profiles.

On the high-probability event of a well-conditioned Gram matrix, use the orthonormal columns $E=FH^{-1/2}$ and any real orthonormal complement R. In this basis put $A=H^{-1/2} W_F H^{-1/2}$, $B=i E^T\Delta R/2$, and choose the full state
$$
W=
\begin{pmatrix}
A&B\\
B^\dagger& C I/2 + i R^T\Delta R/2 + B^\dagger B/\epsilon
\end{pmatrix}.
$$
Since $A\succeq\epsilon I$, its Schur complement is nonnegative. The last correction is real symmetric. Thus the exact sampled commutator is preserved, and its compression to F gives the requested $W_F$. This realizes a Gaussian state on the possibly degenerate field algebra, allowing central classical fluctuations. The exceptional ill-conditioned samples can use the original positive part.

If N is the retained site count, the added complement cost in trace is at most $k C^2/(4\epsilon)$. Taking $\epsilon=N^{-1/2}$ in fixed units gives vanishing extra trace **per site** with k fixed, while the largest covariance eigenvalue may grow as $\sqrt N$. The bounded background $CI/2$ is itself a supplied mixed preparation. Neither this trace proxy nor a finite-probe fit fixes energy without a Hamiltonian. The construction depends on the test profiles and on the full sample. A single preparation selected by local dynamics, independent of all later choices of probes, remains unproved.
