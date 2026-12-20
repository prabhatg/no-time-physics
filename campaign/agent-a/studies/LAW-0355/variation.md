# Which geometric response is fixed by the same action as charge?

[Study](README.md) · [Protocol](protocol.md) · [Finite proof](Variation.lean) · [Exact search](gates.py) · [Link evaluator](network.py) · [Sampling](stress.py) · [Mixed derivative](response.py)

## 1. A finite experiment with a controllable loop

Prepare marked cells in a supplied flat 3+1 chart. In each, two external tips bracket every interior point. They can be placed sufficiently far to the past and future. For exactly two incomparable interior points keep the two paths 01,13 and 02,23, where 0 and 3 are tips. Their ordering into arms is supplied by labels independent of shape. Other occupancies and comparable points give no holonomy-dependent action. The tips, the partition, the exclusion of intercell links, the gates and the given holonomy are physical inputs. On an active cell the action uses only a marked order and transports. Measurement of a shape derivative requires a population of such orders.

Use complex scalars with Euclidean inverse covariance $M=3I-A_U$. The block on a directed edge ij is $-U_{ij}$ mapping the head frame to the tail. Include its adjoint on ji. Each vertex has degree two, so the quadratic form is a sum of nonnegative edge differences squared plus the site norm. In particular $M\ge I$. With the same scalar measure at every holonomy, integrate the matter field. Relative to trivial transport its negative log partition function is
$$
\Gamma=\log\det M(U)-\log\det M(1)
=\sum_a\log[(47-2\cos\phi_a)/45].
$$
On fixing a spanning tree, the last link carries the loop eigenphases. In each eigenchannel the diagonal term contributes 81, the four edge transpositions −36, two disjoint matchings +2 and the two cycles $-2\cos\phi_a$. This subtraction discards every phase-independent volume term. It cannot predict absolute vacuum energy. A scalar basis change accompanied by its Jacobian leaves the integral unchanged. Changing the number of independent sites, their incidence or the population of active cells generally changes the experiment.

For U(1), $\phi=A_{01}+A_{13}-A_{02}-A_{23}$, $j=\partial_\phi\Gamma=2\sin\phi/(47-2\cos\phi)$. The four currents are $(j,j,-j,-j)$. For any finite network the local gauge change is $\delta A_{ij}=f_i-f_j$, $\delta\arg z_i=f_i$. Pairing against every f gives
$$
\sum_{\rm out}J-\sum_{\rm in}J=-\partial_{\arg z_i} S.
$$
The right side vanishes on shell or for the integrated gauge-invariant functional. With fixed boundary frames only interior test functions are allowed. Summing over a region leaves the cut flux. Here the two tips can transform and their divergences vanish too. This argument applies to arbitrary oriented finite edges including parallel edges. For general graphs positivity of the Gaussian must be imposed separately. [Lean](Variation.log) checks the finite test-function argument given differentiability and invariance, the sourced version, the interior restriction, subtraction, loop phase and derivative. The Gaussian integral and non-Abelian argument are analytical.

For color, let $G=M^{-1}$, $C=U_{ij}G_{ji}$. The left derivative along $e^{i\epsilon T}U$ pairs T with the traceless part of $i(C^\dagger-C)$. At the head subtract $U^\dagger J U$. Before integrating, use $zz^\dagger$ in place of G and include the matter variation. [Numerical checks](network.log) use 64 frame draws for each group, repeated across sizes, with eigenphases $\pi/2$ and $(1,-.6,-.4)\pi/2$ respectively. Integrated and sourced residuals pass $10^{-10}$, finite differences pass $10^{-9}$. Dropping transport in color leaves at least .0326. The smallest off-shell divergence exceeds .63. A topology change uses the same frames and flux control on retained or newly activated arms, extending missing edges by zero. Inserting the second spacelike point changes j by $2/47$ at π/2. Removing it changes j by $-2/47$. Phase differentiation commutes with this finite difference. These are equilibrium responses. There is no assertion of a retarded force, unitary evolution or positive Lorentzian spectrum.

## 2. Two independent geometric sources

Take a Poisson population of mean one per cell. Alternatively condition on N events in N cells as in the simulation. Given occupancy two, let r denote spatial separation in unit cube coordinates. The density of the vector difference is the product of three triangular densities. Expanding that product on the positive octant of the sphere, integrating monomials and multiplying by eight gives
$$
f(r)=4\pi r^2-6\pi r^3+8r^4-r^5,\qquad 0<r<1.
$$
For example the octant integrals of $1,n_x,n_xn_y,n_xn_yn_z$ on the unit sphere are $\pi/2,\pi/4,1/3,1/8$. Stretch proper time by $e^{3u}$ and each spatial length by $e^{-u}$, keeping volume fixed. The gate becomes $|\Delta t|<r e^{-4u}$ in the original coordinates. For $r>1$ the zero-strain gate already passes and its first derivative vanishes. Integrating the independent time difference gives
$$
p=1-\int_0^1 f(r)(1-r)^2 dr=.8250421496,\quad
p'=-8\int_0^1 f(r)r(1-r) dr=-29/21,\quad \eta=p'/p=-1.673796159 .
$$
This is an active metric or apparatus change at a fixed reference cell. A passive coordinate transformation of the cell, metric and point density together would preserve the records. For a generic fixed finite sample the order does not change in a neighborhood of zero and the pathwise derivative is zero. Differentiating the population instead counts crossings of the null boundary.

Write I for activation including occupancy and q for the probability of occupancy two. For log proper volume at fixed shape and intensity, Poisson differentiation of the local mean gives $E[(n-1) I\Gamma]=qp\Gamma$. The shape derivative gives $qp'\Gamma$. Compare
$$
w=I\Gamma,\qquad h=\eta I\Gamma,\qquad
h_b=-8\Gamma\,1_{n=2}\,r(1-r)_+ .
$$
Here h uses the score of the binary order record on activation. The alternative integrates out the times with the *spatial coordinates supplied*. It has the same expectation. A separate deletion response is
$$
w_D=\kappa\Gamma (2I-1_{n=3}\,\#\{\text{incomparable pairs}\}).
$$
At Poisson mean one take $\kappa=1$. Only deleting from occupancy two or three affects the cost. This is an elementary instance of the [Poisson insertion identity](https://www.math.kit.edu/stoch/~last/seite/lehrbuch_poissonp/media/lastpenrose2017.pdf). At fixed total take $\kappa=(N-1)/N$ since $3P_3/P_2=(N-2)/(N-1)$ for the binomial occupancy. This normalizes the **mean**, without equating variances.

**Zero mode.** Conditioned on the total, changing one log cell weight gives the score $n_i-1$ at equal weights. Paired with that cell's action it gives the local derivative above with $q=(1-1/N)^{N-1}/2$. Paired with the entire action, the other cells give exactly the compensating expectation by exchangeability and fixed count. A uniform volume rescaling at fixed N cannot be measured this way. Our w is the local score, or a Poissonized volume response, never the global fixed-N derivative. Shape can be varied without changing occupancy. The obstruction below uses shape alone.

Use mixed components in signature (+−−−) with the convention that the diagonal entries multiply log coordinate stretches in the action variation. For spatially symmetric response $T^\mu{}_\nu=\mathrm{diag}(e,t,t,t)$, the log-volume and fixed-volume shape contractions give
$$
w=(e+3t)/4,\qquad h=3(e-t),\qquad e=w+h/4,\quad t=w-h/12 .
$$
In stress terminology t is minus pressure. This assigns two responses to an effective tensor. No local gravitational coupling has been derived. Holding the frame, density, cell interfaces or phase controls fixed can hide their work.

## 3. A compact response obstruction independent of the estimator

**Exploratory result after the design freeze.** Give one marked cell a phase perturbation. Suppose the change in the mean material tensor is compact in spacetime and its integrated contractions reproduce the equilibrium derivatives above. Permit arbitrary fluxes, off-diagonal stress, internal support and spreading over finitely many sites. Define $Q_\nu=\partial_\mu T^\mu{}_\nu$. If the only exchange is a scalar, $Q=d\rho$, then its curl is zero. For each spatial axis i,
$$
\boxed{\displaystyle
\int x^0 x^i(\partial_i Q_0-\partial_0 Q_i)\,d^4x
=\int (T^0{}_0-T^i{}_i)\,d^4x .}
$$
Apply the derivatives twice to the test polynomial. Terms involving two derivatives along one direction or along another axis vanish. Cut off the polynomial outside a neighborhood of the full support. The same proof works for backward lattice divergences with forward differences on the test. The lattice test is **unwrapped**, including the two-cell derivative halo. A coordinate polynomial is not periodic. This is separate from the Fourier diagnostic below. For unequal spatial components sum the three equalities. A nonzero shape contraction rules out a scalar in at least one plane.

[Lean](Variation.lean) proves the finite pairing identity for arbitrary finite support after projection onto the time and one space axis. Its entries a,b,c,d are $T^0{}_0,T^i{}_0,T^0{}_i,T^i{}_i$. The hypotheses of completion are weak closure on all test functions. Compensation fixes the missing integrated difference including arbitrary added fluxes. [Z3](gates.log) directly differentiates the support on 2, 3 and 5 site squares with unconstrained real entries. It excludes every closed repair with integrated difference one and admits nonzero conserved improvements. Dropping the halo admits spurious solutions. Equal integrated components alone do not imply closure.

**The current calibrates the missing response.** Let $J=qpj$ be the population current on the selected arm, measurable as a phase derivative. A strain-independent current gain cancels from this logarithmic sensitivity. With identical mixed derivative calibration, the shape derivative of current gives the phase derivative of the integrated stress difference for any one axis in the cubic experiment,
$$
\frac{1}{J}\frac{d}{d\phi}\int (T^0{}_0-T^i{}_i)\,d^4x
=\frac{\partial_u J}{3J}
=\frac{p'}{3p}=-0.557932053\ldots .
$$
Here the integral refers to the localized phase-dependent contribution, removed by setting that phase to zero. The ratio is defined for $J\ne0$. A phase-independent counterterm drops out. Directly varying the population cost in [response.py](response.py) gives −.55793172 and −.55793196 at steps .002 and .001. At π/2 in the Poisson experiment, $J=.00645779$ and the integrated difference relative to zero phase is −.00368191 per axis. Under phase reversal the current changes sign and the cost is unchanged. At π the current vanishes but the cost is larger. A single current reading does not measure energy.

**Interpretation.** A finite local redistribution preserving the calibrated shape response cannot turn its exchange into a scalar gradient. A compact added sector must supply the opposite integrated difference for closure. This includes external gauge-field work or supporting material if those are dynamical. The conclusion does not require a unique stochastic stress estimator. Even a distributional mean tested with a local phase change faces this condition. In a homogeneous population without the localized intervention the mean divergence vanishes trivially. A noncompact response, a boundary flux, a change to the source law or an independently coupled apparatus can evade the condition. The imposed holonomy and fixed cell boundaries already provide plausible external sources. This is no violation of a fundamental conservation law. It is a failure of the isolated matter interpretation.
