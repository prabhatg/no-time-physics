# How to tell identical Ramsey curves apart

Two histories give the same results for every uninterrupted experiment starting from a fresh preparation. Their predictions after one phase reversal differ by .47446 in ideal contrast. This is a proposed discriminator of **temporal correlations**. The absolute H12 amplitude is already excluded for independent atoms. No laboratory run was made.

## Two explicit clocks

1. Use the independent Poisson increments of [H12](theory.md).
2. On each preparation draw one uniform $U$ and keep it. Set $N(t)=F^{-1}_{rt}(U)$ where $F_\mu$ is the CDF of a Poisson count of mean $\mu$. The count is nondecreasing since each finite CDF decreases in its mean. Each threshold is crossed once. All counts at any one duration have the same distribution as in H12. The joint increments now depend on preparation age. The extra resources are an initial memory and the age reference.

Insert a resonant $\pi$ pulse midway between two Ramsey pulses. Evaluate the relative phase against the reversing control. The fluctuating count is $2N(T/2)-N(T)$. The independent result is exactly $\exp(-\Gamma T)$ for the magnitude. The uniform-memory rival has, at large $\mu=rT$,

$$
N(T)=\mu+\sqrt\mu Z+o_P(\sqrt\mu),\qquad
N(T/2)=\mu/2+\sqrt{\mu/2}Z+o_P(\sqrt\mu)
$$

with the same standard normal quantile $Z$. In the small-step limit at fixed $\Gamma T$ its echo is $\exp[-(3-2\sqrt2)\Gamma T]$. The deterministic phase cancels and odd cumulants alone cannot distinguish the two by unpulsed contrast.

At $\Gamma T=1$ the two echo predictions are **.367879 and .842339**. [Independent CDF integration](rivals.py) merges the jumps of the two Poisson CDFs and integrates on each uniform interval, with tails clipped beyond at least ten standard deviations plus a buffer. Choosing $x=\arccos(1-1/\mu)$ makes the uninterrupted contrast exact for both. The rival echo increases from .75922 at $\mu=4$ to .8423386 at $\mu=1,048,576$. [Numerical checks](rivals.log)

A reversible static detuning could give perfect echo. A correlated apparatus could imitate either outcome. A fixed-time implementation of the same process including the pulse history reproduces both results. An echo distinguishes specified noise models and cannot settle the origin of time.

## Ranked experiments and decisions

**1. Existing two-level clock with programmed noise, incremental $100–500 if phase control and readout already exist.** Randomize the two histories in blinded blocks, log the externally supplied phase reference, dark time, preparation, midway inversion, analysis phase, flags and detector bit. In a separate calibration verify that both histories produce the same unpulsed contrast for several durations. Set the mean exposure so $\Gamma T=1$, use large counts and verify signal-plus-pulse visibility ≥.8. Rotate the final analysis pulse to the known real axis, without optimizing on the target. Include a zero-noise sequence, reversed phase sign, replayed noise, displaced pulse and skipped inversion. A single independent readout must be recorded as ±1. A whole cloud sharing one noise draw counts as one preparation. Technical correlated noise requires independent resets or a revised error model.

Use 1,100 independent preparations per decision. The readout mean is $A V+d$ with $.8\le A\le1$ and $|d|\le.05$, including phase-calibration errors and unmodeled controls. For the independent hypothesis it is at most .42, for the memory rival at least .622. Reject independence if the mean exceeds .52. Preserve every attempt, including invalid or unresolved records. Any missing bit makes the whole run inconclusive. Require a qualified probability ≤.002 of any loss per run. Under ideal pre-loss independence, Hoeffding gives size ≤.00409 and power ≥.9947 including worst-case missing results. At constant endpoint success probabilities .71 and .811, the binomial size is .0000874 and power ≥.99798. Expected natural log Bayes factor under .811 against .71 is 29.64 for equal-prior point models. These are conditional design figures. Calibration and completeness need separate validation. The logarithmic rate Fisher information is $n(Az e^{-z})^2/[1-(A e^{-z}+d)^2]$ at exposure $z$. At $A=.8,d=0,z=1$ it is 104.31. Without independently calibrated visibility and offset, one exposure cannot identify a rate.

**2. Atomic comparison without injection, incremental $2,000–15,000 on a working optical-clock platform.** First replicate the absolute Sr Ramsey test at 3.615 ms and 12 s. With no independent noise and independently established net contrast at least .8 at the short gate, the same .52 decision also rejects H12 with the conservative bounds above. This retests the failed amplitude. For a weaker residual test alternate two species, repeat with and without an echo, and measure the decay of both sum and difference parity to isolate common returns. A shared rate $c$ adds $c[1-\cos(x_1\pm x_2)]$ on top of independent contributions at $r_i-c$. Separate measurements must control common laser phase, radiative loss, collisions, pulse-induced noise and record selection. At the Sr upper limit an independent residual exponent of one would require at least 11.35 s. Ordinary losses can preclude the required .8 visibility there. No guarantee of .99 power for residual physics.

**3. Interaction and energy test, incremental $10,000–50,000 on an existing programmable ion or atom apparatus.** Prepare the two one-excitation eigenstates, sweep the exchange coupling toward zero and measure swap parity and switching work at fixed time. The [energy inequality](energy.md) quantifies the debit a continuous model must supply. Use the same timing reference to compare equal and unequal binding, and vary the distance independently. The interpretation as a fundamental vacuum effect requires a closed energy audit. All costs are planning ranges excluding platform acquisition, staffing and overhead.

**Algebra control.** With the previous coupled resonator's diagonal stiffness 2 and off-diagonal inertia .2 the two phase rates are 1.403348 and 1.823477 per tick. [Replay](rivals.log) recovers both. Ordinary beating calibrates a reversible control, with no intrinsic loss of coherence.
