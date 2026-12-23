# Wave, clock and laboratory tests

## A unitary probe on the incidence graph

Use the [symmetric scatterer](selection.md) in a homogeneous interior. Map a step of type i to $t_i=(\pm1,\pm1,\pm1)/\sqrt3$ with sign product positive in the order +++, +−−, −+−, −−+. Use unit edge length and one count per step. The map from a layer to $\sum x_i t_i$ is injective on that layer. It is an embedding of an already constructed graph. A physical length and tick require calibration.

The amplitudes at each event are distinct incoming modes, scattered by C and shifted on the newly created edges. A shared event does not add distinct inputs into one scalar. Each outgoing mode has exactly one destination port. On the infinite interior continuation these shifts are bijections between complete layers. From a finite root the accessible subspace evolves isometrically with unused edge inputs in vacuum. A physical implementation must supply the empty modes. Superpositions can meet at a common child and interfere at a later analyzer.

In momentum space the bulk update is $U=D C$ with $D_{ii}=\exp(-ik\cdot t_i)$. For the symmetric reflection, trace and inverse trace vanish, the determinant is one, and each two-row principal minor of C is −1/3. Pair sums of the t's are the six signed coordinate vectors of length $2/\sqrt3$. Hence

$$
\det(zI-U)=z^4-2Q z^2+1,\quad
\cos(2\omega)=Q=\frac13\sum_{a=1}^3\cos(2k_a/\sqrt3).
$$

For the more general zero-diagonal matrix in [selection](selection.md), replace the three 1/3 weights by $a^2,b^2,c^2$. The linearized cone has the stated unequal speeds. For a separated phase gap, the projected first-order generator in the slow doublet is

$$
V^\dagger\operatorname{diag}(k\cdot t_i)V
=\sum_i(k\cdot t_i) E_i
=(O k)\cdot\sigma/3
$$

for an orthogonal O since $\sum_i t_i t_i^T=4I/3$ and the two regular tetrahedra differ by O. The complementary frame has conjugate handedness (reversing the sign of the off-diagonal overlaps reverses the imaginary cyclic product). The [probe checks](probe.log) find oriented triple traces ±1/27. There are also quasienergy copies, including the π sector at zero momentum. Reciprocal shifts of a single layer can change a common phase. We make no claim of an undoubled chiral field. The unitary four-port walk includes modes absent from an update retaining only its doublet.

For the symmetric walk $\|\nabla\omega\|\le1/3$ at regular points, by differentiating Q and using mean squared sine ≤ one minus squared mean cosine. The structural edge speed is one. Even the no-repeat wave permits an alternating two-color path with asymptotic speed $1/\sqrt3$, exponentially small weight and prescribed final port. It is unique for fixed first color and those counts at even depth. Fresh stored messages can travel along the extreme edges at unit speed. The group velocity bound is **not a universal causal limit**.

### A test of time independent of dimension

Every chain from root to an event has the same number of edges. This supplies an intrinsic integer clock on the ideal graph. Near k = 0 a coherent superposition of the two sectors beats with relative phase δ per step, exactly alternating at δ = π and k = 0. A port-local preparation at zero momentum has survival $|(1+e^{iN\delta})/2|^2$ after N steps for balanced P. A plane wave requires extended coherent preparation. Varying δ changes the period while leaving the same incidence and arity optimum for a range of prices. Common tick duration, synchronization and a freely falling material clock remain open. The spectrum gives a relative scale only after the assumed dynamics.

## What happens to permanent route information?

Prepare the first step in color 0, then scatter three times. The first return to zero embedded displacement is at step four, with exactly one step of each type. This is a new event at depth four. The six permutations after the first step come in three pairs with the same final port. The matrix entries give equal complex amplitudes within each pair, each of magnitude $1/\sqrt{27}$. Attach fresh route meters whose pure states for distinct colors have common real overlap $0\le v\le1$. The two routes in a pair differ at steps two and three, hence overlap $v^2$. This assumes no other distinguishing marks and no additional uncontrolled phase.

For an aligned second step, and with phases $0,2\pi/3,4\pi/3$ on the three second-step alternatives respectively, the summed return probabilities are

$$
p_+=\frac{2}{9}(1+v^2),\qquad p_{\rm phase}=\frac{2-v^2}{9}.
$$

The identity $p_++2p_{\rm phase}=2/3$ is a calibration check. Under complete route recording both are 2/9. Under coherence the contrast is 4/9 against 1/9. The optimal one-meter binary trace distance is $\sqrt{1-v^2}$, so the difference is $(1-D^2)/3$ for this pure symmetric meter. If the apparatus marks whole destinations with correlated memories, measure the pair overlaps directly before applying the formula.

For complete dephasing the next color is uniform over the other three. Its conditional mean step is −1/3 of the last step. Summing the correlations gives $\mathbb E |X_N|^2=N/2+(3/8)(1-(-1/3)^N)$. The [full recursion](probe.py) instead gives coherent mean square 287.274 at 64 steps versus 32.375 with permanent route marks. Direct checks include 600 momenta, 400 phase-gap trials and all six return histories. Classical parent bits are compatible with coherence only if their states are independent of the probe's path. If the very same bits permanently distinguish the alternatives, the coherent prediction is lost.

## Laboratory proposal

Use a calibrated four-mode interferometer repeated over four edge shifts, or a time-multiplexed equivalent. Verify the one-step transition matrix, check phases with two-port inputs, and tag the second and third steps with controlled auxiliary modes. Randomize the phase program and keep the final separation label hidden from the operator scoring the trial. Count all pre-heralded launches, assigning loss to non-return. Monitor losses by arm and use a fully tagged control. The ideal numbers assume unit efficiency. A common known efficiency multiplies both probabilities. Unequal drift, accidental coincidences or selective discards invalidate the quoted calibration.

The proposed primary endpoint uses 100 independent launches per phase setting, with one-sided Fisher exact size at most 1% under a common return probability. [Enumerated power](probe.log) is .998884 at 4/9 versus 1/9 and .942313 at .40 versus .15. The design is exploratory. A second, separately calibrated null of 2/9 gives size .008635 for at least 33 of 100 against power .992501 at 4/9. Do not claim both as independent discoveries. The earlier [32-site pair trial](../LAW-0429/experiment.md) and [polarization control](../LAW-0430/lab.md) remain separate options.

If $w=v^2$ is free and efficiency known, the two binomial probabilities have derivatives 2/9 and −1/9, giving Fisher rank one for w. With positive common unknown efficiency the pair identifies w and efficiency, since their derivative vectors are independent. Unknown independent losses remove that identification. This trial tests an engineered wave law, with identical predictions on a fixed graph.
