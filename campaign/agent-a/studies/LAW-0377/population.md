# Identical equilibrium records at every load, different responses to one ramp

[Design](populationplan.md) · [Exact and Arb checks](population.py) · [Output](population.log)

**A known force couples to the same measured coordinate in both devices.** Their entire instantaneous port phase-space distributions agree at every spring load and temperature. At one load even all undriven histories on a prescribed time grid coincide. A linear ramp between two such observations yields a second-port displacement of 45/392 in one device and zero in the other. Both devices obey equilibrium linear response with the appropriate temporal data.

## Boundary of the prior argument

[0376](../LAW-0376/release.md) mixes two equally populated sectors. Direct calculation reproduces $r^2=1/[(TA+1)(TB+1)]$ for thermal energy T. Its Gaussian interpretation gives −9/385 instead of the frozen zero response. A single-port excess kurtosis of −9/1352 distinguishes the example. The limitation of correlation alone is real. Adding all position moments still leaves a different ambiguity.

## A conservative pair

Take two calibrated unit-mass coordinates x, momenta p, positive definite stiffness K including any loads, and a scalar charge q. Let

$$
H_0=\tfrac12p^Tp+\tfrac12x^TKx+\tfrac12(q-d^Tx)^2,\qquad H=H_0-f(t)x_1 .
$$

The **frozen** device conserves q after preparation. Its phase space is the union of fixed-charge mechanical sectors. For an explicitly canonical realization make q the momentum of a cyclic angle of period $2\pi$. Hamilton's equations conserve q exactly. The **mobile** device has q as a coordinate with conjugate momentum P and adds $P^2/(2L)$ for finite $L>0$. This auxiliary mode stores energy. Both are bounded below at each fixed force. During the drive the actuator supplies power $f\dot x_1$ to the undriven Hamiltonian, with P's energy included when present.

Prepare each device independently at zero force from its global classical Gibbs measure, including a fresh charge on each trial. Integrating the extra angle or P gives only a constant. Given x, q is Gaussian with mean $d^Tx$ and variance T. Thus the joint law of $(x,p,q)$ agrees exactly at **every** $K,T$, including all positive diagonal loads. The marginal law of x is Gaussian with covariance $T K^{-1}$ and p is independent with covariance $TI$. Neither known gains nor fourth moments nor a one-time charge observation suffice. For a changed load the global Gibbs preparation must be repeated. A single long record in a frozen sector does not generate this ensemble.

Re-equilibrating every degree of freedom at fixed force gives $K^{-1}e_1 f$ in both models. More generally, for a prescribed linear perturbation $-fx_1$, an isothermal re-preparation multiplies the observed position density by $\exp(fx_1/T)$ and renormalizes it whenever the integral exists. Under these conditions a complete position law fixes the new equilibrium even outside the Gaussian class.

In a frozen sector the stiffness is $J=K+dd^T$, and the relaxed displacement increment is $J^{-1}e_1 f$. In the isolated mobile device slow forcing from a stationary zero-force ensemble gives the fully relaxed **mean** because the equations are linear with strictly positive frequencies. There is no assumed irreversible equilibration of an isolated oscillator. The missing term in frozen response is

$$
K^{-1}-J^{-1}=\frac{K^{-1}dd^TK^{-1}}{1+d^TK^{-1}d}.
$$

It equals the covariance of conditional means divided by T. Knowing this decomposition still requires knowing which charges stay fixed. The difference is positive semidefinite, yet its off-diagonal element can have either sign. Compare [0376's source convention](../LAW-0376/qft.md) and the known [long-term memory distinction](https://arxiv.org/abs/2112.02903).

## Exact finite-duration discriminator

Use $K=4I$, $d=\sqrt{45/2}(1,-1)^T$, $L=1/16$. The common coordinate $(x_1+x_2)/\sqrt2$ has angular frequency 2. At fixed q the difference coordinate $u=(x_1-x_2)/\sqrt2$ oscillates at 7 around a charge-dependent mean. In the mobile device the unit-inertia coordinates $(u,q/4)$ have stiffness

$$
D=\begin{pmatrix}49&-4\sqrt{45}\\-4\sqrt{45}&16\end{pmatrix}.
$$

The frequencies are 1 and 8. The squared projections of u on these modes are $5/21,16/21$, from $(64I-D)/63$ and its complement. These numbers came from a search for commensurate modes. They require tuned dynamics.

Sample $(x,p,q)$ every $\tau=2\pi$ at zero force. Both return exactly to their initial values, and every joint law on this grid agrees. This includes the apparent static component of all sampled spectra. This temporal equality concerns the specified unloaded setting only. It requires point samples, unchanged apparatus and exact frequencies. It gives no equality of continuous trajectories.

Ramp $f(t)=t/\tau$ from zero to one. A unit-mass mode of frequency n has final mean displacement per unit projected force

$$
g(n)=\frac{1-\sin(n\tau)/(n\tau)}{n^2}.
$$

All final mean velocities vanish here. The second-port mean is half the difference between $g(2)$ and the weighted difference-mode values. Replacing that difference by a sum gives the first-port mean. Integrating the supplied power gives half the latter as mean work. Subtract each trial's initial port reading from its final value. Ideal linear recurrence cancels the initial thermal displacement exactly. No final result is used for calibration.

|Isolated device|Ramp cross displacement|Mean supplied work|Cross displacement on sudden unit step at the same endpoint|Passive $\langle x_2(\pi)x_1(0)\rangle/T$|
|---|---:|---:|---:|---:|
|Frozen|45/392|53/784|0|1/49|
|Mobile|0|1/8|0|5/21|

At ±1% ramp duration error, $|\sin(n\tau)/(n\tau)|\le1/99$ by comparison with the nominal integer period. Thus each cross reading differs by at most $1/396$. The clock is supplied. An independent passive reading at half a period distinguishes the devices. In fact the classical step formula is $[C_{21}(0)-C_{21}(t)]/T$ for connected correlations, so the equal endpoint step response is required. A ramp averages this expression over intermediate lags. Full temporal correlations at known temperature determine the linear response to this specified source. A time-varying conditional reading of q or even a reliably observed change in q can also disprove freezing. The characteristic failure of coarse sampling is related to [system aliasing](https://arxiv.org/abs/1605.06973).

## A circuit test

Connect four parallel branches between the same nodes. Two contain identical series capacitor–inductor pairs. Take their mesh charges $q_1,q_2$ in opposite senses. A third branch is a shared capacitor with charge $q_1-q_2-Q_s$ up to initial offsets. A fourth is a shunt inductor carrying $\dot Q_s$, open for the frozen device. With the shunt open the central node's net isolated charge supplies the frozen offset. Use equal initial Gibbs distributions of the capacitor charges and branch currents present in each configuration. Temporary noisy conductances or independent calibrated random preparations can provide the initial charges. Disconnect preparation circuits without resetting the floating-node charge. Include switch injection, leakage and any energy removed from a shunt in that preparation budget. Do not open a current-carrying inductor as part of the proposed drive.

Use $L_p=10$ mH, $\Omega=10^4$ rad/s, $C_p=1/(4L_p\Omega^2)=250$ nF, $C_c=2/(45L_p\Omega^2)=44.444\ldots$ nF and $L_s=45L_p/32=14.0625$ mH. In time units $1/\Omega$ and charge units $q_*=(1\,{\rm mV})/(L_p\Omega^2)=1$ nC, $x_i=q_i/q_*$ and $q=\sqrt{45/2}Q_s/q_*$. The energy unit is 1 pJ. The shared capacitor and shunt then give precisely the stated kinetic and potential terms. Series voltage on port 1 couples directly to its mesh charge. Read port 2 with the indicated polarity on its local capacitor.

A 1 mV ramp over 628.319 µs predicts **459.18 µV versus zero**. The duration-error bound costs at most 10.11 µV. At 300 K the model's single-port thermal rms is 0.129 µV. Resolving the passive distributions requires substantially better instrumentation than resolving the ramp. The estimated energies, currents, temperature and times are external dimensional inputs.

An exploratory calculation adds equal series resistance-to-inductance ratios in the active branches. Each mode obeys damped linear dynamics, with the corresponding equilibrium noise needed to maintain a thermal state. At $R/L=2000$ s⁻¹ the predicted mean readings are 457.67 and 4.30 µV. Loss generally destroys exact passive recurrence. Independently measure component tolerances, source resistance, parasitic capacitance and meter loading. Reverse the drive, monitor the shunt, randomize configuration and test the half-lag before attributing discrepancies. No hardware measurement is claimed. Electrical boundary conditions affecting mechanical stiffness are also familiar in [shunted piezoelectric devices](https://www.sciencedirect.com/science/article/pii/0022460X91907629).

The surviving ambiguity concerns which degrees of freedom respond and which lags were observed. The model uses a supplied time parameter, energy scale, charge standard and lumped connectivity. It derives no metric length, absolute duration or gravitational coupling. A fundamental metric with the same records remains possible.
