# What persists when cooling ends?

## An unpulsed initial state

[birth.py](birth.py) evolves the projected radial amplitudes $Y=(rf,rs)$ in a sealed box at 4 GeV. At every step it minimizes over rotation at fixed q. With $h$ the radial spacing, the prescribed overdamped evolution is

$$
dY=-\frac{\partial_Y F_q}{4\pi h}\,d\tau+
\sqrt{\frac{2T}{U\,4\pi h}}\,dW_\tau .
$$

The noise covariance matches unit mobility. The continuum-time grid process targets $\exp(-UF_q/T)$ in the chosen flat amplitude measure. This radial effective process omits the full field measure, local phase transport and angular modes. It assumes instantaneous global charge redistribution. It cannot establish microscopic causality. The diffusion step treats gradients by Crank–Nicolson and local forces explicitly. The bath exchanges energy while charge is set by the constraint. The logged free-energy drop includes entropy. Heat cannot be obtained from that drop alone. A microscopic energy audit would require internal energy $U(F-T\partial_T F)$, bath response and work.

We seed a smooth charged aggregate with a rounded surface, scale it to $\omega=1.04$ and use zero neutral mean or one deliberately biased control. No launch pulse or chosen pulse mode enters. A read requires $O=2\pi h\sum (rs)^2$ below 10 for A or above 500 for B and rotation within 0.01 of the respective static value. Otherwise the event is unresolved. [Logs](birth.log) record counts at 50 and 100 relaxation times, seeds and energy diagnostics.

|At q=12,375|Runs|A|B|Unresolved|
|---|---:|---:|---:|---:|
|Three starting amplitudes, neutral zero, h=0.25|144|144|0|0|
|Second spacing 0.20 and half time step|48|48|0|0|
|Neutral bias $s=1.1 f$|48|0|48|0|

Both reads agree. For 48 independent runs with a common probability, zero failures gives an exact one-sided 95% upper failure probability of 6.05%. There is no statistical model for the relative frequency of these initial conditions in nature. The subsequent long sweep uses transition rates, not a direct extrapolation of 100 stochastic steps or a simulation of structure formation. The nominal prefactor and the Langevin mobility are distinct choices. The overdamped comparison in [theory](theory.md) is closer to this preparation and strongly changes its outcome.

## A general obstruction for any two-state evolution

Write $f=P(B_{\rm end}|A_{\rm start})$ and $r=P(A_{\rm end}|B_{\rm start})$. For an initial B fraction p,

$$
p_{\rm end}=f+(1-f-r)p .
$$

Complete forgetting requires $f+r=1$. If $r\le0.001$ and $f\le0.9$, at least 0.099 of the initial population contrast survives. With the reference numbers at 12,375 the coefficient is 0.639. Two starting populations can yield different present abundances after identical cooling. To erase this dependence while keeping a mixture, the reverse process must be appreciable or the initial distribution must itself be predicted. The reversible equilibrium witness in [Z3](solver.log) clarifies that the result depends on the small reverse rate.

## Does the mixture survive cold tunneling?

The [LAW-0468 Euclidean solver](quantum.py) evolves amplitudes and imaginary phase, imposes the terminal current, and checks integrated charge on each time link. [Two meshes](quantum.log) give suppression exponents 4,538 and 4,500 at 12,375 and 4,455 and 4,417 at 12,400. At the coarser spacing there is one negative direction among the radial and dipole channels checked after phase elimination. Using an attempt rate $\mu/\hbar$, one expected event per 13.8 Gyr needs an exponent above 95.36. The candidate is slow. A lower action, a competing path, thermally assisted tunneling or a later collision could still erase the bit. No actual survivor abundance follows.

## Charge flow makes equal populations unstable

The free energy derivative per physical charge is $\mu\omega$. For two far-separated objects in a common bath, the first-order energy change upon moving one unit from A to B is $\mu(\omega_B-\omega_A)$. At zero temperature, the released energy is 15.69, 29.13 and 30.92 MeV for q of 3,000, 10,000 and 12,375. A spectator, radiation or recoil must take it. On identical branches the first-order terms cancel. The next term for a transfer of $\delta Q$ is $M''(\delta Q)^2$. At 12,375 [two centered differences](transport.log) give $M''=\mu^3\omega'(q)/v^2$ of $-1.18\times10^{-10}$ GeV on A and $-3.96\times10^{-10}$ GeV on B. This is a local energetic preference for unequal charges. Energy ordering alone supplies no transport rate.

For a quantitative rival let a dilute gas exchange charge through $Q-1+X+S\leftrightarrow Q+S'$. The scattering neutral particle can remove binding energy. Take a Maxwell–Boltzmann gas with zero charge chemical potential and frozen cold radius R and chemical cost D. The incident flux per area from the inward hemisphere is $J=T^2(m_X+T)e^{-m_X/T}/(4\pi^2)$ with $m_X=\sqrt{1.5}\mu$. Write $W_+=4\pi(R/\mu)^2 aJ$ and $W_-=W_+e^{D/T}$ by local detailed balance, with sticking probability a including the spectator encounter. The missing charge is in the gas. This is an admissible kinetic rival with an uncalibrated coefficient. It is not a calculation of the cross section or a complete relativistic plasma model.

[transport.py](transport.py) integrates net loss and Poisson fluctuations from 3 to 0.3 GeV. At 12,375 initial fractional loss is approximately $1.205\times10^{13}a$ for A. Keeping the mean loss below 1% needs $a<8.30\times10^{-16}$ in this closure. For $a=10^{-16}$ the predicted rms charge fluctuation is only 0.19 in normalized units versus mean drift 14.9. The linearization is local. Large losses would require new profiles and reservoir depletion.

We next advance A along its changing charge and apply the switching hazard there. After conversion apply the B drift for the remaining sweep. Reverse conversion is dropped at these charges. Interpolate the nonlinear exponent in q within a checked interval, keep the radius and chemical cost fixed only for transport, and compare 1,024 and 4,096 temperature bins.

|Assumed a|Converted|Final q if A|Mean final q if B|
|---:|---:|---:|---:|
|0|35.30%|12375.0|12375.0|
|$10^{-16}$|28.32%|12360.1|12362.6|
|$3\times10^{-16}$|17.73%|12330.3|12337.9|

Here the initial q is the same. Final q varies, so this is a sensitivity test, not a fixed-final-charge mixture. The baseline uses spacing 0.08. A nonzero reservoir chemical potential can cancel drift for one branch, but a single value cannot match two different chemical potentials simultaneously. A credible selection mechanism needs a common microscopic law for energy and charge exchange.
