# Can one collision clock fix entropy and gravitational radiation?

**CONDITIONAL scope.** This was the first test begun before Agent B's [#376](https://github.com/prabhatg/no-time-physics/pull/376). Keep [the LAW-0171 scalaron, Einstein, HT and matter action](../LAW-0171/action.md), with one curvature power amplitude. Treat its hot, finite-age rest frame explicitly. The collision laws here are candidate local completions and diagnostics. They supply extra dynamics. None is established as the Standard Model collision operator or a derivation of the causal order. No matched heat, shear and gravity observation is claimed.

## Production followed by stopping

**VERIFIED conserved construction.** At rest a parent of mass m produces null beams with 4-momenta $(m/2)(1,\pm\mathbf n)$. Write each as J collinear energy portions of size $e=m/(2J)$. At their stopping events let resting receivers of mass Re absorb them and leave with $(e(R+1),\pm e\mathbf n)$. The final invariant mass is $e\sqrt{R(R+2)}$. Heat stored as rest energy is $e[\sqrt{R(R+2)}-R]$, with the remainder in kinetic energy. J=1 is an individual daughter model. Larger J parametrizes energy redistribution, with the same total available rest mass for fixed R. The background receivers cost R times the parent mass. Large R is an ideal dilute-probe or linear-fluid limit, not a free homogeneous reservoir available for every parent at once.

**VERIFIED soft tensor current.** A straight on-shell segment contributes $p^\mu p^\nu(e^{ik\cdot x_a}-e^{ik\cdot x_b})/(p\cdot k)$ up to a common phase and normalization. Its contraction with k reduces to momentum at the endpoints. At each vertex the incoming and outgoing four-momenta balance. Include the parent and all receiver lines, even those with vanishing TT projection. For graviton energy k, cosine $\mu$ to the daughter direction, define $d_\pm=1\mp\mu,\ a_\pm=(1\pm\mu)/2,\ B_\pm=R/(R+d_\pm)$. Divide by the free parent decay soft amplitude. The outgoing receiver restores fraction $d_\pm/(R+d_\pm)$ of the missing null-leg coefficient. The result for stopping times L is
$$
A=1-\sum_{\sigma=\pm}a_\sigma B_\sigma
       J^{-1}\sum_{j=1}^J e^{ikd_\sigma L_{\sigma j}} .
$$
This is a piecewise-inertial soft-source limit. Energy carried off by the wave is higher order and must be debited from the source. A receiver moving forever retains ordinary memory. Subsequent relaxation changes this result. The corresponding free two-body spectrum is the benchmark in [LAW-0171](../LAW-0171/response.md) and [Cline and Xu](https://arxiv.org/abs/2605.16201). The [Mukaida–Tsuji cascade](https://arxiv.org/abs/2609.01480) is a distinct, more microscopic competitor. We claim no priority for infrared suppression.

**VERIFIED average.** With $z=k E L$ here denoting energy times mean flight in natural units, $\varphi(t)=E e^{it L/E L}$ and independent flights,
$$
F(z)=\int_0^1\left[
\left|1-\sum a_\sigma B_\sigma\varphi(zd_\sigma)\right|^2
+\frac1J\sum(a_\sigma B_\sigma)^2(1-|\varphi(zd_\sigma)|^2)
\right]d\mu .
$$
The isolated two-body soft power is uniform in cosine. The strain PSD and energy per log frequency are multiplied by F. For one preassigned common length replace the cross characteristic product by $\varphi(z(d_+-d_-))$. No communication between spacelike stops is needed for that rival. The same one-flight distribution then gives a different PSD.

**VERIFIED limits.** At zero frequency with finite R the amplitude is $(1-\mu^2)(R+1)/[(R+1)^2-\mu^2]$. [Angular integrals](collision.log) give F(0)=.144265 for R=1 and .000052284 for R=100. For a linear fluid receiving momentum but retaining no asymptotic TT anisotropy take R infinite. If the normalized waiting-time variance is V, the leading term is
$$
F(z)=\frac8{15}\left(1+\frac{V}{2J}\right) z^2+o(z^2).
$$
Both signs have $a_\pm d_\pm=(1-\mu^2)/2$. The squared sum averages to 8/15. Independent portions reduce its variance. For one common length replace $V/(2J)$ by V. Thus the isolated $\Omega\propto f$ becomes $f^3$ at small z with $S_h$ approaching a constant, within the subhorizon soft range. For an exponential flight $\varphi(t)=1/(1-it)$, and at large z the independent result tends to $1+2/(3J)$ because stopping radiates too. In the continuum deposition limit J infinite only the coherent mean remains.

| VERIFIED relative power, exponential, R infinite | J infinite | J=2 | J=1 | Shared J=1 |
|---|---:|---:|---:|---:|
| z=.1 |.005266|.006584|.007903|.010503|
| z=1 |.263669|.334182|.404694|.478072|
| z=10 |.856851|1.12682|1.39678|1.42933|

**REFUTED in this class.** Conservation and one mean attenuation time cannot preserve a unique isolated spectrum. [Arb complex integration](collision.py) is checked against [100 alternate real integrals](audit.py). Neither the absorption model nor a pressureless receiver is a calculation of gauge scattering. The [independent thermal study](thermal/README.md) has 16.88 soft electroweak kicks per broad-angle formation interval for its chosen momentum band, yet only $1.34\times10^{-6}$ mean squared deflection and .054 hard splitting probability in rate units. Small momentum kicks do not constitute full stopping.

## A record-to-spectrum identity with a sharp failure

**CONDITIONAL renewal experiment.** Consider successive encounter times with iid spacings D, $E D=1$ by choice of clock unit, $\mathrm{Var} D=1/2$. Each contact advances, reverses or leaves a driven ring rotor, marking $X=+1,-1,0$ nats. Set $P_\pm=m_1(c_1\pm1)/2$, $c_1=\coth(1/2)$, $m_1=2(c_1-2)$, giving probabilities .518741, .190834 and .290425. This gives detailed balance ratio e for the two signs and the fixed-time **asymptotic** ratio two by construction. The sign mark is independent of D. A dilute test beam stops at its first contact with that channel. External drive pays for directed rotor motion. This is a partial entropy and encounter record, without the work of preparing the intervals or absorption itself. No violation of the [full Markov bound](entropy/README.md) follows.

**VERIFIED conditional deduction.** Write g(t) for the long-run cumulant generator per unit time of accumulated signed marks. Conditioning on the first renewal gives the Laplace denominator $1-M_X(t)\,E e^{-sD}$, so $M_X(t)E e^{-g(t)D}=1$ near zero. For the distributions here there are exponential moments. Tilting the renewal kernel by $e^{tX-g(t)D}$ gives a normalized positive waiting law with finite mean. The remaining renewal factor is subexponential, including bounded periodic prefactors on a lattice. Differentiating, with $g_i=g^{(i)}(0)$,
$$
g_1=m_1,\quad g_2=\mathrm{Var}X+g_1^2\mathrm{Var}D=2m_1,\quad
g_3=\kappa_3(X)+3g_1g_2\mathrm{Var}D-g_1^3\kappa_3(D).
$$
An independent stationary injection samples the forward recurrence time L rather than D. Length bias and uniform location inside the selected interval imply $E L=E D^2/2=3/4$, $E L^2=E D^3/3$, so $V=16 E D^3/27-1$. In particular V is at least 1/3 by Cauchy. Thus with **known marks and independent legs**, the third entropy cumulant fixes the leading soft coefficient. Units can be removed using $g_1$ to recover the mean contact time from the known mean mark. Injection at a renewal instead samples D and only needs two cumulants.

| VERIFIED independent stationary injection, J=1 | $E D^3$ | $g_3/g_1$ | $\lim F/z^2$ | F(1) |
|---|---:|---:|---:|---:|
| Erlang, shape 2 rate 2 |3|.016280|.740741|.422400|
| Length .5 or 2 with probabilities 2/3, 1/3 |2.75|.043160|.701235|.450719|
| Two nodes $(3\pm\sqrt3)/2$, mean one |3|.016280|.740741|.427104|

**REFUTED stronger claims.** Three cumulants do not fix finite-frequency power. A full g near zero identifies the single-channel Laplace transform for known mark law and nonzero mean by local inversion and uniqueness. But even every single-channel record can miss correlations between the two legs. At the same Erlang marginal, a shared residual length gives F(1)=.492416. Measuring two independent rails with no common launch pulse and retained losses is essential. This [exploratory extension](records-design.md) gives a prospective dimensionless test of record transfer. It does not derive the inflationary clock.

## Can one dissipative tensor give both observables?

**VERIFIED linear-response result.** [Two reversible collision laws](kinetic/README.md) rotate incoming pairs around their total momentum. They conserve energy and momentum per collision, with gap on harmonics of order at least two. In normalized shear coordinates the linear operator is $C+i k\mu$ with $C\ge0$, and equilibrium forcing covariance $2C$. For the causal inverse R, $R+R^\dagger=2RCR^\dagger$. At equilibrium drive a normalized shear rate j through a finite pulse, with a conjugate stress reading h and mean response $Rj$. Dissipated work divided by temperature is $W=(j,h)$ with conjugate units, a cyclic protocol with zero free energy change and any remaining disturbance allowed to relax. Then
$$
\mathrm{Var} W=(j,(R+R^\dagger)j)=2 E W .
$$
The [Lean proof](Transport.lean) checks arbitrary finite impulse matrices and repeated sample indices. Gaussian noise gives the full exponential identity. For a unit square drive on $dh=(-h+1)dt+\sqrt2\,dB$ of duration u, mean is $u-1+e^{-u}$. A cold deterministic start reduces variance by $(1-e^{-u})^2$. At u=1 the ratio drops to .91384. A finite-age medium must supply the initial state. Identifying W with the area entropy would be an additional unverified step.

**VERIFIED new projection within this gas.** Use the dimensionless inverse $R_*=\gamma R$ at $x=k/\gamma$, TT unit angular function $e=\sqrt{15}v_x v_y$, $h=R_*e$, and $G=(e,h)$. Reciprocity here is transpose symmetry in the real harmonic basis. Inject opposite infinitesimal collimated perturbations with random common axis. Their TT response is the even part of h since adding antipodes removes odd harmonics. For free streaming the pair response is proportional to $i e/[x(1-\mu^2)]$, of mean squared norm $15/(8x^2)$. Thus the **power of the conditional mean wake** relative to isolation and its link to thermal noise obey
$$
F_{\rm wake}=\frac8{15}x^2\sum_{l\ {\rm even}}|h_l|^2,\qquad
(\mathrm{Re}\,G)^2\le\frac{15 F_{\rm wake}}{8 x^2}
\le\frac{28}{5}\mathrm{Re}\,G .
$$
The lower bound keeps the l=2 coefficient, the upper uses $\mathrm{Re}\,G=\sum c_l|h_l|^2$ and $c_l\ge5/28$. The thermal stress PSD is proportional to $\mathrm{Re}\,G$. This excludes arbitrary independent normalizations of the two projections for a specified bath and input rate. It omits conditional variance of a finite shower. [Joint evaluation](joint.log) includes the truncation residual and a banded matrix check.

**VERIFIED counterexample.** A and B have the same equilibrium and full homogeneous linear viscosity. At x=10 their TT thermal powers have ratio .90519, their perpendicular null stresses 1.62010, and their wake powers .88320 and .69682 respectively. Hence even the ranking can reverse. The Ward identity sets the exactly parallel null projection to zero on shell. A finite horizon samples other angles and off-shell modes. No inference from a single TT spectrum to a universal local focusing variance follows.

## Laboratory comparison and absolute scales

**CONDITIONAL one-calibration transfer.** Use the central unmodified Gaussian scalar calibration from [model.py](model.py) and [LAW-0171](../LAW-0171/response.md) throughout this test. No extra α or photon spectrum is fitted. Multiply the isolated-decay power by the frequency-dependent transfer at each detector line separately. [Source](transfer.py) · [results](transfer.log). The soft-limit approximation retains the reference two-body recoil factor. A frequency in Hz is converted to emitted energy $2\pi\hbar f/a_R$. In each dimensionless example z or x equals one at 17.845 MHz, scales linearly with f and is an illustrative supplied scale. For the splitting proxy the inverse first-splitting rate with Q=T from the thermal audit replaces the stopping time. Splitting need not absorb a jet. For the thermal rows take the right-lepton viscosity at reheating, frozen through the hot era, with the same homogeneous relaxation rate for all three angular kernels. The hard and thermal examples do not assume equal rates. The hard clock normalization, SM rates and electrode and optical parameters are independently supplied. Do not sum the rows.

| Component | $S_h$ at 17.845 MHz /Hz | BASE plus quanta/h | 2 MHz cross m²/Hz | 15.6 MHz displacement m/√Hz |
|---|---:|---:|---:|---:|
| Isolated decay reference |1.458e−81|3.727e−62|1.223e−77|5.748e−41|
| Exponential stop J=1, R infinite |5.902e−82|2.018e−62|1.210e−79|3.377e−41|
| Erlang residual |6.161e−82|2.137e−62|1.126e−79|3.432e−41|
| First split as full stop |2.205e−81|5.746e−62|9.531e−78|7.020e−41|
| Conditional wake A |4.020e−82|1.385e−62|8.042e−80|2.777e−41|
| Conditional wake B |3.780e−82|1.214e−62|8.081e−80|2.725e−41|
| Thermal relaxation approximation |2.786e−81|1.120e−61|3.881e−79|7.141e−41|
| Thermal A |2.817e−81|1.153e−61|3.879e−79|7.163e−41|
| Thermal B |2.780e−81|1.081e−61|3.883e−79|7.147e−41|

**CONDITIONAL scope.** In the ideal centered cold trap the quadratic tidal coupling probes $2\nu_+,\nu_+-\nu_-,\nu_++\nu_z$, with one-sided STF spectral coefficient $(2\pi f)^4 S_h/10$. Holometer and GQuEST use the aligned straight-arm transfer and translations .9 and 1.5 m. The exited component at 100 Hz remains $1.08\times10^{-30}$ differential strain ASD. Its LPF contribution at 3 mHz remains $6.16\times10^{-28}$ m/s²/√Hz. Neither late low-frequency reading is a calculation of the decay spectrum below reheating horizon entry. The ratio $f^2 S(f)/(100^3 S_i(100))$ in seconds at the radio frequency changes from $7.97\times10^{-14}$ for isolated decay to $3.23\times10^{-14}$ for z=1 independent exponential stops. The components are far below the instrument comparisons in LAW-0171. The MHz bands cannot deposit keV in a single xenon absorption. No bound on the entire thermal tail is claimed.

**CONDITIONAL discriminator.** For free isotropic TT radiation the normalized two-gradiometer correlations at a half-wavelength 8.3999 m remain (.46197, −.20672) along and across the baseline. Redistribution here is isotropic after axis averaging. It changes power without changing those ratios. A narrowband local null projection of the source is a separate test. Direct extra linear vacuum photon occupation is still zero. A phase-matched empty converter gives 4.68e−42 photons per squared tesla metre for the z=1 exponential trial versus 1.16e−41 in isolation. [Thermal integration](thermal/README.md) with running parameters puts parity with the *isolated* reference near 11.9–12.0 MHz in one closure. Neither that crossing nor the hard stopping proxy is a measured background. The real nonequilibrium plasma can correlate both processes.
