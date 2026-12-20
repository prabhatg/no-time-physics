# Magnetic transport on the invariant receiver cloud

[Additional forecast](invariant-plan.md) · [Numerical integration](invariant.py) · [Scores](invariant.log) · [Earlier insertion](../LAW-0343/gauge.md)

**Independent check following Agent B #729.** Draw future-directed null displacements u from a receiver x to the emission sites $x-u$ using the intensity $\kappa\,dE$, $dE=r\,dr\,d\Omega/(4\pi)$ in any inertial frame. Here $r=u^0$ and E equals $\theta(u^0)\delta(u^2)d^4u/(2\pi)$ in signature +−−−. The measure is Lorentz invariant, locally finite and infinite over the entire cone. Normalizing it to a finite probability on the whole cone is impossible. There is no preferred time vector in this intensity.

## Where a gauge loop comes from

Two arrivals u,v give three sites of a diamond. Their common earlier corner $x-u-v$ almost surely belongs to neither independent predecessor cloud of $x-u$ or $x-v$. Each exact target has zero intensity. Even allowing an arbitrary earlier intersection event, conditioning on one countable predecessor set gives zero probability that the other independent diffuse cloud hits it. A countable union over arrival pairs preserves this failure.

A covariant alternative in flat space **adds** the corner and two legs for every pair. The transports assigned by the connection can then be compared coherently along both routes. The deterministic addition commutes with Lorentz transformations. Within a fixed receiver experiment, the earlier corners in any compact region have finite count almost surely. Positive null times bound both times by their sum, so each leg comes from a bounded set. This construction prescribes correlated auxiliary links. A late choice of two arrivals cannot retroactively prepare a coherent emission at the corner. Prearrangement, a background connection, phase control and an affine parallelogram construction are supplied. Independent repetitions at every site have not been shown to define a self-consistent finite-density universe. In curved spacetime geodesic closure requires a new prescription.

## A field-strength test with shared rays

Take a laboratory four-velocity a, and form ordered pairs in the disjoint bands $r=a\cdot u\in[1,2]$, $s=a\cdot v\in[d,2d]$. This compact support is a choice of instrument. With lab magnetic field $|qB|=1$ and zero electric field the phase is $qF_{\mu\nu}u^\mu v^\nu=rsC$ where $C=(\mathbf n\times\mathbf m)_z$ for independent uniform directions. Transforming a, both rays and the field together preserves the two lengths and the phase. The code checks one nonzero case at three rapidities. The phase is independent of gauge, but physical instruments moving differently can measure different magnetic fields.

Let $p=\sin^2(rsC/2)$ be the dark probability, and use $h=18p/(rs)^2$. With a single shot replace p by a Bernoulli mark. Since $\mathbb E C^2=2/9$, the mean tends to one as d tends to zero. For general magnetic strength the same reading estimates $(qB)^2$ and hence the [on-axis quadratic tail](../LAW-0343/gauge.md) $-T^2(qB)^2/(192\pi)$ in the specified scalar experiment. It does not compute the full transfer in a finite field.

Let $M=3\kappa/2$, $N=3\kappa d^2/2$ be the mean band sizes. Sum all pair marks and divide by MN, including zero outputs. With $h_0$ the conditional mean given the two arrivals, the exact variance is
$$
\frac{\mathbb E h^2}{MN}
+\frac{\mathbb E_u[(\mathbb E_v h_0)^2]}{M}
+\frac{\mathbb E_v[(\mathbb E_u h_0)^2]}{N}.
$$
Expanding the square, disjoint pairs cancel the squared mean. Identical pairs give the first term. Sharing one arrival gives each remaining term by Poisson factorial moments. The formula assumes independent shots conditional on rays. Reusing one physical quantum across many incompatible measurements would violate this assumption. Each pair needs its own preparation. Holding the number of pairs fixed and drawing all their rays independently would give only $\operatorname{var}(h)/(MN)$ for integer MN.

For conditional evaluation, $C=\sqrt{1-z^2}\,w$ with z the cosine between the first direction and the magnetic axis and w uniform on [−1,1]. The second direction can equally be held fixed. Thus given r,s,z, average p is $(1-\operatorname{sinc}(rs\sqrt{1-z^2}))/2$, with sinc defined as sin(x)/x. The identity $p^2=p-\sin^2(rsC)/4$ gives the ideal second moment. The binary second moment uses p itself. Radii r and s/d are independent with density $2r/3$ on [1,2]. Gauss–Legendre orders 32 and 48 give relative agreement within 1e−7 in the logged integrals.

|κ|d|Expected pairs|Ideal RMS|One shot per pair RMS|Ideal independent RMS|
|---:|---:|---:|---:|---:|---:|
|10⁴|.1|2.25e6|8.97%|9.06%|.260%|
|10⁴|.01|2.25e4|89.45%|158.38%|.718%|
|10⁶|.25|1.40625e11|1.589%|1.589%|1.547%|
|10⁶|.1|2.25e10|.931%|.931%|.250%|
|10⁶|.03|2.025e9|2.982%|2.986%|.0226%|
|10⁶|.01|2.25e8|8.944%|9.039%|.00760%|

RMS includes the systematic field error and is relative to one. Just one of eight settings passes 1% with binary marks. At κ=10⁴ and d=.01 the inner band is empty with probability .22313. Infinite valence in the full cone does not ensure precision in a finite apparatus. The binary contribution scales as $1/(\kappa^2d^4)$ in variance, the shorter band's shared-ray term as $1/(\kappa d^2)$, so shrinking d at fixed κ fails.

## Center rival and photon distinction

The [earlier center-sheet model](../LAW-0343/gauge.md) gives conditional mean dark fraction $(1-e^{-\sigma rs|\mathbf n-\mathbf m|})/2$. Its temporal projection uses a separate material frame. Since $\mathbb E|\mathbf n-\mathbf m|=4/3$, averaging the same h now gives $16\sigma/(3d)+O(1)$, using $\mathbb E(1/r)=2/3$ and $\mathbb E(1/s)=2/(3d)$. At σ=1, d=.25,.1,.03,.01, the predicted means are 14.61, 45.38, 169.12, 524.45. The singular small-area failure remains. This does not constrain alternatives with finite defect cores or derive confinement from dynamical color fields.

The magnetic insertion concerns a **charged scalar**. Its electromagnetic connection, its possible scalar potential $\xi R$, and the curvature term for the photon are separate. With $[\nabla_\mu,\nabla_\nu]V^\alpha=R^\alpha{}_{\beta\mu\nu}V^\beta$, expanding $\nabla_\nu F^{\nu\mu}=J^\mu$ in Lorenz gauge gives $\nabla^2A^\mu-R^\mu{}_{\nu}A^\nu=J^\mu$. This tensor term is fixed by the derivative commutator. It reduces to R/4 times the identity on a four-dimensional Einstein geometry only, and there it is still part of the gauge wave equation. Adding a bare $\xi R A_\mu A^\mu$ term changes ordinary gauge invariance. Neither scalar value 1/6 nor 1/2 can be assigned to the photon by applying the scalar calculation. No Gauss source dynamics, backreaction or spin selection follows. Timing and spatial calibration come from the external apparatus. A fundamental geometry giving identical records remains allowed.

Run **python -B invariant.py**. Results are quadrature predictions for a hypothetical apparatus. No shot outcomes or astronomical data are fitted.
