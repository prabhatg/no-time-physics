# Finite laboratory test of the three-setting obstruction

The exact proof [filters an entire line](rank.md). An experiment has bounded controls, so we derive a positive lower bound on a finite set of filtered responses. This is an exploratory diagnostic, not data. The numbers below are in calibrated control units.

## Analytic bound

Normalize $\|A\|\le1$. Choose center Ω and half-width w with Ω > w > 0. The triangular filter $\phi(p)=(1-|p-\Omega|/w)_+$ has inverse kernel

$$
k(t)=\frac{w}{2\pi}\mathrm{sinc}^2(wt/2)e^{-i\Omega t},
\qquad \mathrm{sinc}(s)=\sin(s)/s .
$$

It has unit L¹ norm and a one-sided frequency window. Use the filtered positive measure from the rank proof, of mass M. Let E be its **conditional mean** of $p_1+p_2$, assumed finite for this quantitative result. Fix $a>b_A$ and $\beta>a$. On the upper half-plane put $g(z)=F(z,-\beta^2/z)$. Both arguments are in the upper half-plane so $|g|\le M$. At $z=i\beta$ positivity and Jensen give $g(i\beta)\ge M e^{-\beta E}$.

On $a\le|x|\le\beta^2/a$, both real arguments have absolute value at least a with opposite signs. Their harmonic weight viewed from $i\beta$ is

$$
h=\int_{a\le |x|\le\beta^2/a}\frac{\beta\,dx}{\pi(x^2+\beta^2)}
=1-\frac4\pi\arctan(a/\beta).
$$

Write L for the supremum of $|g|$ on these two intervals. Apply the subharmonic mean bound to $\log|g|$ (regularize zeros or use the disk map centered at $i\beta$). The boundary is bounded by L on the arcs and M elsewhere, so $g(i\beta)\le L^h M^{1-h}$. Consequently

$$
L\ \ge\ M e^{-\beta E/h}.
$$

This correlated pair of settings keeps both shifts finite. It does not require independence of the three frequencies. The exponential cost is important. When aE is large this test becomes impractical.

## From a supremum to actual controls

Cut off the integral at $|t|\le T$. Since $|D|\le2$ and $|k(t)|\le2/(\pi w t^2)$ the uniform truncation error is at most $8/(\pi wT)$. On either interval the exact boundary function has derivative bounded in magnitude by $ME\max(1,\beta^2/a^2)$. This follows by differentiating the Fourier integral. With grid spacing Δ including both endpoints one grid point therefore has a truncated complex response at least

$$
M e^{-\beta E/h}-\frac8{\pi wT}
-\frac{\Delta}{2}ME\max(1,\beta^2/a^2).
$$

Set a = 1, β = 2, Ω = 2, w = 1, T = 64 and Δ = 1/8. Require independently established $b_A<1$, $M\ge.4$, $E\le.1$ and $M\le1$. The first term is at least .245491, truncation costs at most .039789, gridding costs at most .025. The 50 settings use $x\in[1,4]$ and its negative, with $y=-4/x$. At least one has **magnitude ≥ .18070**. The exact no-influence rule instead requires zero throughout. These are incompatible predictions. Unless all prerequisites are calibrated, a discrepancy cannot be assigned to dimensionality.

[Computation](window.py) · [Log](window.log). Includes harmonic-weight quadrature, nine kernel checks, 200 synthetic positive spectra and a direct time-domain commutator integral. These are arithmetic tests of the bound. The samples do not obey exact opposed-shift locality, precisely the point.

## A conservative measurement design

For an accessible Hermitian unitary A with $A^2=I$ set $B=A_H$. Choose a random sign σ and apply $\exp(-i\sigma\pi A/4)$ to the initial state. Then measure B, outcome b in ±1. The difference in expectations between the two settings is $i\langle[A,B]\rangle$. Thus $2\sigma b$ estimates this real quantity. This uses a specific intervention that must be physically implementable. The mathematical theorem itself only needed bounded Hermitian probes.

Draw t from $|k(t)|$ on the truncated interval, with remaining probability assigned to a zero contribution. Include the complex phase of the kernel and the known factor −i. Independent runs for each quadrature give bounded real variables in [−2,2]. If drawing from a conditionally normalized density instead, multiply by its retained mass. Reset the same ground state each time. Account for all shots and monitor drift. Spectral calibration, timing and offset errors need their own error budget.

For the general grid test reject the simultaneous zero response if any absolute quadrature estimate exceeds .08. At 12,380 independent trials per quadrature, 1,238,000 total, Hoeffding and a union bound give familywise size at most .009995. At the stated alternative one component has absolute mean at least $.18070/\sqrt2$, giving power at least .9707. The design is intentionally conservative. For one setting the expectations of the two quadratures provide at most two independent real constraints. They do not identify a general spectral measure.

A three-mode simulator with independently tunable positive generators is a way to test the inequality, not a direct measurement of the rank of spacetime. The finite estimate tests ground-state response only. The all-state statement requires an operator argument.

## A stronger one-pair test when the conditional mean is small

For the specific low-frequency calibration above there is a simpler choice. Take $(x,y)=(a,-a)$. Since $\cos u\ge1-|u|$ and both frequencies are nonnegative,

$$
\mathrm{Re}\,F(a,-a)\ge M(1-aE).
$$

The finite cutoff therefore leaves a **signed real response of at least .320211** at a = 1, before apparatus errors. The bound uses M ≥ .4 and E ≤ .1. Only one quadrature is needed. The general analytic scan remains useful when aE ≥ 1 and this simple lower bound is vacuous.

Use the same sign protocol, and multiply $2\sigma b$ by $-\sin(2t)$ for the real quadrature. The target expectation is the real part of the truncated integral. Choose **this test alone** before collecting data. At 1,656 independent trials reject zero for absolute mean above .16. For observations in [−2,2], size is at most $2\exp(-1656\times.16^2/8)<.01$ and power is at least $1-\exp(-1656\times(.320211-.16)^2/8)>.995$. There is no simultaneous size guarantee for selecting between designs after seeing observations. The counts exclude independent checks of the spectrum and localization allowance. A worst-case absolute systematic error δ reduces both the null margin and the alternative gap by δ. Recompute both bounds before choosing a sample size.

**Positive control on three qubits.** Prepare the ground state 000, set $G_j=p_j|1\rangle\langle1|_j$ with $p=(.05,.05,2)$, and use the product of three X operators as A. The excited state 111 has M = 1 and E = .1. The first two phases cancel, and the mean of $2\sigma b$ is $-2\sin(2t)$. [The replay](window.py) computes the measurement from 8 by 8 matrices and integrates the product with the kernel. This globally coupled simulator intentionally violates the exclusion. It checks the measurement procedure and supplies no evidence about spacetime. To interpret a null rejection as a failure of exclusion in a candidate physical system, the size of a local probe and the meaning of its translated implementation must be established independently.
