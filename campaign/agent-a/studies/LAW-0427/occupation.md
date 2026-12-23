# What an interrupted experiment can certify

[Chain and statistics](certificate.py) · [Numerical results](certificate.log) · [Backaction test](deletion.md) · [Detector design](lab.md)

## A pair of valid channel sectors with the same coupling cost

In a single excitation space label eight modes 0 through 7. In units of $\hbar\Omega$ use a real symmetric Hamiltonian h with adjacent entries $\sqrt{j(8-j)}/2$ on edge $(j-1,j)$ and zero elsewhere. Insert a fresh signal by preparing an excitation at 0 or the vacuum. The vacuum is stationary. At time $t=\pi/\Omega$ the signal is read perfectly at 7. We calculate occupations conditional on a launched excitation. For a fair bit with the same occupation for either letter, use two independent identical internal labels for the excitation, read the label at 7 and include both copies of each selected mode in Q. This changes no norm or probability below.

Compare these assignments of the active sector.

|Q|Occupied probability at $x=\sin^2(\Omega t/2)$|Peak|Probability at x = 1/8|
|---|---|---:|---:|
|Modes 1 and 2|$7x(1-x)^5(1+2x)$|.64255009|.56099415|
|Modes 3 and 4|$35x^3(1-x)^3$|.54687500|.04579544|

The chain is the symmetric subspace of seven independent spins with generator $\sum X_i/2$. Counting spin flips gives site weights $\binom7j x^j(1-x)^{7-j}$. The first derivative of the first row is $7(1-x)^4(1-2x-14x^2)$, giving the peak at $(\sqrt{15}-1)/14$. The second row peaks at 1/2 in x. Both assignments start and end empty. Removing either pair cuts the chain. In either assignment the two distinct boundary edges act between orthogonal input and output modes. The larger weight is $\sqrt{15}/2$ in both. Even the independently supplied LAW-0426 norm and integrated action $S=\pi\sqrt{15}/2$ agree.

Every calibration using the same Hamiltonian, endpoints, drive history, total energy, total excitation and the scalar norm agrees exactly. The Q label appears nowhere in those measurements. One can instead hold a physical detector fixed and permute the hidden mode labels in the Hamiltonian. That permutation fixes the endpoints. Unlabelled interior information does not determine what the detector couples to. The full singular spectrum of the transition block, internal spatial labels tied to Q or a direct measurement of Q would enlarge the calibration class. We do not claim equality for those enlarged records.

A single new binary measurement setting suffices for these two candidates. Measure the named Q at $\Omega t=2\arcsin\sqrt{1/8}$. With the conservative [detector assumptions](lab.md), 6 or more hits out of 22 selects the first row, with conditional size .005487 or less and power .99242 or more. This is the smallest count for an unrandomized fixed upper-tail threshold at this setting meeting 1% size and 99% power at the worst rates. Zero new settings give identical likelihoods at every sample size. The labels must refer to an actual calibrated detector. Merely choosing to count sites 1 and 2 cannot establish that nature privileges that definition.

## Lower certificate independent of the Hamiltonian

Suppose Q is physically defined and the interruption can be made without changing the preceding state. On independently prepared trials at a preselected stop let p be the occupation and q the click probability. A valid uniform detector inequality is

$$
q\le f_{\max}(1-p)+e_{\max}p+\delta.
$$

This follows for any dimension from the operator bound $F\preceq f_{\max}P+e_{\max}Q+\delta I$ on the effective click effect. For an incoherent detector the bound follows from the conditional rates. Otherwise off-diagonal matrix elements need bounding, or deliberately dephase between the two sectors at the stop with a validated random phase. A bound on efficiency from below alone cannot give this lower certificate. In the absence of a tighter upper efficiency, take $e_{\max}=1$. Include unobserved levels in the calibration or pay their worst-case contribution in δ.

For k clicks out of n let L be the one-sided exact binomial lower limit, zero for k = 0 and otherwise the α quantile of Beta(k,n−k+1). With coverage at least $1-\alpha$ conditional on the calibration,

$$
p_{\rm peak}\ \ge\ p(t)\ \ge\
\max\left(0,\frac{L-f_{\max}-\delta}{e_{\max}-f_{\max}}\right)
$$

for positive denominator. If the result exceeds one, reject the combined assumptions. A single stop lower-bounds the maximum even without a speed cap. For m searched stops replace α by α/m before taking the maximum. Timing jitter can be included as a mixture of true stops over the permitted interval since the maximum dominates the average. An upper bound between stops still needs dynamics or a speed bound. Without any link between F and Q a coin with the same click rate is a rival, and the only universal lower bound is zero.

## Second derivation of the LAW-0426 finite-error bound

Work directly with probabilities. Pull the final wrong-answer effect for each bit back under the diagonal dynamics and compress it to P. Call the resulting positive contraction $F_x$. Let $w$ be the average weight of these errors in P. At zero coupling $w(0)=1/2$ for a fair bit by the no-signal reference. In the interaction picture, for the P and Q parts $z_x,y_x$ of each purified state, only the transition block contributes to the derivative. In action units its norm is at most one. The probability current therefore gives

$$
|w'|\le 2\,\mathbb E_x\|F_x z_x\|\|y_x\|
\le 2\sqrt{w\,p_Q}.
$$

Here $F_x^2\preceq F_x$. This uses Cauchy–Schwarz on the two letters and applies to a cap on their average. Integrate the lower derivative bound on $\sqrt{w+\epsilon}$ and take $\epsilon$ to zero. The total error dominates w at a sector-preserving readout or at exact return. Hence

$$
p_{\rm correct}\le 1-\left[\max\left(0,1/\sqrt2-\int_0^S\sqrt{p_Q(s)}\,ds\right)\right]^2 .
$$

For $S\le2$ and $p_Q\le.01$ the flat envelope gives **.7428427125**, agreeing with [0426](../LAW-0426/peak.md) without the rotating projection argument.

**A stricter test.** The active sector starts empty. Applying the same current estimate to Q gives $|p_Q'|\le2\sqrt{p_Q(1-p_Q)}$. Thus $\arcsin\sqrt{p_Q}$ has speed at most one, by regularization or by integration on interior intervals. Write $u=\arcsin\sqrt r$. For $S\ge m u$ the integrated envelope is at most

$$
m(1-\cos u)+(S-mu)\sqrt r ,
$$

where m = 1 with an empty start and m = 2 with an empty finish as well. For shorter protocols integrate $\sin(\min(u,s))$ or $\sin(\min(u,s,S-s))$ directly. These envelopes increase with S. At the same cap and budget the ceilings improve to **.7377423642** and **.7325919324**, respectively. They are conservative. No saturation is claimed. This calculation still assumes the sector and the no-signal reference, both of which require an independent audit.
