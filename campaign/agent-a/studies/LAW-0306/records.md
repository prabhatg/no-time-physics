# What can an observer recover?

[Adversarial tests](attacks.md) · [Tomography](tomography.py) · [Shots](tomography.log) · [Clock and curvature](geometry.log) · [Optical budget](scales.log)

## Which preparation supplies coherence?

The shell is spanned by flux modes grouped by $j=|n|$, each tied to a unique work value $M-j^2$. A product vector confined to it lives at a single j. An odd winding changes j. Thus a separable field and work system at fixed total energy gives zero odd visibility. The equal superposition of ±1 has second coherence 1/2 at a single work value. An unrestricted product of equal superpositions of 0 and 1 in each register has a resonant 0→1 term of 1/4 across the whole preparation. Its projection onto one shell can be entangled. The fixed-shell hypothesis matters.

For a mixed state denote its blocks between groups by $C_{ij}$. Partial transpose on work moves each off-diagonal pair into an orthogonal pair of mismatched sectors where its eigenvalues are ± the singular values of $C_{ij}$. The diagonal blocks are positive. Negativity therefore equals $\sum_{i<j}\|C_{ij}\|_1$. Only adjacent blocks contribute to $\Gamma_1$. After aligning the phase, their contractions have operator norm one except for the row joining 0 to ±1 which has norm $\sqrt2$. This gives $|\Gamma_1|\le\sqrt2\,\mathcal N$. It is tight for amplitudes $(1,\sqrt2,1)/2$. The code compares the full partial transpose with the block formula on 160 random mixtures. The spin entanglement sent from the source is a different resource.

## Time instrument

Store the loop and work separately **before** the gate. In the idealization each subsystem has a uniform lapse, with local energies defined at the common gate. Neglect field gradients, recoil and support dynamics during storage. Reunite before transfer. The dimensionless relative phase is $\tau=\epsilon(\tau_E-\tau_B)/\hbar$. The common phase from M cancels. The complex readout with a consistent choice of spin quadratures is

$$\Gamma_q(\tau)=\sum_{n=-K}^{K-q}\rho_{n,n+q}\exp[i(2nq+q^2)\tau].$$

An equal delay on both systems is invisible. Timing after the gate acting on the discarded degrees alone is invisible too. Unequal lapse at the gate itself would require including the source of the redshifted work imbalance. A flat fractional detuning of 1/128 exactly matches the chosen lapse experiment. Rescaling ε and both time intervals inversely preserves the data.

At M=9 the first winding vanishes at π/4 and π/2, and reverses sign at π. The second revives to .743718 at π/2. First winding XX Fisher information is zero at zero delay and 3.88562 at π/8. The complete pure reference has $4\,\mathrm{Var}(n^2)=24.02944$. Thus operational phase information exists, is periodic, and needs an external phase unit or reference to yield a duration. No absolute time from order is demonstrated.

For each q sample $\tau_j=\pi j/(qG)$, $j=0,\ldots,G-1$. Multiply by $\exp(-iq^2\tau_j)$ and invert the discrete Fourier series. Frequencies n are distinct modulo G if $G\ge 2K+1-q$. With populations measured independently and both spin quadratures, q=1…2K reconstructs the whole density matrix. A calibrated winding phase is essential. A rephasing by $e^{in\alpha}$ is invisible with compensating analyzer phases. This freedom is a reference convention, not evidence for a new gauge charge.

Both G=4K+1 and 2K recover 160 positive matrices to less than $10^{-10}$ maximum entry error in the noiseless numerical test. At K=3, 10,000 independent shots per quadrature on 36 grid points plus exact supplied populations give maximum error .01123, Frobenius error .03677 and a **negative** minimum eigenvalue −.01748. The unconstrained shot inversion fails physical positivity. The raw result is retained.

## Independent distance instrument

Four edges of supplied unit length and four of length two have the same charged hop count and the same zero-delay spin readout but spans around the loop of 4 and 8. Seven edges of length 4/7 and sixteen of length 1/4 both total 4 with different counts. At a common speed u flight records would read 4/u and 8/u in the first case. No such speed is fixed. These are identifiability controls on labelled networks with ε fixed by hand. They do not establish a continuum equation relating gauge energy to physical circumference. Paths of equal length can also have different storage phases. No universal rod follows.

## Stress, focusing and curvature

The isolated electric transfer changes the two local energies by $+\epsilon h,-\epsilon h$ per attempted orientation on average. The external Newtonian compact-source model predicts
$$\Delta\Phi=-G\epsilon h(1/r_E-1/r_B)/c^2.$$
The monopole cancels. At distances (1,2) and (100,101) the dimensionless coefficients are −.371859 and −.0000736355. Dephasing with identical populations gives the same mean. For a real extended system one needs supports, field stresses, binding and the work carrier. The Hamiltonian here supplies energy accounting only.

The surviving finite source can alternatively populate a null pulse of given cross section and longitudinal profile. With the [305 continuum assumptions](../LAW-0305/sources.md), $T_{uu}=s^2+e_{\rm EM}^2$ for the free scalar and electromagnetic profiles. Splitting into k equal independent output paths divides that local mean stress by k. No additional relative coupling is fitted. Then $a''=-4\pi G T_{uu}a$ with initially parallel rays. At calibrated $z_1^2=.04$, k=4 gives $\cos(.1)=.995004$ against $\cos(.2)=.980067$ for full energy followed by loss. Compare equal scalar and electromagnetic stress at fixed k as a transfer check. The scalar history amplitude supplies neither this tensor nor G. No derivation ties null energy to the loop's ε.

**Scale check from B.** In the parent null-coordinate convention, $z^2=4\pi G I L^2/c^5$ with I the energy flux and L the corresponding phase distance. For $10^{12}$ W/m² this is $3.46\times10^{-40}$ over 1 m and $3.46\times10^{-34}$ over 1 km. Reaching .04 requires $I L^2=1.155\times10^{50}$ W, or $1.075\times10^{19}$ m at that intensity. An ideal plane profile over that length is an extreme assumption. The 1.49 percentage-point screen separation is a gravitational thought experiment. Photonic simulation would impose the focusing.

The null patch has R=0. For a genuinely different curvature use prescribed spatially flat de Sitter with $R=12H^2$ and
$$\ddot f+3H\dot f+(k^2e^{-2Ht}+m^2+\xi R)f=0,\quad (f,\dot f)_0=(1,0).$$
The two flat-degenerate choices ξ=1/6 and 1/2 would be distinct at fixed mass in this patch. Give the second a nuisance mass instead. Pairs $(m^2,\xi)=(1,1/6),(.84,.5)$ agree at H=.2 for **every** k. At H=.35 and time 2, the homogeneous values are .0362503 and −.1055083. At k=1 they are −.2188794 and −.2975806. Two numerical integrators agree within $10^{-9}$ and k=0 has an analytic oscillator control. Flat space also separates the retuned masses. Two distinct curvatures fix the two affine coefficients if effective masses can be measured. This tests transfer on a background. The coupled nonzero-trace metric response remains unsolved.

## Three photonic readings

Retain [305's loss test](../LAW-0305/measurements.md) of 128 independent paired runs, about 386,000 unique tags. Use the same tags before and after random halving or removal of one spatial half. Fourth-root count duration changes by −.1591 under random loss. The overlap ruler d/T changes by about −.1835 under the spatial mask. With random loss the pilot gives |bias|+5 SE ≈ .00335 for d/T. Endpoints and the initial density calibration are supplied.

For a third statistic use the fraction q of unordered comparable pairs, with **fixed optical** endpoints, distinct from fixed affine endpoints above. From the [parent calculation](../LAW-0305/sources.md), $q(0)=1/10$, $q'(0)=-2/525$, $q(.04)=.09985117532016$. Exact rational bounds from the alternating moments are rerun. In flat space a point's conditional probability of comparison is
$$p=(1-x)^2[w^2 y^2+(1-w)^2(1-y)^2]$$
with independent $w\sim{\rm Beta}(2,2),x\sim{\rm Beta}(1,2),y\sim{\rm Uniform}(0,1)$. Thus $E[p^2]=1/50$. Pairs sharing one point have covariance .01. Disjoint pairs have zero covariance. Counting overlaps gives
$$\mathrm{Var}(\hat q)=\frac{2q(1-q)+4(N-2)/100}{N(N-1)}=\frac{2N+5}{50N(N-1)}.$$
With 2,048 independent tags per single diamond and 128 runs, SE=.000391 against a known null. For five nominal standard errors at flat noise plan **22,084 runs** (45,228,032 events) against a calibrated null, or **44,167 runs per arm** with an independent reference (180,908,032 events total). Pairing identical simulation quantiles can dramatically reduce this. Physical covariance, tag jitter, efficiencies and alternative variance require measurement. The short clock and ruler pilot cannot resolve this curvature shift under the independent design. A fundamental metric and density yielding the same order statistics passes all three readings.
