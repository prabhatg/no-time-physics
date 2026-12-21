# Can a halo imitate equilibrium even under an applied force?

[Design before scores](darkplan.md) · [Exact fractions and Arb](dark.py) · [Output](dark.log) · [Earlier scalar test](../LAW-0375/bath.md)

**Yes, for all linear ports of a free mode.** A stationary nonthermal state also reproduces the thermal pressure response exactly, yet its pressure fluctuations can approach half the predicted size. Higher harmonics help reject particular impostors. No finite list of the harmonic tests below certifies equilibrium. A separate test compares the *phase* of pressure-induced pulsar timing with that of a clock ratio. It requires only one coherent realization but cannot identify equilibrium.

## Where the response test loses information

Use natural units and a homogeneous scalar mode in volume $V$ with $H_0=\omega(N+1/2)$, $N=a^\dagger a$ and
$$
\phi(t)=\frac{a e^{-i\omega t}+a^\dagger e^{i\omega t}}{\sqrt{2\omega V}}.
$$
For $X_j=a^j+(a^\dagger)^j$ use perturbation $-h(t)X_j$. The response is $i\theta(t)\langle[X_j(t),X_j(0)]\rangle$. The drive supplies work $-\int dt\,\dot h\langle X_j\rangle$. For a finite pulse at the linear port and zero initial mean, the resulting displacement adds $\omega|\int h(t)e^{i\omega t}dt|^2$ to the expected energy under $H_0$. Switching off the source leaves this excitation. Spontaneous waves with random phase are distinct from a measured source response.

For a stationary number-diagonal state let $n=\langle N\rangle>0$. With transform $e^{+i\nu t}$, the unordered positive and negative line weights at $\pm j\omega$, omitting $2\pi$, are
$$
 A_j=\langle a^j(a^\dagger)^j\rangle
 =\sum_{k=0}^j {j\choose k}^2 k! B_{j-k},\qquad
 B_j=\langle(a^\dagger)^ja^j\rangle,\quad B_0=1.
$$
The finite sum follows by commuting each annihilator past the creators. The positive-line symmetrized weight is $(A_j+B_j)/2$ and the dissipative weight is $(A_j-B_j)/2$. Thermal detailed balance requires $B_j/A_j=q^j$, where $q=e^{-\beta\omega}=n/(1+n)$ is fixed at the fundamental. Hence the observed noise divided by the [fluctuation–dissipation prediction](https://doi.org/10.1143/JPSJ.12.570) from measured response is
$$
 R_j=\frac{A_j+B_j}{A_j-B_j}\frac{1-q^j}{1+q^j}.
$$

* Gibbs gives $B_j=j!n^j$. A coherent state of fixed intensity $n$ with phase uniformly randomized gives $B_j=n^j$. Both have $A_1=n+1$, $B_1=n$. For any set of ports $u_r a+u_r^*a^\dagger$ the two signs acquire the same factors $u_r u_s^*$ and $u_r^*u_s$ in either state. Thus even complex cross-spectra and calibrated responses coincide. A definite phase with a reproducible first moment is a different preparation. A known bath temperature or many frequencies with a single prescribed temperature can reject a mismatched halo occupation.
* Vacuum-subtracted energy density is $\omega n/V$. Homogeneous pressure $p=(\dot\phi^2-\omega^2\phi^2)/2=-\omega X_2(t)/(2V)$ has zero mean. Both preparations have $A_2-B_2=4n+2$. Yet the fixed-intensity preparation gives $R_2=(n+1)^2/(2n^2+2n+1)$, equal to $4/5$, $121/221$ and about $0.5000005$ at $n=1,10,10^6$. The missing fluctuation is in the fourth moment. A drive conjugate to pressure differs from driving the linear port twice.
* An equal mixture of vacuum and phase-random coherent intensity $2n$ gives $B_j=2^{j-1}n^j$ for $j>0$. It passes both tests. At $j=3$ the commutator still matches, while $R_3$ tends to $2/3$. More generally Gibbs is the mixture over exponential intensity of mean $n$. Positive $r$-node Gauss–Laguerre quadrature gives a finite mixture of radii matching all intensity moments through $2r-1$, hence all those noise and response tests. For two nodes the intensities in units of $n$ are $2\pm\sqrt2$ with weights $(1\mp1/\sqrt2)/2$. The normalized fourth moment is 20 instead of 24. At general $r$ the squared monic polynomial vanishing at the nodes has zero quadrature sum and strictly positive integral, proving disagreement by order $2r$.

Independent random phasors of intensities $n_i$ in one unresolved effective mode give $B_2/n^2=2-\sum_i n_i^2/(\sum_i n_i)^2$ by pairing phases. A thousand equal contributions already give 1.999. A practical laboratory test needs repeated independent preparations, a calibrated linear response and a quadratic noise measurement corrected for detector noise and ordering. A single long-lived oscillation supplies many cycles but only one amplitude draw. For related state diagnostics see [Measuring the quantum state of dark matter](https://doi.org/10.1002/andp.202200609).

## An independent gravity check for one realization

Take a classical local wave $\phi=\mathrm{Re}(\Phi e^{i\omega t})$, $\omega=m$, and co-located differential log clock reading $y=Kd\phi/M$ with reduced Planck mass $M$. Neglect spatial gradients in the stress, expansion and anisotropic stress. Energy density is $m^2|\Phi|^2/2$ while the pressure peak phasor is $-m^2\Phi^2/2$. In the potential convention $\ddot\Psi=4\pi Gp=p/(2M^2)$, the oscillatory spatial potential obeys
$$
 16(Kd)^2\Psi_{2\omega}=Y_\omega^2,\qquad Y_\omega=Kd\Phi/M.
$$
Use complex **peak** amplitudes. No division by a vanishing clock signal is needed. Sixteen phase samples project the stress and clock independently. In units of their reference peaks, clock amplitudes $1,2+i,0$ yield gravity amplitudes $1,3+4i,0$. A rival with the correct absolute amplitude and reversed phase fails at the first point. A phase-locked second source can pass. The gravitational prediction uses classical wave realizations. Sourcing gravity only by the stationary ensemble mean pressure would remove this oscillation. Transferring quantum pressure variance to gravity requires further dynamics.

For $\rho=0.01$ GeV/cm³, $K=0.35$, $d=10^{-6}$, $M=2.435\times10^{27}$ eV, the code obtains the following. The timing column integrates the isolated Earth contribution with peak $|\Psi|/(2\omega)$, using angular frequency in SI units.

| $m$ in eV | Clock cycles in 24.7 y | Clock peak | Potential peak | Earth peak |
|---|---:|---:|---:|---:|
| $3\times10^{-24}$ | 0.565 | $1.878\times10^{-14}$ | $1.800\times10^{-16}$ | 19.74 ns |
| $10^{-23}$ | 1.885 | $5.635\times10^{-15}$ | $1.620\times10^{-17}$ | 0.533 ns |
| $10^{-22}$ | 18.85 | $5.635\times10^{-16}$ | $1.620\times10^{-19}$ | 0.533 ps |

This reproduces 0.99377 times the normalization of [EPTA DR2, Eqs. 3–4](https://arxiv.org/pdf/2306.16228), within the planned 2%. With $v=10^{-3}$ the characteristic phase spread $v^2\omega T$ stays below 0.000119 rad. Thus this span does not sample independent Earth amplitudes. A local halo density is an input. No cosmological density, expansion history or vacuum energy follows.

A timing residual includes the opposite, delayed pulsar term, propagation and timing fits. The Earth term must be independently isolated and its integration phase undone. Direct changes in reference clocks and pulsar rotation, quadratic material responses, gradients, distance errors and annual nuisances can invalidate a naive comparison. These tests use calibrated durations, spatial locations and a supplied metric. An underlying metric reproducing the same records remains allowed.

The pressure mechanism is established [Khmelnitsky and Rubakov](https://arxiv.org/abs/1309.5888). See also [direct couplings](https://arxiv.org/abs/2205.06817) and [correlated signals](https://arxiv.org/abs/2607.24912). A gravitational-only upper limit cannot be imported as a bound on the joint model. [Hu et al.](https://arxiv.org/abs/2605.02172) found no significant evidence and did not exclude a full scalar component in their analysis. This comparison uses the published normalization and observation span only.

## Exploratory check on published clock measurements

Added after the design. Use eight CSF2 rows of [Schwarz et al., Table II](https://arxiv.org/pdf/2005.07408#page=5) with printed MJD, frequency offset and standard uncertainty transcribed in the script. Fit an intercept, linear trend and sine and cosine at $10^{-22}$ eV by unweighted least squares. In the [0374 specified nuclear model](../LAW-0374/drift.md), $K=-66899/90000$ and the above density and coupling predict a 0.51364 Hz peak in Sr/Cs. This coefficient is conditional on nuclear response assumptions.

Let $l_i$ be the Euclidean norm of the two sinusoid entries in column $i$ of the fit pseudoinverse. If absolute errors are bounded by $3u_i+0.02$ Hz (including rounding of value and uncertainty), and the signal is averaged with nonnegative normalized weights within $w$ days of each center, the true amplitude satisfies
$$
 A\le\frac{A_{\rm fit}+\sum_i l_i(3u_i+0.02\,\mathrm{Hz})}{1-w\omega_{\rm day}\sum_i l_i}.
$$
This follows by the triangle inequality and the maximum signal slope $A\omega_{\rm day}$. Assume the nuisance terms evaluated at the centers are correct within the stated errors. The five-day allowance is a sensitivity check, without reconstructed sampling windows.

| Nuisance and window | Fitted peak | Conditional ceiling | Corresponding $\lvert d\rvert$ ceiling rounded up |
|---|---:|---:|---:|
| Trend, centers | 0.247 Hz | 1.371 Hz | $2.668\times10^{-6}$ |
| Trend, ±5 days | 0.247 Hz | 1.604 Hz | $3.121\times10^{-6}$ |
| Trend plus annual quadratures, centers | 0.158 Hz | 2.111 Hz | $4.109\times10^{-6}$ |

For eight fixed centered Gaussian marginal errors the three-sigma box has at least 97.84% coverage by a union bound, even with dependence. The rows and analysis were selected after inspection and the noise model and windows are unverified. These are sensitivity scales without assigned confidence. There is no detection, joint clock–timing fit or exclusion of the benchmark.
