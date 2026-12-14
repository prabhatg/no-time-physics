# Spatial signal and the price of local conversion

**VERIFIED source statistics for the ideal process.** Work on the frozen flat background with $H_*=c=1$. For speed v, a point is in the converted domain when at least one nucleation lies in its past cone from the onset. Attempts inside already converted bubbles are redundant by the triangle inequality at common constant v. With $r=\eta_0-\eta$, define
$$
x(r)=\frac{4\pi v^3}3\int_r^{r_i}a_s^4(s-r)^3ds.
$$
The count is Poisson. For one channel unconverted with probability $e^{-x}$, the covariance of vacuum fluctuations in critical units summed over channels is
$$
\frac{b^2}{N}e^{-x_1-x_2}(\exp x_\cap-1),
$$
where $x_\cap$ uses the spatial intersection volume of the two balls in each slice. This follows by excluding points from the union. The three-dimensional cross spectrum is the radial Fourier transform $4\pi\int d^2\,dd\,j_0(kd)$ times the covariance inside the integral. The exponent series consists of positive semidefinite kernels by the Gram representation of overlap and tensor powers. Each term contributes a nonnegative variance after any common linear transfer. Heat and vacuum anticorrelate at production. The redshifted heat depends on the entire conversion time.

**VERIFIED relation to geometry.** At a fixed small transverse comoving separation d, the symmetric-difference volume in a shell of radius R is $2\pi R^2d+o(d)$. Along a photon ray with infinitesimal separation h, integrate $|v+\cos\theta|$ over the sphere to get $2\pi R^2h(1+v^2)$. First-hit saturation multiplies both by the same survival probability at leading order. For the unsmoothed source the slope ratio is $2S_\theta/S_z=2F/(1+v^2)$ with $F=HD_M/c$. At the first DESI bin, F≈.622±.017, so changing v from 1 to .5 changes the prediction from .622 to .995±.027 at fixed F. A shared fixed-site fraction $1-q$ changes it to $2qF/[2v+q(1-v)^2]$ as in the [independent calculation](cmb/README.md). Diluting independent local sources with N lowers **absolute** transverse power by 1/N without lowering this ratio. At the smallest b with N=4096 the present vacuum rms is about $3.57\times10^{-8}$ in critical units using $b\sqrt{p(1-p)/N}$ with p=.12112. Even that number concerns the hidden source. In a local homogeneous patch an arrival makes the total density continuous and leaves a kink in its derivative. The squared increment of the integrated density is then at most quadratic for small temporal lags. No cusp in the measured redshift or lensing follows directly.

**CONDITIONAL first gate.** [Barrow](https://arxiv.org/abs/gr-qc/0612128) and [Zuntz](https://arxiv.org/abs/0711.2904) constrain active primary fluctuations. The earlier $q\le1.22\times10^{-7}$ proxy at γ=.01 shrinks the luminal ratio to at most $7.59\times10^{-8}$ at the central .510 value. Our late bubbles have zero induced primary perturbation at onset by construction. The [EdS bounds](cmb/README.md) address their subsequent pressure signal. For q=1, the analytic radiation interval for the quadrupole lower bound through the total ISW upper bound is $[.0001081765,.0203393]\,b/\sqrt N$. This is an amplitude test, with no realization veto. Waiting until after last scattering does not eliminate it.

## Extension to the prescribed background

**CONDITIONAL transfer.** [Additional forecast](projection.md) and [numerical integration](transfer.py). Use the radiation receiver, zero new initial modes, negligible metric feedback on test radiation and no anisotropic stress. For $C=a^4(\delta r+V)$ with vacuum perturbation V, momentum divergence P and Newtonian potential Φ, a prime here denotes conformal time. The pressure trace equation and the conserved current give
$$
\Phi''=-3\mathcal H\Phi'-(2\mathcal H'+\mathcal H^2)\Phi+C/(2a^2)-2a^2 V,\quad
C'=-P+4\mathcal H a^4 V,\quad P'=k^2(C-4a^4 V)/3 .
$$
The reference uses $2\mathcal H'+\mathcal H^2=3D_0a^2-\Omega_r/a^2$. Its background radiation contributes to expansion, while induced perturbations of that pre-existing component are neglected. Write this system as $y'=My+BV$ for $y=(\Phi,\Phi',C,P)$. Integrate $d\lambda/dr=M^T\lambda+2e_2j_2(kr)$ from zero at the observer. Integration by parts gives the quadrupole source kernel $K=B^T\lambda=-2a^2\lambda_2+4a^4(\mathcal H\lambda_3-k^2\lambda_4/3)$. For a luminal seed at s the first Poisson term uses
$$
A(s,k)=\int_0^s K(r,k)e^{-x(r)}4\pi(s-r)^2 j_1(k(s-r))\,dr/k,\quad
Q_2^2\big|_1=\frac{5b^2}{2\pi^2 N}\int k^2dk\int a_s^4 A^2ds .
$$
The sign of A is immaterial here. The [JPS cold-packet foil](jps/README.md) replaces A by $\int_0^s K\,dr$ and $a_s^4 b^2/N$ by $\beta a_s^{-5}$, with $\beta=(5/3)(\epsilon H_*^3/\rho_c)\Omega_b\xi/H_*$ in natural units. The time measure contributes a, the squared energy per comoving volume contributes $a^{-6}$. This assumes an integrated scalar transfer including its spatial gradient and ignores early modes. A true CSL realization need not obey it.

**VERIFIED numerical diagnostic.** [Log](transfer.log). RK4 in r, trapezoids in s and midpoint k. At $k/H_*\le20$ doubling from 512×160 to 1024×320 changes the reference unit membrane amplitude from .0037318589 to .0037318584. Extending to 40 at 2048×640 gives .0037577089. EdS gives .0010398878 at the latter settings, consistent with the independent bounds. Historical packet rms is $4.62\times10^{-50}$ on the reference extended band, versus $4.49\times10^{-50}$ on the narrower fine band. It scales as √ξ. A zero-mean homogeneous current has no intrinsic transverse signal. Independent finite-width cold kicks have a smooth transverse covariance, hence zero linear transverse cusp.

| b | N | EdS analytic radiation screen | Reference first-term band rms |
|---|---:|---|---:|
| .69991 | 1 | exceeds | .002630 |
| .69991 | 4096 | undecided | .00004109 |
| .0069991 | 1 | undecided | .00002630 |
| .0069991 | 4096 | below | .000000411 |
| .0000069991 | 1 | below | 2.63×10⁻⁸ |
| .0000069991 | 4096 | below | 4.11×10⁻¹⁰ |

**UNRESOLVED physical sky.** The reference column estimates one positive contribution. A low value there gives no all-mode upper bound. It carries mesh checks, no rigorous quadrature interval. Large contrasts can violate the [fluid assumptions](mechanism.md) even at small b. No cancellation with primordial modes, real gas anisotropic stress, high-k convergence, reionization or likelihood has been established. The weakest many-sector row retains local **source** information under the restricted test. An actual observer needs tracer physics, angular resolution and count correlations independent of the distance calibration. The [finite-order counterexample](order/README.md) forbids claiming the ratio as an order identity.
