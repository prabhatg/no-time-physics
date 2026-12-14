# An autonomous prediction with no elapsed-time input

**Question.** Can an observer distinguish a real change in characteristic speed from ordinary mode mixing when the first measured harmonic, including its polarization vectors, agrees exactly? The test below uses only local records and assumes a stationary medium. It is a two-oscillator benchmark motivated by [the gravity vertex](gravity.md). No graviton detector or microscopic cavity is claimed.

## What the equations use

Supply a periodic path or matched spatial eigenbasis, canonical kinetic energies and a local reciprocal gradient coupling. A compatible quadratic Hamiltonian for a mode pair is $\mathcal H=(p^\dagger p+y^\dagger K_n y)/2$ with

$$K_n=\begin{pmatrix}uQ+a&i\mu n\\-i\mu n&vQ+c\end{pmatrix},\qquad Q=n^2.$$

Use units in which the fundamental reference angular frequency is one. The physical reference in harmonic n supplies $\omega_{N,n}=n$, with unknown overall scale common to the run. The imaginary entries represent a spatial derivative in a traveling Fourier basis, with the conjugate at negative n. The standing-wave implementation needs appropriate sine and cosine partners. The energy is conserved for each static positive matrix as the coupled modes exchange it. Reversing travel or bias changes the sign of the off-diagonal entries. Neither operation changes the roots. The evolving equations use Lorentzian duration. The observer does not read it.

Measure $r_\pm=\omega_\pm/\omega_{N,n}$. The sum $S_n=r_+^2+r_-^2$ and product $P_n=r_+^2r_-^2$ satisfy

$$QS_n=(u+v)Q+a+c,\qquad
Q^2P_n=uv Q^2+(uc+va-\mu^2)Q+ac.$$

A single harmonic can confuse a gap with a speed. Two recover $u+v=(4S_2-S_1)/3$ independently of mixing. Three recover $uv=(5P_1-128P_2+243P_3)/120$. This gives the **unordered** speed pair in units of the reference speed. Assigning which one is gravity requires a separate strain or polarization reading. At nearly equal roots the inversion is ill-conditioned. The record test scores the stable trace, with no claim of resolving both speeds individually.

## Commit before the next record

Let $\delta=10^{-4}$, $\mu=\pm0.01$. Theory A has $(u,v,a,c)=(1-\delta,1,\delta,0)$, B has $(1,1,0,0)$. With the bias off both take $\delta=\mu=0$. An offset is an effective medium or confinement contribution, with no fundamental photon mass inferred. These values test identification and are not an estimate of any laboratory field. Each matrix has positive determinant for $n\ge1$. At n=1 the two matrices are identical, including the mode weights. The laws disagree at the next harmonic.

| Harmonic | A trace | B trace | A minus B |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 0 |
| 2 | 1.999925 | 2 | −0.000075 |
| 3 | 1.999911111… | 2 | −0.000088889… |

The first-harmonic record alone cannot tell a decision circuit which theory is true. It can store both conditional bands or assume a specified model. A second rival adds $(Q-1)(Q-4)/10^5$ to the first diagonal. It matches the full matrices at n=1,2 and shifts $S_3$ by $40/(9\cdot10^5)$. This higher-spatial-derivative alternative is tested over the three harmonics only. For any finite set one can construct a polynomial vanishing there. A predictive continuation needs either a restricted action or independent dispersion constraints.

## Local readout and error proof

1. Store the stationary calibration, harmonic, bias bit and two rational prediction bands in a read-only table. Copy the selected entry into a blank register and latch the armed bit locally **before** connecting target ports. A delayed arm revokes the forecast. A gate opens on the next positive reference crossing. No choice of start time or target phase is required for integer counting.
2. While armed, each tagged target crossing increments its own 22-bit counter modulo $2^{22}$. A 21-bit reference counter closes the gate after $N=2^{20}$ positive reference turns, including a simultaneous final crossing. Coincidence convention is fixed. The increments on different counters commute. With rates below two the target counts fit. A counter step is reversible with the port identity retained. Stops and record clearing need separate resources.
3. A phase-sensitive variant subtracts two phase readings rounded to 1/128 cycle. The **edge-only** variant requires neither reference phase interpolation nor synchronized target starts. For arbitrary initial fraction $\phi\in[0,1)$ it receives $C=\lfloor Nr+\phi\rfloor$, hence $|C/N-r|<1/N$. This identity also follows by enumerating crossings in an open-left, closed-right interval. A signed phase advance must be monotone in the selected channel.
4. Compare the integer sum $C_+^2+C_-^2$ to stored bounds scaled by $N^2$. If each rate error is bounded by e and each rate by two, trace error is at most $2e(4+e)$. At $.02/N$ this is below $1.6\times10^{-7}$. Even $1/N$ gives less than $8\times10^{-6}$. Both separate A and B at harmonics two and three. The edge proof is uniform over phase. Sampled phases are implementation tests.

[All 1,152 records](records.csv) · [generator](observer.py) · [results](observer.log) · [formal checks](Records.lean). The eigenvalue evaluator is separate from the formula used at arming. The finite-stream control enumerates 27 rational examples including ties. The forecast function takes model, harmonic and bias only. The event stream formula assumes linear stationary clocks and no hidden change in coupling. Initial fractions, reversal, read order, bias, reader and faults are enumerated. The exact implementation stress set is exploratory.

Under the uniform designed distribution, $\Pr(\text{both records present and in the committed band}\mid\text{clean, specified law})=192/192$. Across all 1,152 preparations there were **352 successes, 224 errors, 192 missing, 192 revoked and 192 unresolved**. The 192 hidden losses each removed 512 edges and caused errors. The dispersion substitution produced 32 errors at the biased third harmonic and survived 160 other cases. One silent port means missing. An untagged sum loses the split and is unresolved. A register snapshot cannot certify that no count was lost. Equal counts at a single gate do not certify identical paths or arrival histories.

The apparatus assumes isolation, blank memory, initialized Hamiltonian, stored calibration, bias source, mode-resolving couplers, a local reference supply, a stop gate, distinguishable crossings and work to switch and restore. A common positive reparametrization of all phases preserves event order and the prediction. Independent future changes do not. The comparator can decide before clearing, but a microscopic battery, finite backreaction, latency, damping, heat and erasure model has not been derived. Harmonic labels assume a spatial instrument. No absolute length, arrow, duration scale, or necessity of fundamental time follows from these ratios.
