# One energy operator for a clock, its memory and its gravitational charge

[Findings](README.md) · [Initial proposal](principle.md) · [Reproduction](replay.md)

## 1. The conjecture and its domain

A device's local energy observable must include its finite source of work, its timer and its memory. Use that **same operator** both for local evolution and in the matching relation for the exterior energy of concentric matter. Ask separately which operations can communicate a change of that energy. The first postulate gives a calculable interaction. The second question severely restricts its interpretation.

Use a regular interior, two held thin shells with areal radii $r=4,b=10$, asymptotic time $T$, spherical symmetry in 3+1 dimensions, signature $(-+++)$ and $G=c=1$. The geometry and the static matching equations are supplied. Across a shell of proper energy $e$ at radius $R$ the difference of the interior and exterior square roots $\sqrt{1-2M/R}$ is $e/R$. Squaring on the positive exterior branch gives a mass increment $e\sqrt{1-2M_{\rm in}/R}-e^2/(2R)$. Apply this twice and lift the result spectrally to commuting local energy operators $a,u$.

$$
f(a)=a-a^2/(2r),\qquad s(a)=\sqrt{1-2 f(a)/b},\qquad
H=f(a)+u s(a)-u^2/(2b).
$$

The lift is a proposal. The classical relation does not imply its quantization. Supports, metric radiation, dynamical pressure and field energy in flight require additional dynamics. Restrict the spectrum to positive roots throughout. The two bare proper energies are $4(1-\sqrt{0.525})$ and $10(\sqrt{0.81}-\sqrt{0.74})$. Add .006 each to get $a_0,u_0$ at full delivery. Remove the undelivered local gaps on the receiving side. Derivatives give the local clock factors

$$
N_A=(1-a/r)(1-u/(bs)),\qquad N_B=s-u/b.
$$

A generator for the joint state and reference pair $T,P_T$ is specified by

$$
I=\int [P_T\dot T+i\hbar\langle\Psi|\dot\Psi\rangle
-N(P_T+\langle H\rangle)]\,d\lambda .
$$

With normalized state, variation gives $P_T=-\langle H\rangle$, $\dot T=N$ and $i\hbar\,d\Psi/dT=H\Psi$ up to a common phase. The reference is ideal. The redundancy of $\lambda$ leaves the physical question of the origin of $T$ open. All phases are radians with $\hbar=10^{-4}$ in model units, $2\pi$ radians per cycle. No value of a constant is inferred.

## 2. A detector made from this stock

On $j=0,\dots,L$ let $J_x$ have upper and lower links $\sqrt{(j+1)(L-j)}/2$. Attach a reversible update $U_j$ on entering position $j$. For $W=\sum_j|j\rangle\langle j|\otimes U_j\cdots U_1$ the dressed local energy is $W(E+\delta J_x)W^\dagger$. Its spectrum is unchanged, including all controller and tag alternatives. A tag uses a single excitation of energy .0001 in degenerate modes. At 128 steps the remaining stock after the lowest spectral shift and this charge is .0028440 and .0034397. This is an energy budget, with the link couplings engineered in advance.

Set $\delta_i=\pi\hbar/(9.5 N_{i,\rm bare})$ using the original derivatives before adding stock. On launching at site zero the spectral probabilities are $p_k=2^{-L}\binom Lk$ for $m_k=k-L/2$. This follows by representing the chain as the symmetric subspace of $L$ spin halves, each initially polarized along the third axis. If $V$ diagonalizes the bare chain, form

$$
Z_{ik}=V_{0i}V_{0k}\exp[-iT(H(a+\delta_A m_i,u+\delta_B m_k)-H(a,u))/\hbar].
$$

The joint site distribution is the entrywise modulus squared of $VZV^t$. At each site use its accumulated memory vector. This follows by unitary conjugation of the entire spectral function, including its nonlinear terms. The bare proper energy is nearest neighbor. The function $H$ need not be local in either pointer or physical space. With staggered starts the earlier timer evolves alone for the smaller of the lag magnitude and the elapsed time, then both evolve together. Launch is externally controlled.

In each attempt rotate ready into retained with sine $\sqrt{.72}$, then retained into a fresh tag with sine $\sqrt{2/3}$. Orthogonal tags preserve the first sign on a forward traverse. At attempt seven first divert 1/8 of both unresolved intensities into separate deadline modes. Divert the rest after attempt eight and allow two further attempts on the diverted modes with their late flag intact. The markov variant uses a fresh .48 tap per attempt. The echo variant flips the residual amplitude after each tap. These rules agree at the first attempt. The sign observables are calibrated resonant qubit effects on the prepared pair, with a material overlap and pulse-area average. This factors the sign from the race given preparation and settings. It leaves the microscopic construction of each analyzer open.

Let $w_{ij}$ be the joint probability of sign availability $i,j\in\{0,1\}$. For each preparation the recorded correlation is $w_{11}\langle AB\rangle+w_{10}\langle A\rangle+w_{01}\langle B\rangle+w_{00}$. Average over all preparations. The timing and sign calculations share delivery and material parameters. The elastic preparation is a prior stage with mean geometry. Its microscopic stress is outside the spectral source calculation.

**Finite memory lemma.** For unitary $U$ and a finite record subspace with projector $P$, both $\|PU\|_F^2$ and $\|UP\|_F^2$ equal its dimension. Subtract the common internal weight $\|PUP\|_F^2$. Inflow and outflow weights agree. An exactly invariant record subspace cannot accept a new record from its complement under that same update. This does allow long finite retention, a fresh reservoir, changing controls or a growing environment. It does not fix a lifetime.

## 3. A joint phase and a locality test

The four-corner difference is exact at finite increments,

$$
H(a+x,u+y)-H(a+x,u)-H(a,u+y)+H(a,u)=y[s(a+x)-s(a)].
$$

The weak-load prediction is $-xy/b$ to leading order when all energies scale down together. A tangent plane matches both rates and the total value but has no mixed increment. In a separate two-energy probe at A take $x=.02$. Strip the phase at $u_0$ and define $\theta=-T\delta_B[s(a_0+x)-s(a_0)]/\hbar$. The remaining coherence is the characteristic function $\sum_k p_k e^{i\theta m_k}$. Thus $V_g=|\cos(\theta/2)|^L$ for launch, unity for a sharp midpoint, and $|1-1/L+\cos(L\theta/2)/L|$ for the matched three-point law. Only the quadratic term must agree in the variance-matched comparison. For a pure initial B, diagonalizing the difference of the two conditional rank-one projectors in their span gives optimal trace distance $\sqrt{1-V_g^2}$. A fixed pointer readout can miss most of it.

**Locality criterion.** Assume a tensor product of independently controllable local systems, a diagonal instantaneous generator $h_{ik}$, access to the A coherence between any two rows, and arbitrary remote column preparation. If B can change $k$ to $k'$ without changing any A reading on an open initial interval, the corresponding exponentials of the two row gaps agree throughout that interval. Differentiate at zero. Every four-corner difference vanishes. Fixing a reference row and column reconstructs $h_{ik}=h_{i0}+h_{0k}-h_{00}$. Conversely such a sum cannot communicate. Even for an equal-mean restriction, a sharp center and a symmetric mixture of its neighbors would require two unit phasors to average to the central unit phasor. Both must coincide. Apply on successive triples where available.

The shell cross term fails this criterion **if** a late setting can freely change the total-energy distribution. Such a setting is a substantial additional assumption. An operation commuting with the complete local energy, including the work source, leaves all its spectral probabilities fixed. The compensated swap is one example. A comparison of different initial constraint data alone cannot send a message. No inference of acausal general relativity follows.

## 4. Transmit the mixed phase by local visits

Use the exact local parts $H(a,u_0)+H(a_0,u)-H(a_0,u_0)$ during travel. The target is the remaining mixed action for a prescribed dwell $t_*=7.55$, independent of total travel time. At B translate a register state on $j=0,\ldots,W-1$ by energy index $k$. Let $c_0=(W-1)/2$ and $g_i=-t_*\delta_B[s(a_i)-s(a_0)]/\hbar$. Carry the translated state to A. Apply a phase gradient there, return to B and subtract $k$. A final visit to A cancels the register phase because

$$
g_i(j+k-c_0-L/2)-g_i(j-c_0)=g_i(k-L/2).
$$

The register factors out for every superposition. Dimension $W+L$ suffices without wrap. Each flight takes 256 prescribed neighbor hops totaling 8.960803558 exterior units. The construction assumes a degenerate register, noiseless control, transport and two matched interactions. It realizes a selected action after a delay. It does not reproduce continuous gravitational evolution. For $W=1$ the last visit is redundant.

**Why send a broad packet?** For a single deterministic local use, take two pure program states $p,q$ with independent ancillas and exact relative phases $\alpha,\beta$ on an arbitrary input. Linearity requires the same outgoing program for both basis values of any one input qubit, up to the specified phase. Preservation of inner products then gives $\langle p|q\rangle=\langle p'|q'\rangle=e^{i(\beta-\alpha)}\langle p'|q'\rangle$. Distinct phases require orthogonal programs. A readable copy of B's energy therefore destroys its reduced energy coherence while the copy is away. The extra visit allows a different protocol.

## 5. Exactly how broad?

Define focus as the probability of the ideal far endpoint at the nominal perfect rotation during transmission, after aligning the free rotation. It measures one clock observable. Detector sign probabilities with nonlinear free evolution are calculated separately. The undisturbed endpoint adds the energy amplitudes with weights $p_k$. With a register $\psi$ and translation $S$,

$$
P=\left\|\sum_k p_k S^k\psi\right\|^2=\psi^\dagger M\psi,\qquad
M_{ij}=4^{-128}\binom{256}{128+i-j}.
$$

The second equality follows by grouping pairs by their difference and taking coefficients of $(1+z)^{128}(1+z)^{128}$. Coefficients outside the range vanish. The same bound applies by convexity to mixtures. For $v>0$ with $Mv<.9v$ take the largest ratio $|x_i|/v_i$ of an eigenvector. Nonnegativity of the entries gives $|\lambda||x_i|\le (Mv)_i |x_i|/v_i<.9|x_i|$. Conversely $Mv>.9v$ implies the normalized vector itself beats .9 by its Rayleigh quotient.

[Integer witnesses](vectors.csv) exclude widths 33 and 45 and exhibit width 46. Zero padding covers all smaller consecutive supports. The exact checks concern the strict .9 threshold. Decimal estimates in [capacity.csv](capacity.csv) use longer integer witnesses and floating eigenvectors. The requirement is **46 consecutive input levels available**, or 174 total positions for the unwrapped shift. This is specific to this encoding and this 128-step clock.

## 6. A bound that survives arbitrary increases in width

Omit the third flight. After the inverse shift the two-level probe still carries a phase $\theta(j-c_0)$ conditional on register position. Its visibility becomes $V_g C$ with $C=|\langle D\rangle|$, $D|j\rangle=e^{i\theta j}|j\rangle$. Define a budget for the extra loss factor $1-C\le q(1-V_g)$. The observed additional reduction is $V_g(1-C)$. This is a raw-signal requirement. Known distortions might be calibrated out with additional measurements.

Embed the unwrapped translations in the integers. For any envelope density matrix, put $r_d=|\langle S^d\rangle|$. The translations and phase obey $S^d D=e^{-id\theta}D S^d$. Each ordered expectation differs from the product of its means by at most $\sqrt{(1-r_d^2)(1-C^2)}$, by applying Cauchy–Schwarz to the centered operators with the density matrix as weight. Subtract the two centered expressions after multiplying the reversed one by the Weyl phase. The ordered terms cancel. Divide by two and square to get

$$
r_d^2 [1-C^2+C^2\sin^2(d\theta/2)]\le 1-C^2.
$$

For $x=.02$ and $t_*=7.55$ the angle is about .00465415213714. [Rational enclosures](trade.py) use integer square roots, monotonicity of $s$ and alternating series for $\pi=16\arctan(1/5)-4\arctan(1/239)$. In particular $0<\theta<.005$. For $0<q\le1$,

- $1-V_g\le 128\theta^2/8=16\theta^2$ by the cosine and Bernoulli inequalities.
- $1-C^2\le32 q\theta^2$ and $C^2>.999$.
- For $d\le128$, $z=d\theta/2\le.32$ gives $\sin z\ge z(1-z^2/6)\ge.982z$. Thus $C^2\sin^2 z\ge.96 d^2\theta^2/4$.

Rearrange the uncertainty inequality as $r_d^2 C^2\sin^2 z\le(1-r_d^2)(1-C^2)$. Substitution cancels the small angle and bounds every shift. Expanding the earlier norm and taking the real part no larger than the modulus yields

$$
P\le 4^{-128}\sum_{d=0}^{128}
(2-\mathbf 1_{d=0})\binom{256}{128+d}
\sqrt{\frac{128q}{128q+.96d^2}}.
$$

Rounding each root **up** to millionths gives $P<.589423$ for $q=.1$ and $P<.863443$ for $q=1$. [Lean](Bound.lean) recomputes the multiplicities, verifies squared inequalities for each root and checks both sums. [Z3](trade.smt2) tests the polynomial reductions. The operator argument, series enclosures and their correspondence to this physical encoding are mathematical steps outside those certificates.

No width, multiple-peak envelope or mixed state in this unwrapped translation and gradient architecture meets .9 with either loss budget. This says nothing universal about other encodings, calibrated estimation, a field with additional modes, feedback or protocols with another interaction. The third flight evades precisely the residual phase hypothesis.

## Context and attribution

The single-use argument specializes [Nielsen and Chuang on programmable gates](https://arxiv.org/abs/quant-ph/9703032). For uncertainty of unitary pairs see [Massar and Spindel](https://arxiv.org/abs/0710.0723). The bound above is derived directly for the translation protocol. Related treatments of [gravitating quantum clocks](https://arxiv.org/abs/1507.01955) and [quantum clocks and temporal localization](https://arxiv.org/abs/1908.10165) motivate distinguishing a chosen reference from a clock observable. These works supply context. The geometry, numbers, device and transfer tests here are model choices. No priority claim is made.
