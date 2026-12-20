# Can the same events set both a clock and the wave response?

[Design](milestoneplan.md) · [Clock calculation](ticks.py) · [Results](ticks.log) · [Two-readout prediction](cross.py) · [Direct sums and trials](cross.log) · [Kernel](nonlocal.md)

**Two different questions.** An observer can estimate old elapsed times by comparing counts. A dynamical clock must also determine which phase the observer will record next. Requiring the latter sharply constrains the use of counts. Everything here assumes a given metric and Poisson intensity. The joint response below is an exploratory extension after the initial clock and kernel tests.

## A failed evolution rule

A flat four-dimensional diamond with proper span T has mean count $\mu=\pi(cT/\ell)^4/24$. The random phase $\omega T N/\mu$ is unbiased with variance $v=(\omega T)^2/\mu$. For two equal volumes sharing a fraction s, the characteristic function of the phase difference is $\exp[-2(1-s)\mu(1-\cos(\omega T/\mu))]$. Common events cancel. At fixed calibrated T the one-count relative RMS is $1/\sqrt\mu$ and the large-count fractional error of the fourth-root estimator is about a quarter as large.

Split the path at its midpoint. The two subdiamonds are disjoint and each has mean $\mu/16$. Each half phase uses eight times the original multiplier. The sum has variance 8v and covariance v with the full reading on the very same sample. The mismatch has variance **7v**. The numerical ratios are .996, 7.952, 6.964. Arbitrary placement of an unobserved subdivision changes evolution. This rules out this assignment as an autonomous additive clock, while leaving endpoint estimators intact.

## A consistent time process with an energy problem

Instead transport a constant proper three-volume $V_3$ with the body. Disjoint tube segments are additive, with rate $r=cV_3/\ell^4$. This costs a velocity field, shape, resolution and non-overlap conventions. Let independent ticks give phase kicks with $a+ib=E e^{i\phi}$. With no deterministic drift, mean complex coherence is $\exp[(-\gamma+i\Omega)T]$ with $\gamma=r(1-a)$ and $\Omega=rb$. This is related to [Milburn's stochastic evolution](https://doi.org/10.1103/PhysRevA.44.5401). The unit disk yields
$$
 \Omega^2+\gamma^2\le 2r\gamma, \qquad
 \Gamma=\gamma_1+\gamma_2\ge\Omega^2/r
$$
for two independent clocks of equal rate and equal measured frequency. Large wrapped jumps cannot avoid the inequality. For equal common kicks on a fraction s of the marks the differential exponent instead has factor $1-s$. An independently supplied coherent rotation need not pay this price.

Now hold an interacting Hamiltonian H fixed on a finite sector. A random unitary jump generator has $\mathcal L^*H=\sum r_j(U_j^\dagger H U_j-H)$. Cyclicity gives
$$
 -2\operatorname{Tr}(H\mathcal L^*H)=\sum_j r_j\|[U_j,H]\|_F^2 .
$$
A Hamiltonian commutator contributes zero to this trace. Thus mean energy conservation for every state forces **each active kick to commute with H**. For diagonal phase kicks this equates the phases on the ends of each nonzero matrix element. The one-pump sector and four outgoing paths form a connected star. Independent site kicks cannot generate relative phases there without an energy account. In model units their drift at the lowest eigenstate of the driven block is +.157878. A common phase or a global function of H has zero drift. At area .8 a path dephasing rate of 1 changes conversion from .514600 to .410377. This calculation concerns a dressed finite sector during the pulse. It says nothing by itself about heating the field vacuum. A conserving environment, state-dependent update or an energy eigenbasis can change the result. In particular an isolated clock can use energy-diagonal kicks while an interacting source requires a new check.

## A conditional experimental screen

[Clements et al., Eq. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC8646206/) infer an ideal instability coefficient $A=(1.8\pm.5)10^{-16}$ from two Al⁺ clocks at 8 s. Use seconds and $C=1/(A\Omega\sqrt{8})$ with the [optical frequency](https://www.nist.gov/publications/measurement-27al-and-87sr-absolute-optical-frequencies) 1121015393207859.50 Hz times $2\pi$. Assume all optical phase comes from independent ticks in the lab time standard, ideal parity amplitude at most .5, independent phase noise, no selection, and every other effect can only reduce contrast. Then $C\le .5\exp(-8\Gamma)$. We deliberately give the new mechanism the whole loss budget.

The central input gives $1/r\le1.47115\,10^{-33}$ s. Raising A by 1.644854 quoted errors as a Gaussian sensitivity scenario gives $C\ge.191408$, $\Gamma\le.120026$ per second and $1/r\le2.41930\,10^{-33}$ s. The Arb enclosures refer to arithmetic at these inputs. Bootstrap errors on a transformed contrast do not supply a new 95% bound on spacing. No original data were refit.

* Assuming $V_3=\ell^3$ gives $\ell\le7.253\,10^{-25}$ m, or $4.49\,10^{10}\ell_P$. For Planck ticks the minimal log loss at this duration is only about $2.14\,10^{-11}$.
* With a fixed cubic nanometre the same observation instead permits $1.02\,10^{22}\ell_P$. A common reference, unknown shared noise or independent deterministic phase removes the simple inference. No geometry fixes the tube choice in this study.

## A dimensionless prediction with opposite signs

Take a fixed interval of proper four-volume V with two external endpoint marks. Its interior B and a clock region A have equal mean count $\mu=V/\ell^4$ and shared fraction s. The clock can be an additive tube of equal volume. Compare that clock to a **separately read** signed scalar response proportional to the [smoothed layer coefficient](nonlocal.md) $f(N_B,\epsilon)$, where $\xi=V/L_k^4$, $\epsilon=\xi/\mu$. Denote $F(t)=e^{-t}H(t)$, $H(t)=1-9t+8t^2-4t^3/3$. Poisson thinning gives $Ef=F(\xi)$. Condition on B. Then $E[N_A\mid N_B]=(1-s)\mu+sN_B$. Differentiating the Poisson sum in μ at fixed ε gives
$$
 C_\xi=\operatorname{Cov}(N_A/\mu,f/Ef)
   ={s\over\mu}\,{\xi F'(\xi)\over F(\xi)} .
$$
For the **same** intervals vary the smoothing length. At $\xi=1/4,1$ the slopes are $215/148,-13/4$. Thus $C_{1/4}/C_1=-215/481$ when overlap is nonzero. Magnitudes scale as $\ell^4/V$. At full overlap the leading relative variance at 1 is $169/(16\mu)$, so the correlation approaches −1. Independent samplers with identical marginals give zero at both settings. Direct Poisson quadrature checks four doses. Independent additive zero-mean readout noise leaves the covariance unchanged. Unknown correlated gains can create it.

**Actual phase readout instead of access to counts.** Let $Z$ be the complex phase factor accumulated by the additive clock. For independent tick marks with mean complex multiplier z, $EZ=\exp[\mu(z-1)]$. Conditional on B each of its points also lies in A with probability s. Thus $E[Z\mid N_B]=e^{(1-s)\mu(z-1)}q^{N_B}$ with $q=1+s(z-1)$. Exponential tilting of the same Poisson sum gives the exact finite prediction
$$
 {E[Z f]\over EZ\,Ef}-1={F(\xi q)\over F(\xi)}-1 .
$$
This requires nonzero means, independent marks from the kernel thinning, and separately calibrated backgrounds. Constant complex gains cancel. The unwrapped log of the clock mean and the mean count fix q without a cross fit. For a single deterministic jump angle, $|z|=1$, the clock alone even gives $\mu=|\log EZ|^2/(-2\Re\log EZ)$ if all damping is due to the ticks. That equality fails for a distribution of angles or an unknown visibility.

At μ=64 set $\phi=\arcsin(3/64)$, giving mean fringe phase 3 and contrast .932066. Measure a binary Ramsey quadrature at this phase with conditional mean $\sin(N_A\phi-3)$. Multiply by $f/Ef-1$ and divide by the calibrated contrast. The resulting imaginary parts are as follows. Parentheses give one synthetic standard error, using 100,000 trials at each overlap with shared trials across the two filters.

|Shared fraction|Predicted at ¼|Synthetic at ¼|Predicted at 1|Synthetic at 1|
|---:|---:|---:|---:|---:|
|0|0|.00024 (.00062)|0|−.00060 (.00138)|
|½|.03407|.03478 (.00061)|−.07620|−.07775 (.00136)|
|1|.06817|.06913 (.00058)|−.15260|−.15470 (.00129)|

The simulation computes f from B, so it checks arithmetic and a possible readout. **A physical experiment must obtain f independently**. Recomputing the response from counted events would build in the answer. The exact isolated coefficient is neither a full propagator nor a gravitational observation. Two tunable filters, fixed proper volume, frequency, overlap and an independent gain and noise audit are substantial assumptions. A continuum metric with shared Poisson electronics reproduces the entire result. A closed interacting derivation that forces the two readouts is missing.

## Absolute scale requires unconditional exposure

For the [follow-up](https://github.com/prabhatg/no-time-physics/pull/760#issuecomment-7892690128), imagine a vacuum diamond delimited by two inertial laser triggers at independently timed proper span T with full aperture, controlled curvature, and known independent registration probability η for *each fundamental event*. Then $V=\pi(cT)^4/24$ and the recorded count has mean $\eta V/\ell^4$. Invert the equal-tail 95% Poisson interval for that mean. In a design example with 10,000 registered events, the [95% intervals](reverse.log) for $\ell/V^{1/4}$ are [.099511,.100494] at unit efficiency and [.031468,.031779] at .01 efficiency. These are hypothetical exposures. No detector has been established here that recognizes each fundamental mark. An unknown efficiency is exactly degenerate with density. Conditioning instead on the total count discards this absolute information.
