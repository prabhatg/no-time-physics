# Can a cyclic source look exchangeable in the fourth moments?

[Design before scoring](opticalplan.md) · [Exact evaluator](optical.py) · [Results](optical.log)

**Yes.** A balanced three-port interferometer can give the same pair calibrations, the same counts through second moments and the same fourth-moment identity for two preparations with opposite orientation. Counting which port has two photons and which one has one photon exposes the difference. This is a proposed test of the information in a conserved record. It does not model a gravitational source.

## Preparation and reading

Number the input and output ports 0,1,2 and fix their handedness. Inject one independent pure photon per input into $U_{jk}=\omega^{jk}/\sqrt3$, $\omega=\exp(2\pi i/3)$. Supply three orthogonal internal modes, for example coherent time bins. Choose
$$
\phi_0=(1,0,0),\quad \phi_1=(1/2,\sqrt3/2,0),\quad
\phi_2=(\mp i/2,(1\pm i/2)/\sqrt3,1/\sqrt3).
$$
The Gram matrix $G_{ij}=\langle\phi_i|\phi_j\rangle$ has determinant 1/4. The two signs give $G_{01}=G_{12}=1/2$ and $G_{20}=\pm i/2$. All three independently tested pair overlap squares are 1/4. Any pair-only interference test using internal-mode-blind ports sees the same state overlaps. The product $C=G_{01}G_{12}G_{20}$ is unchanged by rephasing individual inputs. Its imaginary part flips under conjugation or exchange of two input states. A phase reversal requires real control of the internal amplitudes, not merely a sign on an entire photon.

The optical network preserves photon number. It preserves photon energy for a passive elastic transformation at common carrier frequency with the same transfer on the whole bandwidth. The preparation pump, phase modulators, heralds, switching power, mounting momentum and energy deposited in losses and sensors are external. The mode spacing, phase reference, path matching, trial gates and reset are supplied. Only the output occupations enter the statistic. No clock, distance or value of ℏ follows from that compression.

## Exact prediction

For occupations $n=(x,y,z)$ form the three-slot list o with each output repeated according to n. Sum over assignments of the three incoming labels to the ket and bra slots and trace out the internal states. Interchanging identical slots overcounts by the product of factorials. This gives
$$
p(n)=\frac{\sum_{s,t\in S_3}\omega^{\sum_j o_j(s_j-t_j)}
\prod_j G_{t_j,s_j}}{27 x!y!z!}.
$$
Write $S=\sum_{i<j}|G_{ij}|^2$ and $H=(x-y)(y-z)(z-x)/2$. In the relative permutation, the identity contributes one, a transposition contributes a squared overlap and a three-cycle contributes C or its conjugate. For one double occupation the transpositions cancel by $1+\omega+\omega^2=0$. The two cycles contribute $2\mathrm{Re}(\omega^{\sum o_j}C)$. For occupation 111 each transposition has mean root factor −1/2, and both cycles have factor one. For triple occupation all factors are one. The evaluator independently checks the slot sum and these class expressions for all ten patterns.

|Representative and cyclic rotations|Probability per pattern|Upper sign|Expected decoded count per pattern at upper sign, after stated losses|
|---|---|---|---:|
|300|$(1+S+2\mathrm{Re}\,C)/27$|7/108|3344.44|
|111, once|$(2-S+4\mathrm{Re}\,C)/9$|5/36|7083.33|
|210, H=−1|$(1-\mathrm{Re}\,C-\sqrt3\,\mathrm{Im}\,C)/9$|$1/9-\sqrt3/72$|4457.21|
|201, H=+1|$(1-\mathrm{Re}\,C+\sqrt3\,\mathrm{Im}\,C)/9$|$1/9+\sqrt3/72$|6920.57|

Under the lower sign the final two rows interchange. For both preparations $E[(x-y)^4]=E[(x-y)^2(x+y-2z)^2]=29/2$ ideally. Summing the difference over the three cyclic rotations gives zero at each orbit. The identity requires only cyclic symmetry here. The alternating moment $E[H]=(2\sqrt3/3)\mathrm{Im}\,C=\pm\sqrt3/12$ contradicts full exchangeability. The difference of the two probability laws is alternating on a single orbit, hence has zero pairing with polynomials of degree below three. Exact checks include the real-product null, distinguishable multinomial and identical-photon suppression of 210.

[Menssen et al., supplement, pp. 7–8](https://arxiv.org/pdf/1609.09804#page=7) already derived and tested three-photon phase sensitivity. [Collective phases](https://arxiv.org/abs/1707.03893) and [Descamps and Milman, 2026](https://arxiv.org/abs/2609.12786) treat permutation and spatial symmetry. The signed contrast here applies established interference probabilities to the exchangeability question. No new photon law is claimed.

## What to randomize on the bench

Use photon-number-resolving detection. Independently randomize the sign and a uniform physical permutation of the three output paths before detection, then undo that permutation on the recorded labels. A software relabelling alone does not exchange detectors. Count 100,000 independently heralded preparations at each sign. Score H as zero for any unresolved record, including a detected total different from three. Retain the raw records, retries and loss counts separately. The denominator starts at a heralded input opportunity. It does not include pump shots without that herald. False heralds and extra photons must be budgeted. Interleave the real-product null, pair checks and reversal by exchanging two input states at fixed hardware. Test the complex transfer matrix with independently referenced probes because port reversal or network conjugation reverses the sign convention.

As a design budget give each photon an independent detection probability .75, .80 or .85 according to physical detector. The efficiency for 210 averaged over routes is $\sum_{i\ne j}\eta_i^2\eta_j/6=64/125$. Both signs yield 51,250 clean triples and 48,750 unresolved records in expectation. The signed sum should be **±7390** with single-setting standard error 183.27. The two fourth moments on clean events, assigning zero to all others and retaining the full denominator, are both 3733/500. For independent preparations and $-1\le H\le1$, the two-sided Hoeffding radius $\sqrt{2\log(4/10^{-6})/100000}=.017437$ covers both sign averages simultaneously except with probability at most $10^{-6}$. The predicted absolute mean .073901 leaves .03646 after this radius and arbitrary replacement of at most 1% of records per setting. Correlated source fluctuations affecting more events, unbounded drift or an uncalibrated measurement law invalidate the budget. Additional common transmission t multiplies the predicted mean by $t^3$. With the same absolute error budget and sample size, t below about .7972 loses the guaranteed margin.

**Exploratory stronger control.** Let K be any fixed detector response on *physical* tuples, including losses and misclassification, independent of phase, routing selection and unobserved internal states for a given physical tuple. At input occupation n the randomized decoded sign mean is
$$
f(n)=\frac16\sum_{\pi,m} K(m|\pi n)H(\pi^{-1}m)
$$
where m ranges over clean triples. Relabelling n by a permutation σ shows $f(\sigma n)=\mathrm{sgn}(\sigma)f(n)$. Hence f vanishes on repeated entries and equals $\gamma H$ on the remaining orbit for a single constant γ. The code checks all 100 elementary matrices. Supply known 210 patterns to measure γ. Pure deletion gives nonnegative γ, and arbitrary confusion can invert it. No fixed K of this kind creates a signal from an exchangeable source. Without random routing the equal mixture of both phases gives a spurious $1/36000$ under the nominal efficiencies. [Resta et al.](https://arxiv.org/abs/2303.17401) report multiphoton detection fidelities distinct from single-photon efficiency. The assumed binomial model and 1% replacement budget need experimental certification. No achieved throughput is assumed.

**Surviving attack.** At both settings prepare the same equal mixture with probabilities $p_0=(p_++p_-)/2$. Allow a setting- and path-aware detector to accept a true triple n with probability $\eta(\pi n)p_\pm(n)/p_0(n)$, where η is the nominal all-detected probability for that route. Every number lies strictly between zero and one. This model can retain the pair controls and reproduce all ten clean counts at every route and the aggregate unresolved probability. It needs knowledge of the sign and logical labels and a different acceptance rule for triples. It need not copy the distribution within unresolved records. Blind the settings, audit partial losses and use independent mode tomography. The signed measurement challenges exchangeability under trusted readout. It cannot certify a quantum origin against arbitrary setting-dependent preparation and postselection.
