# Independent physical audit · Energy cost, apparatus memory and the exterior

I received the LAW-0422 five-site protocol, the proposed ideal qubit guessing bound and the pinching energy change. I had no primary scoring program or data. [Checks](phys423.py) and [log](phys423.log) use exact algebra on a doublet plus two latches, and floating ladder checks at absolute tolerances $10^{-10}$ in mean level and $10^{-13}$ in overlap. No empirical fit. Relevant prior work includes the [conservation-law measurement restriction](https://arxiv.org/abs/1610.04607) and [classical mixing in measurements](https://arxiv.org/abs/quant-ph/0408115).

## What a finite energy-conserving apparatus can do

Use **energy-basis** Pauli matrices. Ground g and excited e are the campaign's $|+\rangle,|-\rangle$. Their gap is Δ. The desired binary measurement is X here. If a unitary conserved additive energy and exactly mapped the two X eigenstates to perfectly distinct pointer sectors commuting with the apparatus energy, the matrix element of total energy between the two final branches would vanish. Initially its magnitude is Δ/2 for a common apparatus preparation. Thus exact sharp readout in that closed model fails. This includes a known blank and a mixed preparation purified with an idle spectator. A finite approximation is possible.

Supply a ladder at energies $n\Delta$, $0\le n\le N+1$, initially in the sine state with amplitudes $f_n=\sqrt{2/(N+1)}\sin[\pi n/(N+1)]$ on $1,\ldots,N$. For each total level m use the doublet $|g,m\rangle, |e,m-1\rangle$. The margins make every initially populated level a doublet for any source input. Use the same unitary in every doublet. The two unmatched edge states can be left idle. This is a fresh single-use design. Free reuse of the changed ladder is not justified.

An exterior observer knows an initially uniform apparatus sign b, independent of the source and ladder. For $c^2+d^2=1$ measure one of two block observables

$$
T_b=cX+bdZ,\qquad T'_b=cX+bdY .
$$

Each branch s uses $K_{s,b}=|X_s\rangle\langle T_{s,b}|$ with the corresponding sign-s eigenvectors. The isometry V acts on a blank pair of degenerate three-state latches. It coherently writes two equal labels and applies the associated K. Use distinct orthogonal blank and label states. With P the blank projector, $V^\dagger V=P$, $V^2=0$. Thus $U=V+V^\dagger+I-P-VV^\dagger$ is an energy-preserving involution exchanging blank and recorded subspaces. This treats internal levels at rest, with no net external momentum transfer. Real output carriers need their own energy, counter-momentum and support degrees of freedom.

After ignoring one copy of the record, the reduced instrument is block diagonal in s. In the populated doublets it is identical for the two choices after averaging b. Both prepare the same block eigenvector of X and have the same averaged effect $(I+scX)/2$. This equality extends to coherences between total-energy doublets since K is independent of m. It covers all prepared inputs within these doublets, including a spectator independent of b. It does not hold for access to the hidden sign jointly with the output or arbitrary coherent operations on *both* copies. A new independent sign is needed to hide the difference over repeated uses.

The source ends at excitation probability 1/2, with average energy increase $\Delta(1/2-e)$ for initial excitation probability e. The ladder loses exactly that amount. This is exchange of internal energy. Heat, reset work and the cost of a reference are separate. For an initial ground state even the conditional energy histogram of the output source is identical. Nonetheless the exterior can guess the recorded label with probability $(1+d)/2$ for the Z tilt versus $1/2$ for the Y tilt, using its copy of b. With $c=.999$ these are .522355 and .5. In the first case the .51 design budget fails. No signal need escape after launch, and the two meters use the same dimensions and battery. The ideal trusted observable hypothesis excludes this example.

## A conditional repair using a visibility test

The source sees averaged contrast $w=c\sum_n f_n f_{n+1}=c\cos[\pi/(N+1)]$. The adjacent overlap is maximal on N consecutive occupied levels since it is the largest eigenvalue of the path matrix with off-diagonal 1/2. For N=255 the initial mean ladder energy is $128\Delta$, and both tilted instruments give the same X eigenstate error .000538. Measuring the absolute X phase needs its own reference.

For a general fixed binary meter contrast M on source and apparatus and a ground source, purify the apparatus and exterior jointly as $|a\rangle$. Let B be the exterior guess observable before any communication. Take a reflection for B by dilation. The real projection of $M|g,a\rangle$ on $|e,a\rangle$ equals $w=(\langle M\rangle_{+X}-\langle M\rangle_{-X})/2$ from trusted reference probes with unchanged apparatus marginal. Its real projection on $|g,Ba\rangle$ is the guess bias. The test vectors are orthogonal and M is contractive, so

$$
(2p_{\rm guess}-1)^2+w^2\le 1.
$$

Sufficient visibility for .51 is $\sqrt{.9996}$. With c=1 the sine family first reaches this sufficient test at N=157, with mean $79\Delta$. This is a cost of this calibration criterion, not a necessary energy expense for every way of generating an unbiased outcome. For general excitation e below one, split the joint pure state as $\sqrt{1-e}|g,a\rangle+\sqrt e|e,a'\rangle$. Replacing the source for calibration while retaining the same apparatus marginal gives $w=(1-e)w_a+ew_{a'}$. By trace distance from $|g,a\rangle$ a conservative bound is

$$
p_{\rm guess}\le\min\left(1,\frac{1+\sqrt{1-[\max(0,(w-e)/(1-e))]^2}}{2}+\sqrt e\right).
$$

These bounds assume the same meter and no calibration flag or later side channel. A campaign average does not automatically bound each past-conditioned state. As a separate leakage control, a perfect flagged copy escaping to an otherwise uninformed observer on 2% of ground trials already raises guessing from .50 to .51. A leakage channel after the remote latch deadline is irrelevant to predicting that latch.

## Readout and recurrence

The interaction $H_{\rm int}=\pi\hbar(I-U)/(2t_g)$ commutes with the free total energy. In the interaction picture it writes at $t_g$ and returns *every* blank preparation at $2t_g$. If left on, the probability of retaining either label is $\sin^2(\pi t/(2t_g))$. Turning it off at the peak preserves a record in the ideal isolated latch, but supplies timing, switching and protection. Stopping and reading are external operations in this construction. A finite isolated system with time-independent bounded dynamics has recurrences, so an eternally blank-to-record transition needs an additional limit or boundary condition. An operational record needs a quantified retention interval, deletion and failed-preparation ledger, and limited access for rewrites. No duration, distance, gravitational effect or preference for emergent time follows from the same exchange in an otherwise matched metric apparatus.
