# The phase, work and force test

**CONDITIONAL throughout.** This is candidate G, the continuous-variable rival in [mechanism.md](mechanism.md). It uses one Gaussian state throughout the response, charge, noise, entropy and field-energy tests. F does not receive these results. All energies below are in units of the stated quadratic form H unless specified. We take ℏ=1 as an input. Phases are radians. There is no new experimental measurement.

## Static charge before interference

**VERIFIED algebra.** Take vertex gradient D, fix the zero-mean charge pattern ρ and impose $D^\dagger p=\rho$. Minimizing longitudinal energy gives $p_L=D(D^\dagger D)^+\rho$. Transverse curl terms do not affect it. For charges ±e separated by r the excess is $e^2[G(0)-G(r)]$ with
$$
 G(r)=\frac1{L^3}\sum_{k\ne0}\frac{\cos k\cdot r}{4\sum_i\sin^2(k_i/2)} .
$$
This inverse gradient norm was obtained from the uniform link cost and a Gauss constraint. It is not the propagation of an electric influence instantaneously across a graph. Preparing a charged sector is an additional process. The leading large-distance Green function on the infinite regular cover is $1/(4\pi r)$ from the small-k singularity. A periodic zero mode has been removed. Calibrate $e^2=1$ synthetically using the coefficient of the force in H units. Changing to return-phase energy 2H at low k doubles both the Coulomb and dynamical energy quote. No value of the elementary charge in SI, the fine-structure constant or the gauge group has been predicted.

**VERIFIED numerical test.** [vacuum.py](vacuum.py) sums over momenta of the same incidence. The exact finite-grid identity $6[G(0)-G(\hat x)]=1-L^{-3}$ checks the normalization. Ratios of $G(r)-G(2r)$ to $1/(8\pi|r|)$ are as follows.

| Primal displacement | L=128 | L=256 |
|---|---:|---:|
| (8,0,0) | 1.004071 | 1.006842 |
| (10,0,0) | .998262 | 1.003769 |
| (6,8,0) | .993432 | .998633 |

The 5% gate passes. Taking the leading periodic correction proportional to $L^{-3}$ at fixed displacement gives extrapolations 1.00724, 1.00456, .99938. This extrapolation is conditional. A persistent lattice error remains. Integer triples of length eight have only axial representatives since divisibility of a sum of three squares by four forces each component even. The [additional test](transfer.md) retained the original radius and added radius ten to permit a tilt.

## Which-path records and a delayed reversal

**VERIFIED for the prescribed probes.** Inject a displacement $W=\exp(i e\,j\cdot q)$ for a real contractible closed path j, then its inverse n returns later. This comparison with an undisturbed reference measures an overlap, with no imposed memory factor. Equivalently two open paths with the same endpoints differ by a closed string in the equal-contact test. The reference, charge preparation and phase analyzer are still apparatus. There is no claim to a fully autonomous charged interferometer. With unitary Fourier normalization write
$$
 \mu_k=\frac{e^2|j_k|^2}{2\Omega_k},\quad
 S_n=\sum_k\mu_k\sin(n\omega_k),\quad
 \mathcal A_n=\langle W^\dagger(n)W(0)\rangle .
$$
Polarizations are included and there is no independent double counting of conjugate Fourier modes. The ordered vacuum covariance is $e^{-in\omega}/(2\Omega)$ for q. Since the commutator is a scalar, Weyl composition and the Gaussian characteristic function give
$$
 \mathcal A_n=\exp[-\sum_k\mu_k(1-\cos n\omega_k)-iS_n].
$$
Here S is **minus** the continuously unwrapped phase. One pulse compared to no pulse has amplitude $V=\exp(-\sum\mu_k/2)$. For a unit square in the 0,1 plane, $|j_k|^2=(|d_0|^2+|d_1|^2)/L^3$. [In the largest grid](vacuum.log) V=.11950224335 and $V_{2e}=V_e^4=.00020394085$. This differs from the earlier four-arm protocol and from a strict one-particle register. A classical Gaussian random phase with identical covariance gives exactly this static result. A stationary thermal state multiplies the visibility exponent's mode terms by $\coth(\omega/2T)$ for the principal spectrum. At .2 the elementary exponent is 2.13958 versus 2.12442 in the vacuum. Phase alone also admits classical feedback chosen to reproduce the commutator shift. These ideal comparisons assume inclusion of both output ports on every preparation and no outcome selection. For an ideal balanced recombination, $P_\pm=(1\pm\Re[e^{i\phi}\mathcal A_n])/2$. Born probabilities are inputs.

**VERIFIED analytical identity.** The two impulses leave a coherent displacement with excess total energy
$$
 \Delta H_n=2\sum_k\Omega_k\mu_k(1-\cos n\omega_k)
 = S_1-\frac{S_{n+1}-S_{n-1}}{2}.
$$
This uses $\sin\omega=2\Omega$ and the sine addition formula. No fit to the echo is needed. It also holds for the mean excess above a centered stationary thermal state, since displacement adds the same energy and the phase from the commutator is unchanged. The sum is over the entire system, not just the launch square. The equality survives any spectrum of pulses j obeying the stated closure. Arbitrary non-Gaussian matter, drive-induced phases and a different energy operator lie outside it.

| Delay n | Visibility | S in radians | ΔH |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | .0261421 | 4 | 3.5 |
| 2 | .000503677 | 1 | 7.25 |
| 4 | .0770610 | −.9375 | 2.234375 |
| 8 | .0155915 | −.0778809 | 3.861023 |
| 16 | .0170521 | −.1537386 | 3.831032 |

[128³ spectral calculation](surface.log). The sign of the S column follows [surface.py](surface.py). [Real-space check](echo.py) evolves the mechanical state forward and pulls the phase probe back independently. [All 120 cases](echo.log) on three volumes and two shapes agree to 1e−10. At unit charge, reading 4 modulo $2\pi$ gives a spurious negative work estimate. The replay instead checks $e=1/4$ for which every tested phase is inside $(-\pi,\pi)$, then scales by 16. In the one-square example at quarter charge the one-return contrast is about .796. The squared-charge law itself needs testing in any apparatus.

## Can the energy be identified?

**REFUTED uniqueness even with static calibration.** Let $T=C^\dagger C$ on edges and $CC^\dagger$ on faces. Multiply each local invariant by a positive polynomial weight w(t) on its spectral block. The resulting finite-range form is conserved, has the same vacuum and all the same Weyl records. It need not generate a return. For the unit square use the probability density proportional to $|j_k|^2$ over modes. Its first three t moments are $7/16,27/128,447/4096$ by constant-term extraction. The independent reviewer's $1+t-7/16$ keeps the impulse energy but changes the longitudinal cost. The stronger rival
$$
 w(t)=1+t(t-27/56)
$$
is positive, has w(0)=1 and square-weighted average one. It preserves the **entire** static Gauss test as well as the infrared normalization and the first kick cost 2. At n=1 it predicts $8\langle tw\rangle=12757/3584$ versus $7/2$. The difference $213/3584$ is strictly positive by the strict moment inequality. [Exact and real-space checks](rival.log). For the irregular contour even one kick distinguishes them. A finite list of such linear energy measurements still allows higher-degree weights orthogonal to their constraints, normalized at zero. A sufficiently small perturbation remains positive on the compact band. On a finite torus this argument needs more distinct eigenvalues than independent constraints.

**CONDITIONAL discriminator.** At unit charge an independently calibrated calorimeter measuring the total residual energy of the two-pulse preparation to absolute error below 213/7168 could distinguish these two exact predictions in a noiseless calibration. At quarter charge the gap and tolerance shrink by 16. Reading the same phase as the calorimeter is circular. A detector must include its switch, source recoil and the entire outgoing radiation. There is no conversion here to joules. The low-frequency matched generator of actual returns is yet another rival. At one return the principal logarithm gives [11.12302](echo.log) against 7 for 2H. One cannot silently identify arbitrary conserved forms with measured heat.

## Battery constraint

**REFUTED exact implementation at bounded available energy.** For a coherent displacement from vacuum, the occupancies of normal modes have independent Poisson statistics of means μ. The excess energy is a sum of these counts times their positive gaps. Even one occupied mode gives it unbounded support. If the source starts with available energy at most B above its floor, no other input supplies work and the global process conserves additive energy at decoupled endpoints, the final field is supported below or at B. Squared fidelity to the target is at most its probability on that support. This does not exclude a finite mean energy with unbounded support, or an approximate operation. A sharp-energy source can lose coherence when it is traced out.

**CONDITIONAL numerical bounds.** On L=8 at B=2 the ideal H tail probability is .41875 to .41898, at 4 it is .02873 to .02883, and at 8 about 1.6×10⁻⁶. [budget.py](budget.py) convolves probabilities using gaps rounded down and up with slack, dropping total occupation above 37 with Poisson tail below 1e−18. These are floating-point bracket estimates with a 1e−12 allowance, not certified roundoff enclosures. [Refinements and the generator alternative](budget.log). At unit charge the mean in H is exactly 2 because $|j|^2=4$. Matching that mean is far from realizing the state.
