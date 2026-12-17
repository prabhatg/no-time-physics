# A matched light slope and two different heat predictions

**Scope.** This independent internal audit uses the [parent action](../protocol.md) and no shared numerical evaluator. The reference is the free Wilson transfer and transverse Gaussian approximation to the *face* term, evaluated at the same mass, spacing and temperature. It omits higher derivatives from the mobile determinant, interactions and compact sectors. It provides neither a proof of deconfinement nor a transport speed of a physical charged particle. [Frozen design](protocol.md) · [finite sums](gas.py) · [scores](gas.log).

## Exact free Wilson comparison

Set $d=4\sum_i\sin^2(k_i/2)$, $s=\sum_i\sin^2 k_i$, $u=1+m$, $a=m+d/2$. Substituting imaginary temporal momentum iE in the Wilson determinant gives

$$
\cosh E=\tfrac12\left[(1+a)+(1+s)/(1+a)\right],\qquad
E=2\,\mathrm{asinh}\left(\tfrac12\sqrt{(a^2+s)/(1+a)}\right).
$$

Expand about zero spatial momentum for m>0. The gap is $t=\log u$. Differentiating cosh E with respect to $|k|^2$ gives $(1+\sinh t)/u$ at zero. Consequently the coefficient of $|k|^2$ in the squared energy is

$$
v_f^2=\frac{t}{u}\left(1+\frac1{\sinh t}\right)
<\frac{1+\sinh t}{u}<1.
$$

Both inequalities are strict since $\sinh t>t$ and $\cosh t>1$. The massless limit gives unity. At .1 the slope parameter is .997176823. Of the tested positive masses only .4 triggers the 1% alarm. The usual group velocity at rest for any positive m is zero. The massive pole's curvature samples the analytic continuation away from the origin, so hypercubic invariance of the leading derivative term does not enforce exact equality there.

## An isotropic rival with the same constant fields

Use midpoint phases, $q_i=2\sin(k_i/2)$, $d=q^Tq$, $C A=q\times A$. Divide by the positive face curvature. Keep the primary action and add

$$
\frac{\eta}{2}\sum_{x,\mu<\nu}\sum_{\rho\ne\mu,\nu}
|\nabla_\rho F_{\mu\nu}|^2,\qquad \eta=1/8.
$$

This supplies one new coefficient. The change vanishes on *every* constant flux and starts at fourth derivative order in A. A compact face-only completion uses a charged loop running around one plaquette, along a connector, around the translated plaquette in reverse, then back. Use ten independent corner amplitudes along this path, including at revisits. Integration of this cyclic Gaussian gives a reciprocal determinant proportional to $[1-2r\cos(\Delta F)+r^2]^{-1}$, with $r=\exp[-10\,\mathrm{acosh}(1+m'^2/2)]$ by the ten twisted Fourier modes. Choosing $2r/(1-r)^2$ equal to η times the original curvature fixes the extra mass m′ uniquely. This adds charged paths outside the fixed inventory.

In temporal gauge the time-crossing terms are differences between adjacent slices of either a spatial plaquette phase or a spatial link-phase difference. Their compact kernel is positive because each reciprocal determinant has nonnegative Fourier coefficients proportional to $r^{|n|}$. Products preserve positivity by multiplying the characters and summing nonnegative weights. Spatial factors multiply symmetrically at the two ends. Restoring temporal links averages over gauge transformations, a projection commuting with the residual gauge-invariant transfer. This argument concerns the face-only transfer. There is no inference about an arbitrary interacting fermion determinant.

For the quadratic transfer, the potential and temporal-difference matrices are

$$
K=C^T\operatorname{diag}(1+\eta q_i^2)C,\quad
M=\operatorname{diag}(1+\eta(d-q_i^2))+\eta C^T C .
$$

M is positive definite and K has kernel span(q) for q nonzero. The relative-difference Gaussian is a convolution with positive Gaussian Fourier multiplier. After quotienting the gauge mode, the two nonzero generalized eigenvalues give $4\sinh^2(E/2)=\lambda(K,M)$. The unrestricted harmonic mode is omitted. On the axis λ is $d/(1+2\eta d)$, on a body diagonal it is $d(1+\eta d/3)/(1+5\eta d/3)$. Both photons keep unit long-wave slope. At component $2\pi/16$ the relative energy changes are −1.828% and −3.420%. At $2\pi/256$ both magnitudes are below .02%. A finite-momentum test or a thermal scan distinguishes these rules with no change in the speed calibration.

## Thermal test

Use the Hamiltonian defined by the positive transfer, unit time step and $\hbar=k_B=1$. At $T=1/N_t$, half filling, periodic spatial volume $L^3$, subtract the vacuum energy. Sum $4E/(e^{E/T}+1)$ per momentum for the four particle and hole degrees of freedom, and $E_\lambda/(e^{E_\lambda/T}-1)$ per physical photon mode. In the continuum reference the photon coefficient is $\pi^2/15$. The carrier coefficient tends to $7\pi^2/60$ only for a relativistic massless Dirac species. The [table](gas.log) includes the massive continuum comparison using gap t and curvature speed $v_f$. Summing symmetry orbits rather than the full zone agrees within 1e−10 at L=16. The table below gives u/T⁴ at L=256, m=.1.

| Nt | Carrier | Photon | Rival photon | Infinite-volume reference photon |
|---:|---:|---:|---:|---:|
| 8 | 2.063905 | .734405 | .942310 | .734465 |
| 16 | 1.074393 | .674195 | .701997 | .674657 |
| 32 | .558568 | .658537 | .664776 | .662035 |
| 64 | .091203 | .634276 | .635798 | .658982 |

**Failed forecast.** At Nt=16 the reference photon term exceeds continuum by 2.47%, outside the predicted 2%. The [separate quadrature](probe.log) finds 2.54% in infinite volume, falling to .62% at Nt=32. It integrates one largest-component sector in the octant with the other components as fractions of the largest. The largest absolute change between orders 32 and 64 is .000115 at Nt=64. This is a convergence check without certified error. At fixed L=16 the Nt=64 photon coefficient falls below 4×10⁻⁷. A zero-temperature limit before volume growth is inequivalent. The thermodynamic coefficient distinguishes the rival at finite temperature even when its limiting slope agrees.

## Neutrality and a thermometer

[Followup design](projection.md) · [probe](probe.py) · [counts and inverse temperatures](probe.log). The foregoing free bath has zero mean charge. In a closed periodic space Gauss requires exact net neutrality. Project the free carriers to Q=0 with an angle integral. For each independent spin and momentum let $f=(1+e^{N_t E})^{-1}$. A particle and hole contribute $C=1-2f(1-f)(1-\cos\phi)$ to the characteristic function. Inserting the energy replaces C by $2E[f^2+f(1-f)\cos\phi]$. A 2048-angle average includes Q divisible by 2048. The spurious probability is bounded by $2e^{-2048}\prod C(i)$ by Markov, below $e^{-250}$ in these runs. The conditional probability of Q=0 exceeds .09 and all energies are bounded on the finite fermionic system. Doubling angular resolution changes scores by less than 1e−9. At Nt=16 and m=.1, neutrality lowers carrier u/T⁴ from 1.516174 to .696908 at L=16 and 1.074258 to 1.044327 at L=64. This is only the integrated constraint. Local Gauss dressing remains untested by this free thermal sum.

At L=64 excite a probe with gap Δ equal to the lowest nonzero axial photon energy or twice that momentum's carrier energy. The latter exchanges opposite momenta. Swapping both occupied fermion modes with an excited probe gives up/down ratio $f^2/(1-f)^2=e^{-N_t\Delta}$, since both initial arrangements have the same net charge. For a photon the respective excitation and de-excitation probabilities are thermal averages of $\sin^2(.7\sqrt n)$ and $\sin^2(.7\sqrt{n+1})$. Shifting the sum gives the same detailed balance. Number truncation before 128 discards less than 10⁻⁸⁰ probability for this photon.

| Bath mode | Gap | Up per ground start | No up | Down per excited start | No down | Inferred β |
|---|---:|---:|---:|---:|---:|---:|
| Photon | .098096 | .100471 | .899529 | .482707 | .517293 | 16 |
| Neutral pair | .272844 | .010321 | .989679 | .812155 | .187845 | 16 |

Pooling equal counts from the two **settings** while assigning the smaller gap gives an apparent β of 25.062. This needs loss of the setting record. A single ideal resonant detector cannot exchange both gaps without extra work. Pulse strength, spectral selection, initialization and reset are external. Neither thermalization nor an autonomous time scale follows. The lattice and duration units remain supplied and a fundamental metric remains possible.

Run `bash replay.sh` with the parent dependencies. [Z3](guards.py) gives seven exclusions and one witness. Hyperbolic inequalities are analytical inputs. The solver only checks their consequences and cleared coefficient, response and detailed-balance identities.

## Finite density and static screening

[Followup to B's review of #395](density.md) · [evaluator](density.py) · [results](density.log). Keep the same Wilson bands. For the grand-canonical reference let $f_\pm=[1+e^{(E\mp\mu)/T}]^{-1}$. Per cell, total mobile occupation is $2\langle f_++f_-\rangle$, net charge $\rho=2\langle f_+-f_-\rangle$ and the thermodynamic derivative is
$$
\chi=\partial_\mu\rho=2N_t\langle f_+(1-f_+)+f_-(1-f_-)\rangle .
$$
Brackets are the zone average. A static positive scalar potential lowers the effective chemical potential by the potential energy of a unit charge. To leading order in a slowly varying potential the induced density is therefore $-\chi\phi$. For the face-only curvature $K_f=1/[\cosh(8\,\mathrm{asinh}(m/2))-1]$, the approximate longitudinal static inverse is $K_f d+\chi$. This uses the charged-square Hessian, no fitted factor and no additional bare electric term. It omits the mobile vacuum polarization and the finite-momentum response. Define $m_D^2=\chi/K_f$. If this form extends to the complex pole, the inverse decay length along an axis is $2\,\mathrm{asinh}(m_D/2)$.

| μ at m=.1, Nt=16, L=256 | Total mobile density | Net mobile charge density | χ | m_D | Conditional decay length |
|---:|---:|---:|---:|---:|---:|
| 0 | .000066635 | 0 | .00102066 | .00909273 | 109.98 |
| .05 | .000085966 | .000055287 | .00127718 | .01017136 | 98.32 |
| .2 | .000501028 | .000498190 | .00560427 | .02130654 | 46.93 |

The first nonzero lattice momentum is .024543. All three inferred screening momenta lie below it. These are thermodynamic estimates rather than a resolved pole. Central differences at ±.00001 pass the absolute 1e−7 check. At Nt=16 all three χ values change by less than 4×10⁻¹¹ relatively between the two largest volumes. For the m=.001, Nt=64 control the change is 6.6%, despite agreement with the massless continuum value $\chi/T^2=1/3$ at L=256 (obtained by integrating the massless Fermi derivative). An additional direct octant sum at L=512 changes .334673 to .334634.

**Charge constraint.** In an exactly neutral periodic system the uniform chemical-potential factor is unity on every allowed state. Its strict zero-mode response vanishes. Even there, mobile particles and holes of finite density can rearrange at nonzero momentum. Interpreting χ as that response requires taking the thermodynamic limit before the long-wavelength limit and assuming mobile, independently redistributing charges. Nonzero net mobile densities in the table require a compensating background and a preparation that sets the charge sector. The thermodynamic calculation idealizes this source as rigid and homogeneous. An exact compact realization would need explicit integer compensating charges. A gas of locked neutral pairs can have positive occupation with no free-charge susceptibility.

**Compatibility with the gas.** A static longitudinal response does not give a transverse oscillation gap. The photon table above uses two moving harmonic modes with vacuum dispersion. At fixed nonzero mass, charges in the undoped gas become exponentially rare as T falls, while a doped Fermi surface or very light carriers require a dynamical polarization calculation, including possible damping. A T⁴ coefficient in the reference saddle follows from a unit photon speed; the massless Wilson carriers add a second term with the same unit slope. The massive carriers are not a second scale-free gas. Neither a screening estimate nor resonant detailed balance establishes that this continuation applies to a compact interacting thermal phase.

The extension adds three Z3 exclusions and a locked-pair witness. Total for this directory is ten exclusions and two witnesses.
