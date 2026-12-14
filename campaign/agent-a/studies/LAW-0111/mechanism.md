# Dynamics and limits of the inference

## A force, an avoided crossing and a detector

Write the strip action as the integral of $\langle\psi|i\hbar\partial_\tau-H|\psi\rangle$ in proper time. All units are those of LAW-0110, with $G=c=1,\ \hbar=10^{-4}$ and phases in radians. On a dimensionless Dirichlet strip $-1<z<1$ set

$$H=-K\partial_z^2 I-\frac{1+\lambda z}{2}(\epsilon Z+\Delta X)-fQ Z.$$

The two rails are internal labels at each spatial site. All three functions of position are prescribed. In particular the common spatial variation of bias and hopping is a simplifying constraint. Let $R=\sqrt{\epsilon^2+\Delta^2},\ c_z=\epsilon/R,\ s=\Delta/R$. At zero Q the low and high rotated rail potentials at reflected positions differ by exactly R. This pairs **all** eigenfunctions by reflection. For normalized lowest orbitals p and q put $r=\langle p|q\rangle$. The two logical states are these lowest states, one per rotated rail. They are also the lowest two at the reduced setting. The large initial A gap passes other orbital levels, so preparation there selects a particular rail pair.

Differentiating the normalized eigenvalue equation at zero Q gives $-\partial_Q E_\pm=\pm f c_z$. The transition magnitudes in units of the bare coupling are $r s$ for Z and $r c_z$ for X. Thus a fixed bias change need not imply proportional force. One can scale both bias and hopping while retaining $c_z$. The Z transition is bounded by $\sqrt{1-c_z^2}$ even allowing all orthogonal orbitals. X is a separate rung operator with its drive strength set equal to the bare calibration by assumption.

The inherited A insertion parameter goes from .02 to .02/128. Shell matching converts it into a proper gap ratio 127.68089, **not an exact factor 128**. B remains .00042603428. The bare forces divide .00142805516 and .00114969363 by the calibration cosine at $s=10^{-5}$. These are model calibrations. There are no SI measurements. The independently solved strip matrices use a direct central difference at $Q=\pm10^{-5}$. At 193 sites the largest discrepancy with analytic derivatives and matrix elements is below $3\times10^{-11}$. The 97–385-site overlap ranges are .00000131 and .0000208 or less.

### One-port limit

Read the rotated sign Z after a controlled pulse, with no setting-dependent relabeling or extra rotations. For paired exchange the magnitude of the rotation parameter is at most $1.2s$. The difference in operator norm from the unrotated sign is at most $2(1.2)s$, including convex trigger mixtures. The unmatched ladder edges are unchanged. With only this port each site's two observables differ by at most $4(1.2)s$. For any input state expand the CHSH operator as

$$2 A_0\otimes B_0+(A_1-A_0)\otimes(B_0-B_1).$$

Therefore $|S|\le 2+23.04s_A s_B$. For each diagonal fraction at least .9999 this is below 2.0047. For full shift plus adjoint the ladder norm is at most two. In the interaction picture all rail-diagonal dynamics commute with the final rail sign. Integrating the commutator of the remaining transverse term with the sign doubles the previous difference bound. Even with the slightly relaxed fraction .99989999 the score stays below 2.019. The product bound uses the larger transverse fraction at both sites. This restriction depends on the axis, preparation independence of settings, pulse budget and allowed operators. Arbitrary additional couplings invalidate it.

## Sector propagation

Use the [previous action and geometry](https://github.com/prabhatg/no-time-physics/blob/423fd8624141756d7a98a84564c3a6ff722d6f6f/campaign/agent-a/studies/LAW-0110/mechanism.md). For a self-contained prescription let $s_r(m)=\sqrt{1-2m/r}$ and $F_r(m,u)=m+us_r(m)-u^2/(2r)$. In signature −+++ take static concentric shells at 4 and 10 with regular interior and exterior time normalized at infinity. Define $A=4(1-s_4(.95)), B=10(s_{10}(.95)-s_{10}(1.3))$. For levels a,b of two n-level analyzers, clock labels x,y and centered source level k let $u=a+x,v=b+y,j=(n-1)/2$. Then

$$m=F_4(0,A+R_A(u-j)),\quad M=F_{10}(m,B+kd+R_B(v-j)),\qquad d=.0005680457090088548.$$

This includes the analyzers in the mass. The mean analyzer energy is taken out of ballast. Put $\alpha=s_{10}(M)/s_{10}(m)$, $N_A=\alpha s_4(m), N_B=s_{10}(M)$, $D=\alpha/[2(6+2m\ln((10-2m)/(4-2m)))]$. Use equal initial clock superpositions. The 33-level sine source has a spare level with outgoing shift $1-x$. Local sine ladder amplitudes are $\sqrt{2/(n+1)}\sin(\pi(a+1)/(n+1))$. The preparation assumes fixed relative phases.

The line has unit normalized length and contact centers .25 and .75 with normalized compact cosine-fourth profiles of half-width 1/32. Use the mass-normalized modes of the nearest-neighbor elastic energy and spring-loaded endpoints. For mode frequencies $\omega_j$ and overlaps $J_{ij}$ the driven Hamiltonian in each sector is

$$M+D\sum_j[\hbar\omega_j b_j^\dagger b_j-F_jQ_j],\qquad
F_j=\sum_i N_i f_i c_{zi}\sigma_i J_{ij}/D,$$

where $\sigma_i$ are the two logical signs. Vacuum offsets are removed. At $T=35.84321423$ the complex displacements are $\beta_j(1-e^{-i z_j})$ with $\beta_j=F_j/\sqrt{2\hbar\omega_j^3}, z_j=\omega_jDT$. Their scalar phase is $\sum\beta_j^2(z_j-\sin z_j)-MT/\hbar$. For the same k,u,v the common M phase cancels and D is identical. The overlap is the exponential of minus half the squared displacement difference weighted by $\coth(\omega_j/2\Theta)$, unity weight at zero temperature. The displacement cross phase vanishes within a block. For a cold pulse that mixes blocks we retain the full complex overlaps, including the M phases. The independent exterior implementation sums 34 Gram matrices of dimension 324. Its largest difference in a retained cold block is $2.49\times10^{-16}$ or less. Equal-energy cancellation applies to any common phase function of k,u,v. Removing a time symbol cannot remove phase accumulation in the propagating line.

The common projection undoes the entire free M and free oscillator evolution conditioned on labels, then checks the unshifted source and the initial purified line including both supports. This is a stronger phase correction than the ground-only reference in LAW-0110. Its success probabilities are not directly interchangeable. It requires an ideal inverse for interpretation as an operation. No result is selected on this check. The mixed control sets B to a random fixed polarity independent of the clock, matching the initial diagonal interaction second moment with positive fraction .50000452. It need not match each conditional state or the transverse perturbation.

### Error from allowing real transitions

Extend the free model diagonally to all rotated rail bands. Take the omitted interaction at each site to be $f_i s_i Q_i$ times the rail flip, here $s_i$ denotes the sine of the mixing angle. Use a lapse multiplier of norm at most one, for example a symmetrized scalar lapse on the two sides of the flip. For the uniform bound take the multiplier diagonal in the free rail basis and commuting with the line coordinate. This specifies a perturbation model, with no gravitational transition law derived. Its diagonal evolution from the prepared pair is the solved problem. Duhamel's formula puts the exact unitary on the left of the interaction and the known diagonal evolution on its right. For any time, the thermally purified coordinate has variance $V_i=\sum_j J_{ij}^2\hbar\coth(\omega_j/2\Theta)/(2\omega_j)$. The conditional mean is bounded by

$$B_i=2\sum_{lj}|J_{ij}J_{lj}| f_l\max(N_l/D)/\omega_j^2.$$

Orthogonality of incoming material labels for a fixed site flip then gives a state vector error at most $\eta=T\sum_i f_i |s_i|\sqrt{V_i+B_i^2}/\hbar$. For an initial definite label the transition probability is bounded by $\eta^2$. Any bounded binary correlation changes by at most $2\eta$ and S by $8\eta$. After a common pulse, a leakage probability p is bounded above by $(\sqrt p+\eta)^2$. Use [audit.log](audit.log) with unit lapse ceiling for conclusions. The earlier normBound column uses the maximum populated lapse separately at each contact.

Cold joint tuning gives $\eta=.000141791$ and hot .000373782. At fixed discretization the corrected 256-slice result still has S at least 2.20830 and leakage below .00001944 under this perturbation. Holding the original bridge gives $\eta=.010093$, so achieving both targets is **inconclusive** under that bound. These analytical estimates do not cover continuum errors or missing interactions. The separate Fock check keeps the lowest three line modes, both logical pairs, fixed ground geometry and initial 00. At 11 states per mode it gives flip probabilities $5.58\times10^{-13}$ and $9.09\times10^{-9}$ respectively. It checks the small-transition regime in a reduced system.

## Measurement and energy

For A choose equatorial azimuths 0 and −π/2. B uses azimuth zero and polar angles $\arccos(\pm1/\sqrt3)$. Read + or − rotated rail inclusive of every excited orbital. The first meter couples only degenerate pairs of one clock and its ladder with angle the intended half polar angle times its transition matrix element. The full meter uses the unfiltered local Hamiltonian

$$H_{\rm strip}+R\,n+\frac{\hbar\theta}{2\tau}\xi w(t/\tau)\,X\otimes(i e^{-i\phi}S_++{\rm h.c.}).$$

Here $\theta$ is the polar angle, $S_+$ is the unit raising shift with hard endpoints, and $\xi=.99,1,1.01$ with probabilities .25,.5,.25. Use unit square envelope or $w(s)=2\sin^2(\pi s)$. The maximum dimensionless area is below 1.105. Peak power is unconstrained. The square pulse uses full diagonalization. The smooth pulse uses exact midpoint exponentials in a real ladder gauge. Matrix probabilities include all output levels and both independent trigger distributions. The prescribed pulse envelope, initial phase alignment, isolation at T and final rail projection remain supplied. The meter has a finite energy reference and a classical three-state trigger error model. Its start and end are not generated autonomously.

The signed proper work of adiabatic preparation within each rotated rail at fixed mixing angle is the energy difference in rails.csv. At A the pair costs +.01347311 or −.00632039. The changing-angle bias path requires ideal state following or independent preparation, with no finite-speed actuator included. Retuning precedes coherent preparation. Ground offsets are compensated in ballast. Two nine-level ladders store .00062499 and .00170414 above their lowest levels on average. The mean source deposit is .000284023. The elastic preload assigned inside the static mass is .00000431166 at 512 intervals. During diagonal propagation the free excitation increment .00000002964 cancels the signed bias contribution. An abrupt switch off therefore needs that mean energy. The endpoint excitation energies are about $2.10\times10^{-10}$ each. No support or switch is erased for free.

Each resonant clock energy change has the opposite analyzer change. For full pulses the work columns give the change in combined free energy between times with zero drive, including switching. Negative work means net recovery. For the corrected 128-slice pulse, equally weighted settings and degenerate classical memories, local erasure without side information costs at least 1.10547 in units of $k_B T_{\rm bath}$, compared with .97262 for joint erasure given the settings. These are entropy limits. No energy model for a full actuator, reset of phases, triggers, source and thermal environment or lossless transport to the local laboratories is claimed.

## Gravity, reference comparisons and open controls

The separate classical radial action has conjugate pair $\phi,p$, fixed reflecting walls 4 and 10, initial interior mass .95, Hamiltonian $F_{10}(m(10),B)$ and constraint $m'=(1-2m/r)(p^2/r^2+r^2\phi'^2)/2$. The same linear exterior energy normalizes both cosine-sixth packets of half-width .45 at 7 with $p=\pm r^2\phi'$. The sign changes the current. See [gravity.py](gravity.py) and [radial.py](radial.py). Reversing it changes the inner lapse over the ensuing flow. The hot line energy is a scalar transfer only. No claim follows for the gravitation of the quantum state. In particular the thermal stress and the drive power have no dynamical feedback in the line run. No independent radar calibration or time-free generator was introduced.

Related comparisons include [Paterek et al. on finite references and Bell tests](https://arxiv.org/abs/1004.5184), [Åberg on energy ladders](https://arxiv.org/abs/1304.1060), [Reeb and Wolf on erasure](https://arxiv.org/abs/1306.4352) and [Maliborski on the radial cavity](https://arxiv.org/abs/1208.2934). The equations above define a distinct constructed model. No primary measurement has a justified mapping to these dimensionless parameters.
