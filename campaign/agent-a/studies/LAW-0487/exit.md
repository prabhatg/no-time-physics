# A clock-free readout of monitoring cost

This extension followed the original [decision record](gate.md) and Agent B's question about order records. It is an exploratory calculation within standard open-system quantum mechanics. No measurements of the complete device are claimed.

## Absorb at odd return

Use the tagged ring of [the path theorem](model.md). Label the vertices 0 through 7 in the order drawn in the figure. A single mobile excitation starts at 0 and is extracted from the opposite site 4 by a jump to vacuum, with a success flag. The other seven modes and the extraction site then have zero occupation, as before injection. The graph and detector remain. The emitted flag and the incoming excitation are different resources. In the eight-mode encoding there is no need to erase a hidden winding bit elsewhere. A register implementation must include the 001-to-idle reset in the success jump. Both designs assume a stationary coupling to an output bath. The supplied offset energy of the excitation is transferred to the output, and dephasing apparatus, pumps and detectors are external resources. This Markov model supplies no microscopic heat budget.

Choose dimensionless time $Jt/\hbar$, nearest-neighbor amplitude one, extraction rate r, uniform competing loss rate l and monitoring strength d, all rates in units $J/\hbar$. In the gauge of the path theorem, H is the ordinary eight-cycle adjacency matrix and $\Pi_j$ are position projectors. The unnormalized transient density obeys

$$\dot\rho=-i[H,\rho]-\tfrac r2\{\Pi_4,\rho\}-l\rho+d(\mathrm{diag}\,\rho-\rho),\qquad \rho(0)=\Pi_0.$$

The two measurable, exhaustive outputs are success and monitored loss. Set $Q=\int_0^\infty\rho(t)\,dt$. With competing loss, the mean duration is time to either terminal event, including losses. Their probabilities are $rQ_{44}$ and $l\,\mathrm{Tr}Q$. This integral predicts a detector record. The detector need not read t.

### Zero monitoring

At $d=l=0$, only the mirror-symmetric sector is excited. In the folded basis of sites 0, the three symmetric pairs and site 4, the couplings are $\sqrt2,1,1,\sqrt2$. No eigenvector there can vanish on site 4, by the tridiagonal recurrence. The generator is dissipative, so no nondecaying mode remains in the populated sector and absorption has unit probability. Removing the factors $(-i)^j$ makes the amplitude generator K real with positive lower hopping diagonal, opposite upper diagonal and $K_{44}=-r/2$.

The Lyapunov equation $KQ+QK^T=-\Pi_0$ fixes the integrated occupations. With $s=\sqrt2$ the upper triangle of $8rQ$ is displayed symmetrically below.

$$
\begin{pmatrix}
8+2r^2&2sr&-sr^2&-2sr&0\\
2sr&8+3r^2&4r&-r^2&-2sr\\
-sr^2&4r&8+2r^2&4r&0\\
-2sr&-r^2&4r&8+r^2&2sr\\
0&-2sr&0&2sr&8
\end{pmatrix}
$$

[Z3](checks.py) checks all 25 entries for every positive r. The mean time is $T_0=r+5/r$, minimized at $r=\sqrt5$ with value $2\sqrt5$. Very fast extraction suppresses entry into the monitored site. The opposite limit hardly removes any excitation.

### Why a weak monitor can have a finite cost

At $d>0$ the three antisymmetric modes become accessible. They have no amplitude at the sink. Return from them is slow. For any nonzero d the full transient evolution decays. A mode with zero dissipation in the Hilbert–Schmidt norm would have to be diagonal and vanish at site 4. Commutation with the connected adjacency matrix would then force a constant diagonal and hence zero.

Let B denote integrated population in the three **interior symmetric** modes, and D the total integrated antisymmetric population. Project onto the antisymmetric subspace and integrate. The commutator has zero trace against that projector and the monitor redistributes paired-site population equally between the two parities. Thus

$$0=d[(B+D)/2-D]-lD,\qquad D=B/(1+2l/d).$$

The initial density and generator are reflection invariant, hence there are no cross-parity blocks. The integrated bright block solves its invertible zero-monitor equation plus terms of size $O((d+l)\mathrm{Tr}Q)$. Positivity and $D\le B$ bound the total trace by twice the bright trace. For sufficiently small rates the correction is absorbed into the left side of that bound. Consequently the bright block tends to its zero-rate solution, even though D may stay finite. Its interior trace tends to $3r/4+3/r$. At fixed $\eta=l/d$,

$$T_{\rm weak}=r+5/r+\frac{3r/4+3/r}{1+2\eta}.$$

This is a singular limit of the **mean**. A rare, long excursion contributes even as most records approach the zero-monitor law. At $r=\sqrt5$ and no losses the limiting mean is 7.49083 versus 4.47214 at exactly zero monitoring. A finite observation window can miss the tail. With fixed positive loss the discontinuity disappears. Additional symmetry breaking also changes the limit.

### A ratio without a stopwatch

Compare the same loss channel in two devices or randomized settings at $r=\sqrt5$. Set $d=l$ in the monitored arm and $d=0$ in the control. Both loss fractions vanish at small l but their ratio tends to

$$1+\frac{3r/4+3/r}{3(r+5/r)}=\frac{49}{40}.$$

For $l=.01$, the [integrated calculation](machine.log) gives **.052318 versus .042973**, ratio **1.21747**. These are predictions for calibrated rates. Vary l, swap devices and vary the ratio d/l. Monitor only controller position. A probe-sensitive monitor changes the gate. An unequal competing loss rate or a hidden long-lived resonance can mimic the excess. A clock is still needed to calibrate rates in seconds, and the injection and marking operations remain supplied.

**Prospective design.** Randomize treatment order within independent pairs of launches. Require two positively registered, exclusive terminal outcomes. Keep every trial, including both-success and both-loss pairs. Collect 1,024 pairs with exactly one loss. Fail to draw a conclusion if outcomes are unresolved or if this target is missed. Given discordance, under equal independent loss rates the loss falls in the monitored arm with probability .5. The calculation predicts .551465. Reject equality for at least 544 monitored losses. Size .024464, power .90846, expected consumption about 11,278 pairs. The likelihood for count k is binomial with probability q. The likelihood ratio to equality is $(2q)^k[2(1-q)]^{1024-k}$. Neither an elapsed-time cut nor treating a silent detector as a loss is valid. This is a separate proposed test. No joint significance is assigned to the proposals.
