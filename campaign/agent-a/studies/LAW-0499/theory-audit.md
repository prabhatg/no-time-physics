# Independent audit · Can a phase scan certify return records?

I read the [gate](gate.md) before the lead calculations. The following rivals and prospective tests are exploratory. [Script](theorycheck.py) · [checks](theorycheck.log).

## One fixed shell admits several readings

Let $p_n=(1-s)s^n$ for $n=0,1,\ldots$ and $0<s<1$. An orthogonal record construction prepares $|u_a\rangle=\sum_n\sqrt{p_n}e^{ina}|n\rangle$ with all labels in the same joint energy and momentum sector. The overlap between settings a and b is $C_s(b-a)=(1-s)/(1-s e^{i(b-a)})$. This construction spends degeneracy. On an exactly sharp shell with generator E times the identity the state cannot develop a time-varying probability by free evolution. Conditional correlations can still be present. An incident scattering state takes a boundary condition, and a localized launch consumes an additional spectral resource or a relational reference. A detector reading an ordinary wave packet may also integrate over its travel times.

The same kernel follows from an ordinary timed scatterer with a fixed dwell per pass and an orthogonal output tag per pass. Changing the first index from 0 to 1 multiplies the kernel by $e^{i(b-a)}$. The modulus and pair statistic lose that information. Conversely, assigning an elapsed interval $-\log(s)/\Gamma$ to a pass assumes a sampled exponential of rate Γ. If the measured inverse mean duration is Γ, and exits occur only after 1,2,… intervals, equal dwell matching the mean gives $(1-s)/\Gamma$ instead. Both conventions can fit a measured survival parameter once the clock calibration changes. A uniform residual wait or a phase-sensitive launch offset requires further input.

### A two-channel rival for every survival probability

Here is an energy-preserving static construction. Use three exactly degenerate internal channels including supports, with two external channels and one feedback channel. Set $r=\sqrt{s}$, $d=\sqrt{1-s}$ and use the real orthogonal contact

$$
U=\begin{pmatrix}
0&r&d\\ r&1-s&-rd\\ d&-rd&s
\end{pmatrix}.
$$

Route output 3 back to input 3 with unit phase $z=e^{ia}$. Solving this linear boundary equation gives the two-channel unitary

$$
S(z)=\frac{1}{1-sz}\begin{pmatrix}
(1-s)z&r(1-z)\\r(1-z)&1-s
\end{pmatrix}.
$$

For identical momentum claims, channel indices must be internal degrees or include recoil and field modes that make the total momentum equal. A mirror attached to an uncounted external bench would supply extra resources. A static feedback device spends its couplings and the propagation phase. Here s is the feedback **amplitude**. Its squared modulus is the feedback survival probability in an independent path measurement.

Inject the second channel. Since $S(1)=I$, keeping one branch at zero setting gives $\langle 2|S(1)^\dagger S(e^{ib})|2\rangle=C_s(b)$ for every b. Both output channels are retained. The overlap is measured by the control's interference, with no postselection. A scan against one fixed branch cannot tell if the supposed integer records exist.

Set $s=1/2$. At $a=-\pi/2,b=\pi/2$ the geometric overlap is $1/3$, but the two-channel response is $.76-.32i$. The corresponding positive-port probabilities at zero analyzer phase are .66667 and .88. In 203 independent launches a midpoint decision bounds each error below .01 by Hoeffding. This uses known phase alignment, unit collection, no drift, a calibrated transfer in each branch and no unmodeled launch phase.

### A stronger rival even when both branches vary

For an elastic one-port resonator put $L(z)=(r-z)/(1-rz)$ with $r=\sqrt{s}$. This follows by eliminating one feedback leg of the real orthogonal contact with rows $(r,d)$ and $(d,-r)$, choosing feedback phase $-z$. The all-pass geometry is conventional, as in [Heebner et al.](https://www.hajim.rochester.edu/optics/sites/boyd/assets/pdf/publications/Heebner_JOSAB_04.pdf). With a known fixed phase it gives unit visibility. Allow a common static offset φ uniform over preparations. For $z=e^{i(b-a)}$, Fourier orthogonality gives

$$
\mathbb E_\phi[L(e^{i(b+\phi)})\overline{L(e^{i(a+\phi)})}]
=s+\frac{(1-s)^2 z}{1-s z}.
$$

For $s=1/2$ this equals $C_s(b-a)$ **for every pair of settings**. All unresolved quadrature probabilities coincide. This phase ensemble needs no independent outcome tag for each return. Its unmonitored initial offset is a resource. For any finite list of m complex comparisons, convexity of the average in $\mathbb R^{2m}$ permits a discrete replacement by at most $2m+1$ phase settings (Carathéodory). Constrain or measure the common phase on every launch. A scalar phase at an unmonitored port can otherwise mimic the entire fair test. Even if that offset is ruled out, an ordinary timed process with actual degenerate tags reproduces the proposed statistics.

## Memory costs and a finite-dimensional discriminator

For k equally spaced settings $a_j=2\pi j/k$ the Gram matrix $G_{ij}=C_s(a_j-a_i)$ has eigenvalues

$$
\lambda_l=k(1-s)s^l/(1-s^k),\qquad 0\le l<k .
$$

These are the probabilities folded modulo k, multiplied by k. Each is positive. Therefore exact pairwise agreement over a continuum requires unbounded dimension of the **purified conditional output** for a common pure launch. A bank of dimension k with the folded probabilities suffices at these k settings. Its amplitude error on arbitrary settings is at most $2s^k/(1-s^k)$ by subtracting the two geometric sums. A finite scan cannot certify infinitely many histories.

An independent operational bound concerns decoding a genuine count from a D-dimensional register. For any states $\rho_n$ and decoding effects $M_n$, $a_n={\rm Tr}(M_n\rho_n)\le\min(1,{\rm Tr}M_n)$ and $\sum_n a_n\le D$. The largest possible average success is therefore the sum of the D largest probabilities, $1-s^D$. Code the first D labels orthogonally and assign all other labels an arbitrary code to attain it. This bound requires no prior side register. For the fair case eight orthogonal states can decode at most .99609375 of all counts. The Shannon entropy is only two bits in this case. Average message length and the number of perfectly resolvable labels are different costs.

**Phase-offset-resistant measurement.** At $s=1/2$ choose $0,2\pi/3,4\pi/3$ and measure all three pairwise coherences. Each predicted modulus is $1/\sqrt7=.377964$. A Gram matrix with unit diagonal and all off-diagonal moduli strictly below .5 is positive definite by strict diagonal dominance. Thus any pure two-dimensional output must have at least one modulus ≥.5. Unknown separable input phase shifts do not affect this comparison. Use the midpoint between .5 and $1/\sqrt7$ for the maximum of the three measured moduli. For independent ±1 measurements of six real and imaginary quadratures, let $d=(.5-1/\sqrt7)/2$. A union bound gives error at most $12\exp(-n d^2/4)$ under either model class, so 7,618 trials per quadrature suffice for .01, 45,708 total. This design assumes calibrated normalized correlations with no missing records. Include all loss modes or bound their possible contribution to the overlaps. A common mixed launch or varying apparatus settings can increase the purified dimension. The test distinguishes the two-channel pure rival, but the shared-offset rival above is indistinguishable at this level.

## Two exits and two orders

For a pair of returns N and M, the joint flavor prediction uses $\mathbb E e^{i\theta(N-M)}$. Independence yields $|C_s|^2$. Taking M=N preserves the same marginals and yields one. A common static phase selector across particles can also invalidate factorization. Local symmetric marginal decay measurements alone do not choose the joint law. For the two alternatives of a coherent control, reversing two scalar encounter phases gives the same product. A signed order witness needs noncommuting operations or a separate record whose causal relation can be checked. An ordinary timed circuit with those same operations remains a rival. Nothing here generates an absolute frequency, a unit of length or a preferred causal ontology.
