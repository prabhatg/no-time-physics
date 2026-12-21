# Can a rotating source expose the predicted rank?

**No at the proposed coupling.** With 100 kg on the rotor, the largest signal on the grid is $1.68\times10^{-28}$ N m. One million live seconds give an optimistic thermal uncertainty of $8.78\times10^{-19}$ N m. The apparatus could test its own gravity subtraction. A null record would give essentially no information about the benchmark scalar or its rank.

[Design saved locally before evaluation](benchplan.md) · [Arb integrals](bench.py) · [Results](bench.log). Plan SHA-256 c444dc7a3ca39ea0ed03d42839b9760d68943252d3707847b5e7e3e4cbd430b8. The universal-charge and second harmonic loss checks were added after scoring. These are forecasts with assumed dimensions and material properties. Numerical enclosures describe rounding and integration error alone.

## An independently modulated source

Suspend two 5 g spheres at $x=\pm b$, $b=0.040$ m. Place Al, Ti or Si at the positive end and Pt at the negative end. At angle θ put a 50 kg W or Cu sphere at $(R\sin\theta,R\cos\theta)$ and a 50 kg Al sphere diametrically opposite, centred at the height of the pendulum. Repeat at R = 0.40 and 0.60 m with the same arms and phase encoder. The 50 kg Al sphere has radius 0.164 m. The closest centre spacing of 0.36 m exceeds the sum of source and target radii by over 0.18 m, available for vacuum walls, shielding and clearance. Specify inversion-symmetric supports and equal external thermal covers. Interchange source positions and independently reverse the test dipole in equal time blocks. Keep the component odd in both assignments at the first harmonic. Repeat with identical materials on both sides as a null.

Adopt the [0374 fixed ultraviolet strong-coupling response](../LAW-0374/force.md) with $d=10^{-6}$, $g_3=2/9$, and fixed low-energy α. Idealize each body as a uniform sphere. The code lists all mass numbers, atomic numbers and densities. Charge slopes for W, Cu and Al are 0.28891, 0.28738 and 0.28525. For an unscreened scalar, the exterior Yukawa interaction of nonoverlapping spheres is the point interaction times **both** spherical form factors, by radial integration of the Green function at each end. See [the extended-source calculation](../LAW-0374/bounds.md). Define

$$
F(x)=3(x\cosh x-\sinh x)/x^3,\quad F(0)=1,\qquad
Q_i=q_iF(a_i/\lambda)
$$

for radius $a_i$. Let $u_i=Q_i-Q_{\rm Pt}$ for the small spheres and $v_j=Q_j-Q_{\rm Al}$ for the large ones. Write $m=0.005$ kg, $M=50$ kg and $s^2=R^2+b^2-2Rb\sin\theta$. The first cosine coefficient of the torque about the suspension is

$$
H_\lambda=\frac{GMmbR}{\pi}\int_0^{2\pi}
\frac{\cos^2\theta}{s^3}(1+s/\lambda)e^{-s/\lambda}\,d\theta,\qquad
\tau_{ij}=2d^2 H_\lambda u_i v_j.
$$

The four force terms have signs given by the product of the two arm signs. Reversing one arm replaces $\sin\theta$ by $-\sin\theta$ inside s. The cosine projection integrates to the same H in both cases. This is a finite-arm calculation. The Newtonian fundamental cancels identically by inversion. The scalar fundamental also cancels for either identical pair. At the largest R and frequency, $\omega R/c\simeq2.0\times10^{-11}$. Motion is quasi-static. Changing modulation frequency here chiefly tests the instrument.

## The actual signals

The tables give first harmonic torque in units of $10^{-28}$ N m at R = 0.40 m. Each column label denotes a contrast against Al and each row a contrast against Pt.

|Target|W, long range|Cu, long range|W, λ = 0.10 m|Cu, λ = 0.10 m|
|---|---:|---:|---:|---:|
|Al|−1.139|−0.665|1.676|1.302|
|Ti|−0.675|−0.394|0.993|0.771|
|Si|−1.117|−0.652|1.636|1.270|

Arb checks all minors and the withheld Si–Cu value via Si–W times Al–Cu divided by Al–W. With the 0.10 m range, moving just Si–Cu to R = 0.60 m reduces it to 0.08394 of that prediction. A geometry mistake alone breaks raw rank. At a source zero use another pivot or test the minors directly.

**The sign reversal is a size effect.** A pure composition comparison of samples tracing the same normalized spatial profile would factor out one common profile on each arm. The solid balls instead have equal masses and different radial profiles. The W–Al and Cu–Al weighted source contrasts cross zero near λ = 0.39225 and 0.44518 m. The sign change is unique for each pair since $F$ has a positive even power series, so its logarithmic slope increases with argument. The ratio of the larger sphere's F to the smaller one's therefore increases with inverse range. The three target crossings occur at about 0.01830, 0.01866 and 0.01971 m.

At λ = 0.10 m the Al–W torque is **−15.70 times** the estimate using only the two bare charge differences and the same finite-arm kernel. Even setting all bare charges to one gives $-7.58\times10^{-29}$ N m for these unequal profiles. Rotating mirrored assemblies exchanges their positions and reverses this geometric signal too. To isolate composition, independently survey radial mass profiles, replicate the same normalized mass distribution with distributed inserts, or calculate and test the full form factors. Subtracting local point gradients alone is insufficient.

## Sensitivity and cost

Use [the Eöt-Wash tungsten suspension values](https://arxiv.org/pdf/0712.0607) $\kappa=2.34\times10^{-9}$ N m/rad and quality factor 5000. Their 4.84 g test bodies were matched within 50 μg. Their geometry, readout and source differ. With assumed total inertia $4\times10^{-5}$ kg m² the free frequency is 1.217 mHz. For a known-phase peak cosine amplitude in time t with structural damping at 300 K, use the one-sided thermal torque spectrum and uncertainty

$$
S_\tau(f)=4k_BT\kappa/(2\pi f Q),\qquad
\sigma_\tau=\sqrt{S_\tau/t}.
$$

Use calibrated angle-to-torque conversion $\kappa-I\omega^2+i\kappa/Q$. Fit the free oscillation separately, servo the strong second harmonic, and assume no readout or actuator noise. At 0.8 and 1.6 mHz with $t=10^6$ s each, the nominal uncertainties are $1.24\times10^{-18}$ and $8.78\times10^{-19}$ N m. The best entry would require $|d|\simeq0.125$ for three standard errors at this exposure. At the benchmark, extending ideal stationary averaging would require $7.83\times10^{18}$ years. Even dropping the opposing source entirely gives at most $8.99\times10^{-27}$ N m on the one-sided grid and forfeits inversion balance. A matrix fit near zero cannot safely divide noisy entries.

* **Actual comparison.** [Smith et al.](https://arxiv.org/abs/2405.10982) used a rotating three-tonne attractor and measured Cu–Pb differential acceleration with uncertainty $2.8\times10^{-15}$ m/s². Here the best equivalent acceleration is $8.38\times10^{-25}$ m/s². [A cryogenic instrument](https://arxiv.org/abs/2206.02890) achieved about fourfold torque noise reduction in the 3–10 mHz band. A [recent differential sensor forecast](https://scixplorer.org/abs/2026arXiv261123897Q/abstract) uses Earth's much larger field, which cannot be assigned to this rotor.
* **Resources.** The campaign requires three 50 kg source spheres, four 5 g test spheres, matched mounts, vacuum, thermal and magnetic shields, a precision encoder, tilt and temperature monitoring and independent torque readout. Six channels at two radii and two frequencies require 278 live days before downtime, blanks and calibration. The W–Al pair at R = 0.60 m and 1.6 mHz stores at least 1.85 mJ of rotational energy, with opposite startup angular impulse of 0.369 N m s delivered to the support. Static load per mount is about 491 N versus 0.00303 N centripetal load. These are loads, without stress certification. Reaction torque on the source balances the pendulum torque in the static approximation. The drive, bearings and supports exchange work with the laboratory. A postulated 0.1 W loss dissipates 2.4 MJ over live time.

## Failure modes that survive rank checks

1. **Mass imbalance.** Let ε be the mass difference divided by nominal mass on each side. The first harmonic is $H_\infty\epsilon_t\epsilon_s$, itself rank one when mismatches repeat. At 0.40 m the coefficient is $4.19\times10^{-12}$ N m. Mismatches of $10^{-5}$ and $10^{-6}$ give $4.19\times10^{-23}$ N m, far above the benchmark. Reverse known centred 1% trims on both pairs and recover $4.19\times10^{-16}$ N m to check gain and phase. The actual mismatch product would need control below $4.00\times10^{-17}$ for the best entry. Trim calibration alone cannot establish this.
2. **Harmonic mixing.** The ideal Newtonian second harmonic from the four spheres is $2.51\times10^{-12}$ N m at 0.40 m. First harmonic leakage must stay below $6.67\times10^{-17}$ of it. The passive twist at the higher drive frequency would be 0.182 mrad at twice the drive, dissipating about $1.55\times10^{-22}$ W in the fibre. Encoder errors, changing multipoles, tilt and feedthrough must be challenged by deliberate injections, torque feedback and speed reversal.
3. **Heat.** Model directional radiation on a 1 cm² face with absorbed fraction 0.1. A synchronous 1 μK brightness difference at 300 K gives $4\sigma_{\rm SB}T^3\Delta T\,A\,0.1 b/c=8.17\times10^{-21}$ N m. The effective imbalance would have to be below $2.05\times10^{-14}$ K in this unshielded transfer. A source-dependent heat pattern times material-dependent absorption can also be rank one. Inject calibrated heat with stationary masses, measure attenuation and lag, and vary shields independently. No such rejection has been demonstrated here.

The experiment uses supplied dimensions and a calibrated modulation clock. Recording rotations and angular samples does not establish either a length scale or a duration from order alone. A fundamental metric yielding the same records remains possible.
