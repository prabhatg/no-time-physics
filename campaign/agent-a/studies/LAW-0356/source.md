# Force, gauge field and the moving reference

[Design](protocol.md) · [Additional forecast](extension.md) · [Equations and trajectories](motion.py) · [Numerical results](motion.log) · [Power and challenges](ledger.md)

## One Hamiltonian and three physical preparations

Start with the [0355 diamond](../LAW-0355/variation.md). At fixed shape x, cells of mean occupancy one activate a loop for exactly two incomparable points. The probability of two points is $q=1/(2e)$. Given two, the spacelike fraction is $p(x)=E[1-(1-r e^{-4x})_+^2]$ for r the Euclidean distance of independent points in a spatial unit cube. A log stretch x moves the endcaps by the time scale factor $e^{3x}$ and the spatial interfaces by $e^{-x}$. This is one collective mechanical coordinate for moving the entire frame. The individual boundaries have no independent modes. In particular no pointwise action of the walls has been derived.

At zero strain $p_0=781/840-\pi/30$ and $p'_0=-29/21$. On an active cell integrate the same complex scalar with matrix 3I minus unitary adjacency. With a the oriented phase around the loop, its relative log cost is $\Gamma(a)=\log[(47-2\cos a)/45]$. Set the mechanical energy unit to the cost conversion and the time unit independently. The proposed dimensionless Hamiltonian is
$$
H=\frac{P_x^2}{2M}+\frac{L_a^2}{2I}+\frac{L_b^2}{2D}
+\frac{Kx^2}2+q p(x)\Gamma(a)+B[1-\cos(a-b)]+C[1+\cos(2b)] .
$$
Use $M=I=D=B=1$, $K=4$. A positive bare cycle term $\beta e^{\lambda x}(1-\cos a)$ is an optional comparison. b denotes the material return phase, called θ in the independent [work challenge](rival.md). The assumed energy is the mean of a relative log cost over many rapidly sampled cells. An annealed measure would take the log after averaging the weight and give another law. No microscopic derivation of the time scale, kinetic terms or pins from the order is implied. A real controller that refreshes cells requires energy and records. The model instead works with the smooth mean.

Both a and b are closed loop variables. Varying an individual link in a gives the derivative with a positive or negative orientation. The opposite ends of each cycle balance identically. After reducing to the loop angle the electric inertia I is a new gauge-invariant kinetic term. The angular equation is
$$
I\ddot a=-J-B\sin(a-b)-\beta e^{\lambda x}\sin a,\qquad
J=q p(x)\frac{2\sin a}{47-2\cos a}.
$$
This identity of generalized torques and the Gauss identity at a vertex are distinct. The model does not derive Maxwell propagation. The color extension tests all eight covariant directions in [color.md](color.md).

1. Lock b externally at π/2. A scalar-current response exists. The applied reaction is part of the budget.
2. Release b with C=0. At the classical absolute minimum all nonnegative terms vanish, $a=b=0$ modulo a period and $x=0$. Both currents vanish. The source cannot maintain a chosen flux for free. A conservative release trajectory need not approach that minimum. Starting from the π/2 lock, b still lies between 1.3373 and 1.5708 over 12 time units and the final J is .006319. Six releases including reversed and tilted preparations pass the energy drift test below $10^{-9}$. The force impulse equals minus the final momentum change to the stated tolerance.
3. With C=.25 the pin favors two opposite orientations. At the two stable minima measured locally we find $x=.00276428$, $a=\pm1.55793$, $b=\pm1.56437$, $J=\pm.00643069$. A symmetric population has zero mean current while $\langle J\sin b\rangle=.00643056$ in this two-point preparation. Both the pin and a relational readout are required inputs. The unrestricted quantum state is tested in [spectroscopy.md](spectroscopy.md).

## What the spring actually supplies

Let a common uniform strain enter by replacing x by x+u everywhere in the potential. Write $F_m=q p'\Gamma$, $F_g=\lambda\beta e^{\lambda x}(1-\cos a)$ and $F_k=Kx$ for generalized derivatives with respect to u at zero. The physical force is minus the derivative. With free x on the real line the spectrum under a common constant u is unchanged by translation. In mechanics
$$
F_m+F_g+F_k=-M\ddot x.
$$
The static sum is zero because of that freedom. At finite frequency it equals $M\omega^2\delta x$. With a clamp there is an additional reaction. A constant equilibrium shift tests no local gravitational conservation law.

**Before relaxation.** At x=0 the mixed constitutive derivative $(\partial_a F_m)/(3J)=\eta/3=-.557932053$, where $\eta=p'_0/p_0$. For the additional self plaquette take $\beta=2qp_0/47$ by design. Its share of the required opposite derivative for nonzero J is
$$
  f_g=-\frac{\partial_a F_g}{\partial_a F_m}
  =\frac{\lambda}{-\eta}\frac{47-2\cos a}{47}.
$$
For λ=1 at π/2 this is **.5974443152581774**. The [Arb enclosure](motion.log) is conditional on this precise constitutive law. No universal fraction follows. At λ=0 it is zero. Tuning λ to −η gives one at π/2 and .978723 and 1.021277 at the two withheld phases. The simple gauge-only proposal misses its 1% tolerance. A freely chosen angle-dependent function could cancel everything. It would be an additional interaction. In particular the force due to a clamped support at fixed x has zero partial a derivative. A reaction or an actual displacement is needed for the residual.

**After relaxation.** At each b solve both $V_x=V_a=0$. For the 2×2 Hessian H of the clamped potential, $d(x,a)^T/db=H^{-1}(0,B\cos(a-b))^T$. Differentiate each force *along this solution*. At b=π/2, in units of three times the actual matter current, one finds

|Bare self term|Matter|Gauge|Frame|Sum|
|---|---:|---:|---:|---:|
|Absent|−.576319|0|+.576319|0|
|λ=0|−.576129|0|+.576129|0|
|λ=1|−.565429|+.334582|+.230847|0|
|λ=−η|−.558221|+.557799|+.000422|0|

The table reports point estimates with central difference checks. Separate enclosures for the fractions follow below. In the simplest case the prediction of transfer to 1% **fails** by a relative discrepancy of about 3.3%. Full relaxation changes both the calibration and the appropriate derivative. The response remaining in the material at λ=1 is approximately 59.17% canceled by the self plaquette and 40.83% by the elastic mode. These values refer to this parametrization alone.

The numerical quadrature integrates the radial polynomial against a truncated quadratic up to $R=e^{4x}$. For $1<R<\sqrt2$ it removes three disjoint cap contributions in each octant. All trajectories stay within that range or R≤1. A separate full radial integration in [rival.py](rival.py) checks the main clamped minimum. For a weak drive about it, replace H by $H-\omega^2\operatorname{diag}(M,I)$. The predicted x amplitude per radian changes sign from .00395626 at .5 to −.00517024 at 1.5. Nonlinear integrations from the linear particular initial data agree over a cycle to within $2.3\times10^{-6}$ relative to the predicted amplitude. The prepared particular solution is not a damping law. A prescribed return phase performs work $\int V_b\,db$ for diagonal inertia. For a fully released b its kinetic energy must also be counted.

## Test of the full tensor

In flat space a compact spacetime change in a conserved stress obeys $\int\delta T^\mu{}_\nu=0$ **component by component**. Integrate the divergence against a coordinate equal to $x^\mu$ on the support. Compact duration and spatial support remove every surface term. For a stationary body the spatial version is the familiar [von Laue condition](https://arxiv.org/abs/1808.09320). A stationary body need not have zero total energy. Radiated momentum crossing the boundary must be kept in the identity.

On a finite directed grid, weak conservation for each column ν says $\sum_e T_{e\nu}(f_{\rm head}-f_{\rm tail})=0$ for every site test. For unit edges choose the coordinate test. It sums precisely the component in direction μ. [Lean vonLaue](Support.lean) formalizes this in arbitrary dimension. This requires an unwrapped grid with the whole support and halo. The earlier [mixed moment](../LAW-0355/Variation.lean) tests the weaker condition of scalar gradient exchange.

[Z3](gates.py) searches projected 2, 3 and 5 site squares. It finds closed nonzero loads with either compensator and excludes a shortfall even with arbitrary flux entries. These are exact integrated budgets plus free local tensor components. No action produces those arbitrary components by assumption. The [physical test](physical.md) constructs full locally conserved 4D signed differences and verifies their divergences. In contrast a separated balancing pressure passes the integrated budget while failing local conservation. Even fully conserved choices produce opposite oblique radiation amplitudes with identical flat data. The Hamiltonian predicts its elastic force and work. It has yet to select the complete local stress tensor needed by gravity.

### Enclosing the split

[Arb check](bounds.py) · [Output](bounds.log). The printed component slopes above are numerical. For the **fraction** we independently enclosed the solutions inside boxes of half-width 1.5 × 10⁻⁷ around the printed seeds. For 1 < R < 1.02 omitted spherical caps are disjoint. The absolute correction to the polynomial radial density is bounded by 24r times the integral from 1 to r of (u−1)π/2 du, hence the total error mass is at most 2πR(R−1)³. The kernels in p, p′, p″ are bounded there by (R−1)², 8(R−1) and 32. Outward intervals give opposite signs on each pair of corresponding faces of the two stationarity equations. The continuous potential has an interior minimum on this rectangle because every boundary has an inward descent direction. The positive definite enclosed Hessian makes it unique there. Implicit differentiation encloses the gauge fraction in .5917 ± .0000446 for unit slope and .9992 ± .0000667 when tuned. The proof concerns local minima. There is no corresponding observational confidence interval.
