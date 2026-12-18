# Screening with a finite-memory color process

[Follow-up prediction](memory-plan.md) · [Independent transfer and character evaluations](memory.py) · [Arb intervals](memory.log) · [Limits of the earlier models](loops.md)

The common flag in the first correlated model fails a separation test. Replace it with a process that forgets. This is a construction for the statistics of rectangular loops in a supplied oriented chart. The question is whether *one* group-valued process can give intermediate Casimir ratios, asymptotic screening, and clustering for separated loops. The answer in this restricted setting is yes.

## One mark rule for all representations

Keep rows of width Δ in the second coordinate and let $x=\sigma_3R\Delta$ measure separation along the first rank. Each row gets an independent stationary pair $(Z,W)$ with $Z\in Z_3$ and $W\in SU(3)$. As one scans events in the first rank, label each Poisson event by one of three updates with probabilities proportional to the rates below. Total rate per x is 10000. There is no need for an ordering of events tied in a null rank in this ensemble.

* At rate 1, refresh Z uniformly, leaving W unchanged.
* At rate λ=.01, reset W to ZD. With equal probabilities D is uniform on the center or an active A jump from 310, a random conjugate of one of diag(1,−1,−1), diag(1,i,−i) with equal probability. The normalized character means $d_{3,8,6}$ are $(0,1/2,1/12)$.
* At the remaining rate ν=10000−1−λ, left multiply W by a fresh sharp 310 conjugacy with $p=(1-\lambda)/\nu$. The normalized triplet trace is 1−p. This is a shared fundamental calibration.

Use W at each boundary as the vertical row transporter in horizontal axial gauge. A rectangle traversing one row has normalized character of $W(x)W(0)^\dagger$. For several rows the two boundary products are ordered inversely in the loop. Integrating paired factors from the innermost row out gives a scalar at each step by conjugation invariance. Hence the mean for T/Δ whole rows is the one-row mean to that power. This prescription bins the second rank. It changes the original axial rule within rows. Row assignment, beginning in stationarity, a frame and the interpretation of R,T as static transfer lengths are external inputs. It is neither a dynamics on raw covers nor a proof of Lorentz covariance. One can define stationarity by driving from the remote left. The coupling bound below removes initial dependence.

## Analytical transfer

Write $Y=D_r(W)$ for a representation matrix and $zI=D_r(Z)$, now using r as a representation index. Let $b=0$ for the octet and 1 for triplet and sextet. Let $a=\lambda+\nu(1-q_r)$ use the actual sharp-jump character mean and put $q=\lambda d_r$. The conditional generator on the two entries is

$$\mathcal L Y=-aY+q zI,\qquad\mathcal L z=-bz.$$

Stationarity applied to $zY^\dagger$ gives $\mathbb E[zY^\dagger]=m I,\ (a+b)m=q$ since the two types of reset are exclusive. Thus the one-row normalized correlation h satisfies $h'=-a h+qm e^{-bx}$ with h(0)=1. For the triplet q=0 and a=b=1, so $h_3=e^{-x}$ exactly. For the others

$$h_r=(1-w)e^{-ax}+w e^{-bx},\qquad w=\frac{q^2}{a^2-b^2}.$$

[Lean](Readout.lean) checks the coefficient identity and substitution into this differential equation. [Z3](gates.log) independently checks the same scalar constraints. The derivation of the generator and use of stationarity are analytical. The numerical comparator exponentiates the single-event transfer computed directly from traces.

The dimensionless potential is $-\log h$ and the ratio of forces to the fundamental is $-h'/h$. Its derivative is minus the variance of the two rates in the tilted mixture, so endpoint enclosures bound the whole interval.

| Representation | Slow weight w | Force at x=2 | Force at x=20 | Large-x potential |
|---|---:|---:|---:|---|
|3|0|1|1|x|
|8|4.99409 × 10⁻⁶|2.236409|1.65 × 10⁻¹⁴|12.20725|
|6|1.34205 × 10⁻⁷|2.484849|1.0000014|x + 15.82390|

The two offsets are tied to the same reset rule. In particular $w_8 a_8^2/[w_6(a_6^2-1)]=36$. Testing the offsets and the crossover widths together is more selective than the limiting ratios. The ratio 36 depends on the chosen reset distribution and the zero-width normalization. Independent additive static self-energies would spoil the direct offset test without calibration.

**Separation.** Couple two arbitrary initializations with identical future update noise. A center refresh in the first half of a gap and a frame reset in its second half erase both initial conditions exactly. Failure probability is at most $e^{-x/2}+e^{-\lambda x/2}$, below .00674 at x=1000. For bounded one-row loop readouts this bounds the influence of different left histories by twice that sum. For a fixed number of common rows use a union bound. Loops sharing no rows are independent. This rules out the previous nondecaying covariance. The bound can be loose and the memory length is a cost.

**Remaining failures.** No conversion to physical fm, no dynamical quark pair production, no proof of reflection positivity for a complete interacting gauge theory, and no derivation of the charged matter state or gravitational action. The model explicitly uses ordered strips. Rotating the measurement or changing Δ without retuning is a decisive next test. This construction establishes compatibility of selected statistics only.
